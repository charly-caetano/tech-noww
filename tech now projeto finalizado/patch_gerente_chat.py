import os

html_path = os.path.join('templates', 'index.html')
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add "Mensagens" tab to the sidebar
sidebar_link = '''<a href="#" class="nav-item" data-target="view-dashboard">
                    <i data-lucide="layout-dashboard"></i> Dashboard
                </a>'''
new_sidebar_link = sidebar_link + '''
                <a href="#" class="nav-item" data-target="view-mensagens" onclick="carregarMensagensGerente()">
                    <i data-lucide="message-square"></i> Mensagens
                </a>'''
content = content.replace(sidebar_link, new_sidebar_link)


# 2. Add the "Mensagens" view section
view_produtos = '''<!-- ABA 3: PRODUTOS (CADASTRO E ESTOQUE) -->'''
view_mensagens = '''
                <!-- ABA 4: MENSAGENS -->
                <div id="view-mensagens" class="view-section hidden">
                    <div class="content-header">
                        <div>
                            <h1 class="page-title">Mensagens dos Clientes</h1>
                            <p class="page-subtitle">Comunique-se com seus clientes ou responda dúvidas.</p>
                        </div>
                    </div>
                    
                    <div class="glass-panel" style="margin-top: 0;">
                        <div class="section-header">
                            <h2>Caixa de Entrada</h2>
                        </div>
                        <div class="table-responsive" style="max-height: 500px; overflow-y: auto;">
                            <table class="glass-table">
                                <thead>
                                    <tr>
                                        <th>Data</th>
                                        <th>Cliente</th>
                                        <th>Assunto</th>
                                        <th>Mensagem</th>
                                        <th>Ação</th>
                                    </tr>
                                </thead>
                                <tbody id="tabela-mensagens-gerente">
                                    <tr><td colspan="5" class="loading-text">Carregando...</td></tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
'''
content = content.replace(view_produtos, view_mensagens + '\n                ' + view_produtos)


with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('index.html patched with Mensagens Tab')
