from flask import Flask, jsonify, send_from_directory, request, session, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_socketio import SocketIO, emit
import os
import uuid
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__, static_folder='static', static_url_path='/static')
app.config['SECRET_KEY'] = 'tech_now_secret_key'

# Caminho do banco de dados
db_path = os.path.join(os.path.dirname(__file__), '..', 'tech now', 'tech now.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'landing'  # Redireciona para / se não estiver logado
socketio = SocketIO(app)

# ================= MODELOS SQLALCHEMY ================= #

class Cliente(UserMixin, db.Model):
    __tablename__ = 'clientes'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(100), nullable=False)
    cpf = db.Column(db.String(20), nullable=False, unique=True)
    email = db.Column(db.String(100), unique=True)
    telefone = db.Column(db.String(20))
    endereco = db.Column(db.Text)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    senha = db.Column(db.String(200))
    
    def get_id(self):
        return f"C_{self.ID}"

class Gerente(UserMixin, db.Model):
    __tablename__ = 'gerentes'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(200), nullable=False)

    def get_id(self):
        return f"G_{self.ID}"

class Produto(db.Model):
    __tablename__ = 'produtos'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome_produto = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text)
    preco = db.Column(db.Float, nullable=False)
    quantidade_estoque = db.Column(db.Integer, nullable=False, default=0)
    categoria = db.Column(db.String(50))
    ativo = db.Column(db.Integer, default=1)

class Venda(db.Model):
    __tablename__ = 'vendas'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_cliente = db.Column(db.Integer, db.ForeignKey('clientes.ID'), nullable=False)
    data_venda = db.Column(db.DateTime, default=datetime.utcnow)
    valor_total = db.Column(db.Float, nullable=False)
    codigo_pedido = db.Column(db.String(50))

class ListaDesejos(db.Model):
    __tablename__ = 'lista_desejos'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_cliente = db.Column(db.Integer, db.ForeignKey('clientes.ID'), nullable=False)
    id_produto = db.Column(db.Integer, db.ForeignKey('produtos.ID'), nullable=False)
    data_adicao = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    if user_id.startswith('C_'):
        return db.session.get(Cliente, int(user_id[2:]))
    elif user_id.startswith('G_'):
        return db.session.get(Gerente, int(user_id[2:]))
    return None

# ================= CONFIGURAÇÕES EM MEMÓRIA ================= #
CONFIG = {
    'nome_loja': 'Tech Now',
    'email_suporte': 'suporte@technow.com.br',
    'modo_manutencao': False
}

# ================= ROTAS DE PÁGINAS ================= #
@app.route('/')
def landing():
    return send_from_directory('templates', 'landing.html')

@app.route('/painel-gerente')
@login_required
def index():
    if not isinstance(current_user, Gerente):
        flash('Acesso negado. Apenas gerentes podem acessar o painel.', 'danger')
        return redirect(url_for('landing'))
    return send_from_directory('templates', 'index.html')

@app.route('/login/gerente')
def login_gerente():
    return send_from_directory('templates', 'login_gerente.html')

@app.route('/login/cliente')
def login_cliente():
    return send_from_directory('templates', 'login_cliente.html')

@app.route('/cadastro/cliente')
def cadastro_cliente():
    return send_from_directory('templates', 'cadastro_cliente.html')

@app.route('/area-cliente')
@login_required
def area_cliente():
    if CONFIG['modo_manutencao']:
        return send_from_directory('templates', 'manutencao.html')
    if not isinstance(current_user, Cliente):
        flash('Acesso negado. Apenas clientes.', 'danger')
        return redirect(url_for('landing'))
    return send_from_directory('templates', 'area_cliente.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Você saiu da sua conta.', 'info')
    return redirect(url_for('landing'))

# ================= ROTAS DE API ================= #

