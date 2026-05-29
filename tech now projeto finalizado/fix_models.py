import os

app_path = 'app.py'
with open(app_path, 'r', encoding='utf-8') as f:
    content = f.read()

models_block = '''
class Mensagem(db.Model):
    __tablename__ = 'mensagens'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.ID'))
    assunto = db.Column(db.String(200))
    conteudo = db.Column(db.Text)
    data = db.Column(db.String(50))
    lida = db.Column(db.Integer, default=0)
    remetente = db.Column(db.String(50), default='loja')

class Cupom(db.Model):
    __tablename__ = 'cupons'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    codigo = db.Column(db.String(50), unique=True)
    desconto_porcentagem = db.Column(db.Integer)
    valido_ate = db.Column(db.String(50))
    ativo = db.Column(db.Integer, default=1)

class CartaoSalvo(db.Model):
    __tablename__ = 'cartoes_salvos'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.ID'))
    tipo = db.Column(db.String(50)) # credito ou debito
    final_cartao = db.Column(db.String(4))
    bandeira = db.Column(db.String(50))
    nome_titular = db.Column(db.String(100))
'''

# Find the end of class Gerente
if 'def get_id(self): return f\'G_{self.ID}\'' in content:
    content = content.replace("def get_id(self): return f'G_{self.ID}'", "def get_id(self): return f'G_{self.ID}'\n" + models_block)
else:
    print("Could not find insertion point!")

with open(app_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('app.py patched with models successfully')
