import os

html_path = os.path.join('templates', 'area_cliente.html')
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

target = '''                                    ${msg.lida ? '<span class="status-badge" style="background: rgba(16,185,129,0.1); color: var(--emerald-400);">Lida</span>' 
                                               : `<button onclick="marcarLida(${msg.ID}, this)" class="btn-secondary" style="padding: 4px 8px; font-size: 0.75rem;">Marcar como Lida</button>`}'''

replacement = '''                                    <div style="display: flex; gap: 6px;">
                                        ${msg.lida ? '<span class="status-badge" style="background: rgba(16,185,129,0.1); color: var(--emerald-400); padding: 4px 8px; font-size: 0.75rem;">Lida</span>' 
                                                   : `<button onclick="marcarLida(${msg.ID}, this)" class="btn-secondary" style="padding: 4px 8px; font-size: 0.75rem;">Lida</button>`}
                                        ${msg.remetente === 'loja' ? `<button onclick="responderMensagemCliente('${msg.assunto.replace(/'/g, "\\\\'")}')" class="btn-primary" style="padding: 4px 8px; font-size: 0.75rem;">Responder</button>` : ''}
                                    </div>'''

content = content.replace(target, replacement)

js_responder = '''
        function responderMensagemCliente(assunto_original) {
            document.getElementById('form-nova-mensagem').classList.remove('hidden');
            document.getElementById('nova-msg-assunto').value = 'Re: ' + assunto_original;
            document.getElementById('nova-msg-conteudo').focus();
        }
'''

content = content.replace('function enviarNovaMensagem() {', js_responder + '\n        function enviarNovaMensagem() {')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)
print('Client reply patched')
