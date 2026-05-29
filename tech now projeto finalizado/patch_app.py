import os

app_path = 'app.py'
with open(app_path, 'r', encoding='utf-8') as f:
    content = f.read()

models_block = '''class Mensagem(db.Model):
    __tablename__ = 'mensagens'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.ID'))
    assunto = db.Column(db.String(200))
    conteudo = db.Column(db.Text)
    data = db.Column(db.String(50))
    lida = db.Column(db.Integer, default=0)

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

content = content.replace("class ItemVenda(db.Model):\n    __tablename__ = 'itens_venda'", models_block + "\nclass ItemVenda(db.Model):\n    __tablename__ = 'itens_venda'")


endpoints_block = '''
@app.route('/api/cliente/mensagens', methods=['GET'])
@login_required
def get_mensagens():
    if not current_user.get_id().startswith('C_'):
        return jsonify({'status': 'error', 'message': 'Acesso negado'}), 403
    cliente_id = current_user.ID
    mensagens = Mensagem.query.filter_by(cliente_id=cliente_id).order_by(Mensagem.ID.desc()).all()
    # Criar dados dummy se vazio
    if not mensagens:
        hoje = datetime.now().strftime('%Y-%m-%d %H:%M')
        m1 = Mensagem(cliente_id=cliente_id, assunto='Bem-vindo à Tech Now!', conteudo='Ficamos muito felizes em ter você como cliente. Aproveite nossas ofertas e sinta-se em casa.', data=hoje, lida=0)
        db.session.add(m1)
        db.session.commit()
        mensagens = [m1]
        
    return jsonify({
        'status': 'success',
        'mensagens': [{'ID': m.ID, 'assunto': m.assunto, 'conteudo': m.conteudo, 'data': m.data, 'lida': m.lida} for m in mensagens]
    })

@app.route('/api/cliente/mensagens/lida', methods=['POST'])
@login_required
def marcar_mensagem_lida():
    data = request.json
    msg = db.session.get(Mensagem, data.get('id'))
    if msg and msg.cliente_id == current_user.ID:
        msg.lida = 1
        db.session.commit()
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error'})

@app.route('/api/cliente/cupons', methods=['GET'])
@login_required
def get_cupons():
    cupons = Cupom.query.filter_by(ativo=1).all()
    if not cupons:
        c1 = Cupom(codigo='TECH10', desconto_porcentagem=10, valido_ate='2026-12-31', ativo=1)
        c2 = Cupom(codigo='BEMVINDO20', desconto_porcentagem=20, valido_ate='2026-12-31', ativo=1)
        db.session.add_all([c1, c2])
        db.session.commit()
        cupons = [c1, c2]
        
    return jsonify({
        'status': 'success',
        'cupons': [{'ID': c.ID, 'codigo': c.codigo, 'desconto_porcentagem': c.desconto_porcentagem, 'valido_ate': c.valido_ate} for c in cupons]
    })

@app.route('/api/cliente/pagamentos', methods=['GET'])
@login_required
def get_pagamentos():
    if not current_user.get_id().startswith('C_'):
        return jsonify({'status': 'error'})
    cartoes = CartaoSalvo.query.filter_by(cliente_id=current_user.ID).all()
    if not cartoes:
        c1 = CartaoSalvo(cliente_id=current_user.ID, tipo='Crédito', final_cartao='4321', bandeira='Mastercard', nome_titular=current_user.nome if hasattr(current_user, 'nome') else 'Cliente')
        c2 = CartaoSalvo(cliente_id=current_user.ID, tipo='Débito', final_cartao='9876', bandeira='Visa', nome_titular=current_user.nome if hasattr(current_user, 'nome') else 'Cliente')
        db.session.add_all([c1, c2])
        db.session.commit()
        cartoes = [c1, c2]
        
    return jsonify({
        'status': 'success',
        'cartoes': [{'ID': c.ID, 'tipo': c.tipo, 'final_cartao': c.final_cartao, 'bandeira': c.bandeira, 'nome_titular': c.nome_titular} for c in cartoes]
    })
'''

content = content.replace("if __name__ == '__main__':", endpoints_block + "\nif __name__ == '__main__':")

with open(app_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('app.py patched with models and endpoints')
