import os

html_path = os.path.join('templates', 'area_cliente.html')
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Replace the onclick alerts in the dropdown menu
content = content.replace("onclick=\"alert('Centro de Mensagens (Em breve)')\"", "onclick=\"toggleModalMensagens()\"")
content = content.replace("onclick=\"alert('Pagamento (Em breve)')\"", "onclick=\"toggleModalPagamentos()\"")
content = content.replace("onclick=\"alert('Meus Cupons (Em breve)')\"", "onclick=\"toggleModalCupons()\"")

# 2. Add the new modals just before the <script> tags at the end of the <body>
modals_html = '''
    <!-- Centro de Mensagens Modal -->
    <div id="modal-mensagens" class="hidden" style="position: fixed; inset: 0; background: rgba(0,0,0,0.8); backdrop-filter: blur(8px); z-index: 50; display: none; align-items: center; justify-content: center;">
        <div class="glass-panel" style="width: 100%; max-width: 600px; padding: 32px; position: relative;">
            <button onclick="toggleModalMensagens()" style="position: absolute; right: 24px; top: 24px; background: none; border: none; color: white; cursor: pointer; padding: 8px;"><i data-lucide="x"></i></button>
            <div class="section-header">
                <h2>Centro de Mensagens</h2>
            </div>
            <div class="table-responsive" style="max-height: 400px; overflow-y: auto;">
                <table class="glass-table">
                    <thead>
                        <tr>
                            <th>Data</th>
                            <th>Assunto</th>
                            <th>Mensagem</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody id="mensagens-tbody">
                        <tr><td colspan="4" class="loading-text">Carregando mensagens...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- Pagamentos Modal -->
    <div id="modal-pagamentos" class="hidden" style="position: fixed; inset: 0; background: rgba(0,0,0,0.8); backdrop-filter: blur(8px); z-index: 50; display: none; align-items: center; justify-content: center;">
        <div class="glass-panel" style="width: 100%; max-width: 500px; padding: 32px; position: relative;">
            <button onclick="toggleModalPagamentos()" style="position: absolute; right: 24px; top: 24px; background: none; border: none; color: white; cursor: pointer; padding: 8px;"><i data-lucide="x"></i></button>
            <div class="section-header">
                <h2>Métodos de Pagamento Salvos</h2>
            </div>
            <div class="table-responsive" style="max-height: 400px; overflow-y: auto;">
                <table class="glass-table">
                    <thead>
                        <tr>
                            <th>Tipo</th>
                            <th>Bandeira</th>
                            <th>Final</th>
                        </tr>
                    </thead>
                    <tbody id="pagamentos-tbody">
                        <tr><td colspan="3" class="loading-text">Carregando cartões...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- Meus Cupons Modal -->
    <div id="modal-cupons" class="hidden" style="position: fixed; inset: 0; background: rgba(0,0,0,0.8); backdrop-filter: blur(8px); z-index: 50; display: none; align-items: center; justify-content: center;">
        <div class="glass-panel" style="width: 100%; max-width: 500px; padding: 32px; position: relative;">
            <button onclick="toggleModalCupons()" style="position: absolute; right: 24px; top: 24px; background: none; border: none; color: white; cursor: pointer; padding: 8px;"><i data-lucide="x"></i></button>
            <div class="section-header">
                <h2>Meus Cupons</h2>
            </div>
            <div class="table-responsive" style="max-height: 400px; overflow-y: auto;">
                <table class="glass-table">
                    <thead>
                        <tr>
                            <th>Código</th>
                            <th>Desconto</th>
                            <th>Validade</th>
                        </tr>
                    </thead>
                    <tbody id="cupons-tbody">
                        <tr><td colspan="3" class="loading-text">Carregando cupons...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
'''
content = content.replace('<!-- Modal de Imagem em Tela Cheia -->', modals_html + '\n    <!-- Modal de Imagem em Tela Cheia -->')