@app.route('/api/login/cliente', methods=['POST'])
def api_login_cliente():
    try:
        dados = request.get_json()
        email = dados.get('email')
        senha = dados.get('senha')
        
        # Hardcoded bypass
        if email == '@admin' and senha == 'admin123':
            user = Cliente.query.first() # Simula login com o primeiro cliente
            if user:
                login_user(user)
                return jsonify({'status': 'success', 'message': 'Login realizado com sucesso!'})
        
        user = Cliente.query.filter_by(email=email).first()
        if user and check_password_hash(user.senha, senha):
            login_user(user)
            flash('Login realizado com sucesso!', 'success')
            return jsonify({'status': 'success', 'message': 'Login realizado com sucesso!'})
        else:
            return jsonify({'status': 'error', 'message': 'E-mail ou senha incorretos!'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/api/login/gerente', methods=['POST'])
def api_login_gerente():
    try:
        dados = request.get_json()
        email = dados.get('email')
        senha = dados.get('senha')
        
        # Hardcoded bypass
        if email == '@admin' and senha == 'admin123':
            user = Gerente.query.first()
            if user:
                login_user(user)
                return jsonify({'status': 'success', 'message': 'Login realizado com sucesso!'})
                
        user = Gerente.query.filter_by(email=email).first()
        if user and check_password_hash(user.senha, senha):
            login_user(user)
            flash('Login de gerente realizado com sucesso!', 'success')
            return jsonify({'status': 'success', 'message': 'Login realizado com sucesso!'})
        else:
            return jsonify({'status': 'error', 'message': 'E-mail ou senha incorretos!'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

from sqlalchemy import func, cast, Date

@app.route('/api/metrics')
@login_required
def get_metrics():
    if not isinstance(current_user, Gerente):
        return jsonify({'status': 'error', 'message': 'Unauthorized'})
    try:
        faturamento = db.session.query(func.sum(Venda.valor_total)).scalar() or 0
        ticket_medio = db.session.query(func.avg(Venda.valor_total)).scalar() or 0
        clientes = Cliente.query.count()
        pedidos = Venda.query.count()
        
        hoje = datetime.utcnow().date()
        faturamento_hoje = db.session.query(func.sum(Venda.valor_total)).filter(cast(Venda.data_venda, Date) == hoje).scalar() or 0
        pedidos_hoje = db.session.query(func.count(Venda.ID)).filter(cast(Venda.data_venda, Date) == hoje).scalar() or 0
        
        return jsonify({
            'faturamento': faturamento,
            'ticket_medio': ticket_medio,
            'clientes': clientes,
            'pedidos': pedidos,
            'faturamento_hoje': faturamento_hoje,
            'pedidos_hoje': pedidos_hoje,
            'status': 'success'
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/api/produtos')
def get_produtos():
    try:
        produtos = Produto.query.limit(20).all()
        produtos_list = [{'ID': p.ID, 'nome_produto': p.nome_produto, 'descricao': p.descricao, 'preco': p.preco, 'quantidade_estoque': p.quantidade_estoque, 'categoria': p.categoria, 'ativo': p.ativo} for p in produtos]
        return jsonify({'status': 'success', 'produtos': produtos_list})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/api/comprar', methods=['POST'])
@login_required
def comprar_produto():
    if not isinstance(current_user, Cliente):
        return jsonify({'status': 'error', 'message': 'Você precisa ser cliente para comprar.'})
        
    try:
        dados = request.get_json()
        produto_id = dados.get('produto_id')
        
        produto = db.session.get(Produto, produto_id)
        if not produto:
            return jsonify({'status': 'error', 'message': 'Produto não encontrado.'})
            
        if produto.quantidade_estoque <= 0:
            return jsonify({'status': 'error', 'message': 'Estoque esgotado.'})
            
        # Baixar o estoque
        produto.quantidade_estoque -= 1
        
        # Inserir Venda
        codigo = f"PED-{uuid.uuid4().hex[:6].upper()}"
        venda = Venda(id_cliente=current_user.ID, valor_total=produto.preco, codigo_pedido=codigo)
        db.session.add(venda)
        db.session.commit()
        
        # Emite evento em tempo real (Websocket)
        socketio.emit('nova_venda', {'produto': produto.nome_produto, 'valor': produto.preco})
        
        return jsonify({'status': 'success', 'message': f'Compra registrada com sucesso! Pedido: {codigo}'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/api/minhas-compras')
@login_required
def minhas_compras():
    if not isinstance(current_user, Cliente):
        return jsonify({'status': 'error', 'message': 'Acesso negado.'})
    try:
        compras = Venda.query.filter_by(id_cliente=current_user.ID).order_by(Venda.data_venda.desc()).all()
        compras_list = [{'ID': c.ID, 'data_venda': c.data_venda.strftime('%Y-%m-%d %H:%M:%S'), 'valor_total': c.valor_total, 'codigo_pedido': c.codigo_pedido} for c in compras]
        return jsonify({'status': 'success', 'compras': compras_list})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    print("Iniciando o servidor backend com SocketIO em http://127.0.0.1:5000")
    socketio.run(app, debug=True, port=5000)
