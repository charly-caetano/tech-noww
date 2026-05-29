import os

app_path = 'app.py'
with open(app_path, 'r', encoding='utf-8') as f:
    content = f.read()

endpoints_block = '''
@app.route('/api/cliente/mensagens/enviar', methods=['POST'])
@login_required
def cliente_enviar_mensagem():
    if not current_user.get_id().startswith('C_'):
        return jsonify({'status': 'error'})
    data = request.json
    assunto = data.get('assunto')
    conteudo = data.get('conteudo')
    if not assunto or not conteudo:
        return jsonify({'status': 'error', 'message': 'Preencha todos os campos'})
    
    hoje = datetime.now().strftime('%Y-%m-%d %H:%M')
    nova_msg = Mensagem(cliente_id=current_user.ID, assunto=assunto, conteudo=conteudo, data=hoje, lida=0, remetente='cliente')
    db.session.add(nova_msg)
    db.session.commit()
    return jsonify({'status': 'success'})

@app.route('/api/gerente/mensagens', methods=['GET'])
@login_required
def gerente_get_mensagens():
    if not current_user.get_id().startswith('G_'):
        return jsonify({'status': 'error'})
    
    mensagens = Mensagem.query.order_by(Mensagem.ID.desc()).all()
    # Para o gerente, precisamos saber o nome do cliente.
    # Podemos buscar o cliente de cada mensagem
    resultado = []
    for m in mensagens:
        c = db.session.get(Cliente, m.cliente_id)
        nome_cliente = c.nome if c and hasattr(c, 'nome') else c.email if c else 'Desconhecido'
        resultado.append({
            'ID': m.ID,
            'cliente_id': m.cliente_id,
            'cliente_nome': nome_cliente,
            'assunto': m.assunto,
            'conteudo': m.conteudo,
            'data': m.data,
            'lida': m.lida,
            'remetente': m.remetente
        })
    return jsonify({'status': 'success', 'mensagens': resultado})

@app.route('/api/gerente/mensagens/responder', methods=['POST'])
@login_required
def gerente_responder_mensagem():
    if not current_user.get_id().startswith('G_'):
        return jsonify({'status': 'error'})
    data = request.json
    cliente_id = data.get('cliente_id')
    conteudo = data.get('conteudo')
    assunto = data.get('assunto')
    
    if not cliente_id or not conteudo:
        return jsonify({'status': 'error', 'message': 'Faltam dados'})
        
    hoje = datetime.now().strftime('%Y-%m-%d %H:%M')
    nova_msg = Mensagem(cliente_id=cliente_id, assunto=assunto, conteudo=conteudo, data=hoje, lida=0, remetente='loja')
    db.session.add(nova_msg)
    db.session.commit()
    return jsonify({'status': 'success'})
'''

content = content.replace("if __name__ == '__main__':", endpoints_block + "\nif __name__ == '__main__':")

with open(app_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Chat endpoints added to app.py')