# 3. Add the JS logic
js_logic = '''
        function toggleModalMensagens() {
            const modal = document.getElementById('modal-mensagens');
            if (modal.classList.contains('hidden')) {
                modal.classList.remove('hidden');
                modal.style.display = 'flex';
                carregarMensagens();
            } else {
                modal.classList.add('hidden');
                modal.style.display = 'none';
            }
        }

        function carregarMensagens() {
            fetch('/api/cliente/mensagens')
                .then(res => res.json())
                .then(data => {
                    const tbody = document.getElementById('mensagens-tbody');
                    if (data.status === 'success' && data.mensagens.length > 0) {
                        tbody.innerHTML = '';
                        data.mensagens.forEach(msg => {
                            const tr = document.createElement('tr');
                            tr.innerHTML = `
                                <td><span style="color: var(--text-secondary); font-size: 0.85rem;">${msg.data}</span></td>
                                <td><strong>${msg.assunto}</strong></td>
                                <td>${msg.conteudo}</td>
                                <td>
                                    ${msg.lida ? '<span class="status-badge" style="background: rgba(16,185,129,0.1); color: var(--emerald-400);">Lida</span>' 
                                               : `<button onclick="marcarLida(${msg.ID}, this)" class="btn-secondary" style="padding: 4px 8px; font-size: 0.75rem;">Marcar como Lida</button>`}
                                </td>
                            `;
                            tbody.appendChild(tr);
                        });
                    } else {
                        tbody.innerHTML = '<tr><td colspan="4" class="loading-text">Nenhuma mensagem encontrada.</td></tr>';
                    }
                });
        }

        function marcarLida(id, btn) {
            fetch('/api/cliente/mensagens/lida', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id: id })
            }).then(res => res.json()).then(data => {
                if(data.status === 'success') {
                    btn.outerHTML = '<span class="status-badge" style="background: rgba(16,185,129,0.1); color: var(--emerald-400);">Lida</span>';
                }
            });
        }

        function toggleModalPagamentos() {
            const modal = document.getElementById('modal-pagamentos');
            if (modal.classList.contains('hidden')) {
                modal.classList.remove('hidden');
                modal.style.display = 'flex';
                carregarPagamentos();
            } else {
                modal.classList.add('hidden');
                modal.style.display = 'none';
            }
        }

        function carregarPagamentos() {
            fetch('/api/cliente/pagamentos')
                .then(res => res.json())
                .then(data => {
                    const tbody = document.getElementById('pagamentos-tbody');
                    if (data.status === 'success' && data.cartoes.length > 0) {
                        tbody.innerHTML = '';
                        data.cartoes.forEach(c => {
                            const tr = document.createElement('tr');
                            tr.innerHTML = `
                                <td><strong style="color: var(--purple-400);">${c.tipo}</strong></td>
                                <td>${c.bandeira}</td>
                                <td><span style="font-family: monospace; font-size: 1.1rem;">**** ${c.final_cartao}</span></td>
                            `;
                            tbody.appendChild(tr);
                        });
                    } else {
                        tbody.innerHTML = '<tr><td colspan="3" class="loading-text">Nenhum método de pagamento salvo.</td></tr>';
                    }
                });
        }

        function toggleModalCupons() {
            const modal = document.getElementById('modal-cupons');
            if (modal.classList.contains('hidden')) {
                modal.classList.remove('hidden');
                modal.style.display = 'flex';
                carregarCupons();
            } else {
                modal.classList.add('hidden');
                modal.style.display = 'none';
            }
        }

        function carregarCupons() {
            fetch('/api/cliente/cupons')
                .then(res => res.json())
                .then(data => {
                    const tbody = document.getElementById('cupons-tbody');
                    if (data.status === 'success' && data.cupons.length > 0) {
                        tbody.innerHTML = '';
                        data.cupons.forEach(c => {
                            const tr = document.createElement('tr');
                            tr.innerHTML = `
                                <td><span style="background: rgba(255,255,255,0.1); padding: 4px 8px; border-radius: 4px; font-family: monospace; color: var(--emerald-400); font-weight: bold; letter-spacing: 1px;">${c.codigo}</span></td>
                                <td><strong>${c.desconto_porcentagem}% OFF</strong></td>
                                <td><span style="color: var(--text-secondary); font-size: 0.85rem;">Validade: ${c.valido_ate}</span></td>
                            `;
                            tbody.appendChild(tr);
                        });
                    } else {
                        tbody.innerHTML = '<tr><td colspan="3" class="loading-text">Nenhum cupom disponível.</td></tr>';
                    }
                });
        }
'''
content = content.replace('window.carrinho = [];', js_logic + '\n        window.carrinho = [];')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('area_cliente.html patched with new modals and JS')
