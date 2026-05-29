import os

js_path = os.path.join('static', 'js', 'script.js')
with open(js_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Append the manager messaging logic at the end of the file
js_logic = '''
// Lógica de Mensagens (Gerente)
function carregarMensagensGerente() {
    fetch('/api/gerente/mensagens')
        .then(res => res.json())
        .then(data => {
            const tbody = document.getElementById('tabela-mensagens-gerente');
            if(data.status === 'success' && data.mensagens.length > 0) {
                tbody.innerHTML = '';
                data.mensagens.forEach(msg => {
                    const tr = document.createElement('tr');
                    tr.innerHTML = `
                        <td><span style="font-size: 0.8rem; color: var(--text-secondary);">${msg.data}</span></td>
                        <td><strong>${msg.cliente_nome}</strong><br><span style="font-size: 0.75rem; color: var(--text-secondary);">ID: ${msg.cliente_id}</span></td>
                        <td>${msg.assunto}</td>
                        <td>
                            <span class="status-badge" style="background: ${msg.remetente === 'cliente' ? 'rgba(59,130,246,0.1)' : 'rgba(139,92,246,0.1)'}; color: ${msg.remetente === 'cliente' ? 'var(--blue-400)' : 'var(--purple-400)'}; font-size:0.7rem; padding: 2px 6px; margin-right: 5px;">
                                ${msg.remetente === 'cliente' ? 'Cliente' : 'Loja'}
                            </span>
                            ${msg.conteudo}
                        </td>
                        <td>
                            ${msg.remetente === 'cliente' ? `<button onclick="abrirResposta(${msg.cliente_id}, '${msg.assunto.replace(/'/g, "\\'")}')" class="btn-primary" style="padding: 4px 8px; font-size: 0.75rem;">Responder</button>` : '<span style="color:var(--text-secondary); font-size:0.8rem;">Enviado</span>'}
                        </td>
                    `;
                    tbody.appendChild(tr);
                });
            } else {
                tbody.innerHTML = '<tr><td colspan="5" class="loading-text">Nenhuma mensagem encontrada.</td></tr>';
            }
        });
}

function abrirResposta(cliente_id, assunto_original) {
    const resposta = prompt(`Respondendo ao Cliente #${cliente_id} sobre "${assunto_original}"\\nDigite a sua resposta:`);
    if(resposta) {
        fetch('/api/gerente/mensagens/responder', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                cliente_id: cliente_id,
                assunto: 'Re: ' + assunto_original,
                conteudo: resposta
            })
        }).then(res => res.json()).then(data => {
            if(data.status === 'success') {
                alert('Resposta enviada com sucesso!');
                carregarMensagensGerente();
            } else {
                alert('Erro ao enviar.');
            }
        });
    }
}
'''
with open(js_path, 'a', encoding='utf-8') as f:
    f.write(js_logic)

print('script.js patched with manager messaging functions')
