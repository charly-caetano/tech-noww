import os

html_path = os.path.join('templates', 'area_cliente.html')
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add "Nova Mensagem" button and form inside the modal
modal_header = '''<div class="section-header">
                <h2>Centro de Mensagens</h2>
            </div>'''
new_header = '''<div class="section-header" style="display:flex; justify-content:space-between; align-items:center;">
                <h2>Centro de Mensagens</h2>
                <button onclick="document.getElementById('form-nova-mensagem').classList.toggle('hidden')" class="btn-primary" style="padding: 8px 16px; font-size: 0.9rem;">+ Nova Mensagem</button>
            </div>
            <div id="form-nova-mensagem" class="hidden glass-panel" style="margin-bottom: 20px; padding: 15px;">
                <input type="text" id="nova-msg-assunto" placeholder="Assunto" class="glass-input" style="width: 100%; margin-bottom: 10px;">
                <textarea id="nova-msg-conteudo" placeholder="Sua mensagem..." class="glass-input" style="width: 100%; height: 80px; margin-bottom: 10px;"></textarea>
                <button onclick="enviarNovaMensagem()" class="btn-primary" style="width: 100%;">Enviar Mensagem</button>
            </div>'''
content = content.replace(modal_header, new_header)

# 2. Update `carregarMensagens` JS function to show remetente and handle missing remetente gracefully
old_js = '''<td><strong>${msg.assunto}</strong></td>'''
new_js = '''<td>
                <span class="status-badge" style="background: ${msg.remetente === 'cliente' ? 'rgba(59,130,246,0.1)' : 'rgba(139,92,246,0.1)'}; color: ${msg.remetente === 'cliente' ? 'var(--blue-400)' : 'var(--purple-400)'}; font-size:0.7rem; padding: 2px 6px; margin-right: 5px;">
                    ${msg.remetente === 'cliente' ? 'Você' : 'Loja'}
                </span>
                <strong>${msg.assunto}</strong>
            </td>'''
content = content.replace(old_js, new_js)

# 3. Add `enviarNovaMensagem()` function
js_logic = '''
        function enviarNovaMensagem() {
            const assunto = document.getElementById('nova-msg-assunto').value;
            const conteudo = document.getElementById('nova-msg-conteudo').value;
            if(!assunto || !conteudo) return alert('Preencha todos os campos!');
            
            fetch('/api/cliente/mensagens/enviar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ assunto, conteudo })
            }).then(res => res.json()).then(data => {
                if(data.status === 'success') {
                    document.getElementById('nova-msg-assunto').value = '';
                    document.getElementById('nova-msg-conteudo').value = '';
                    document.getElementById('form-nova-mensagem').classList.add('hidden');
                    carregarMensagens(); // refresh list
                }
            });
        }
'''
content = content.replace('function carregarMensagens() {', js_logic + '\n        function carregarMensagens() {')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('area_cliente.html patched with Nova Mensagem')
