import os

# 1. Patch index.html
index_path = os.path.join('templates', 'index.html')
with open(index_path, 'r', encoding='utf-8') as f:
    content_idx = f.read()

resumo_html = '''
                    <!-- Resumo dos Gráficos -->
                    <div class="content-header" style="margin-top: 40px;">
                        <div>
                            <h2 class="page-title" style="font-size: 1.5rem;">Resumo Gráfico</h2>
                            <p class="page-subtitle">Principais indicadores visuais unificados.</p>
                        </div>
                    </div>
                    
                    <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; margin-bottom: 30px;">
                        <div class="glass-panel" style="margin-top: 0; padding: 20px;">
                            <div class="section-header" style="margin-bottom: 15px;"><h3 style="font-size: 1.1rem;">Vendas (Últimos 7 dias)</h3></div>
                            <div style="height: 200px; width: 100%;"><canvas id="resumoVendasChart"></canvas></div>
                        </div>
                        <div class="glass-panel" style="margin-top: 0; padding: 20px;">
                            <div class="section-header" style="margin-bottom: 15px;"><h3 style="font-size: 1.1rem;">Preços (Top 10)</h3></div>
                            <div style="height: 200px; width: 100%;"><canvas id="resumoProdutosChart"></canvas></div>
                        </div>
                        <div class="glass-panel" style="margin-top: 0; padding: 20px;">
                            <div class="section-header" style="margin-bottom: 15px;"><h3 style="font-size: 1.1rem;">Estoque por Categoria</h3></div>
                            <div style="height: 200px; width: 100%;"><canvas id="resumoEstoqueChart"></canvas></div>
                        </div>
                    </div>
                </div>

                <!-- ABA 2: VENDAS (GRÁFICO) -->'''

content_idx = content_idx.replace('''                </div>

                <!-- ABA 2: VENDAS (GRÁFICO) -->''', resumo_html)

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(content_idx)


# 2. Patch script.js
script_path = os.path.join('static', 'js', 'script.js')
with open(script_path, 'r', encoding='utf-8') as f:
    content_js = f.read()

# Patch chart 1: Vendas
old_vendas = '''                const ctx = document.getElementById('vendasChart').getContext('2d');'''
new_vendas = '''                const ctx = document.getElementById('vendasChart').getContext('2d');
                const ctxResumo = document.getElementById('resumoVendasChart');
                if(ctxResumo) {
                    const gradientResumo = ctxResumo.getContext('2d').createLinearGradient(0, 0, 0, 200);
                    gradientResumo.addColorStop(0, 'rgba(14, 165, 233, 0.5)');
                    gradientResumo.addColorStop(1, 'rgba(14, 165, 233, 0.0)');
                    if(window.resumoVendasChartInst) {
                        window.resumoVendasChartInst.data.labels = data.labels;
                        window.resumoVendasChartInst.data.datasets[0].data = data.data;
                        window.resumoVendasChartInst.update();
                    } else {
                        window.resumoVendasChartInst = new Chart(ctxResumo, {
                            type: 'line',
                            data: { labels: data.labels, datasets: [{ data: data.data, borderColor: '#0ea5e9', backgroundColor: gradientResumo, fill: true, tension: 0.4, pointRadius: 0 }] },
                            options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { x: { display: false }, y: { display: false } } }
                        });
                    }
                }'''
content_js = content_js.replace(old_vendas, new_vendas)
content_js = content_js.replace('''if(data.status === 'success' && vendasChart) {
                    vendasChart.data.labels = data.labels;
                    vendasChart.data.datasets[0].data = data.data;
                    vendasChart.update();
                }''', '''if(data.status === 'success' && vendasChart) {
                    vendasChart.data.labels = data.labels;
                    vendasChart.data.datasets[0].data = data.data;
                    vendasChart.update();
                }
                if(data.status === 'success' && window.resumoVendasChartInst) {
                    window.resumoVendasChartInst.data.labels = data.labels;
                    window.resumoVendasChartInst.data.datasets[0].data = data.data;
                    window.resumoVendasChartInst.update();
                }''')

# Patch chart 2: Estoque
old_estoque = '''const ctxEstoque = document.getElementById('estoqueChart');'''
new_estoque = '''const ctxEstoque = document.getElementById('estoqueChart');
                    const ctxResumoEstoque = document.getElementById('resumoEstoqueChart');
                    if (ctxResumoEstoque) {
                        if (window.resumoEstoquePieChart) {
                            window.resumoEstoquePieChart.data.labels = pieLabels;
                            window.resumoEstoquePieChart.data.datasets[0].data = pieData;
                            window.resumoEstoquePieChart.update();
                        } else {
                            window.resumoEstoquePieChart = new Chart(ctxResumoEstoque, {
                                type: 'doughnut',
                                data: { labels: pieLabels, datasets: [{ data: pieData, backgroundColor: ['rgba(16,185,129,0.8)','rgba(139,92,246,0.8)','rgba(59,130,246,0.8)','rgba(244,63,94,0.8)','rgba(245,158,11,0.8)','rgba(6,182,212,0.8)'], borderColor: 'rgba(255,255,255,0.05)', borderWidth: 1 }] },
                                options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, cutout: '70%' }
                            });
                        }
                    }'''
content_js = content_js.replace(old_estoque, new_estoque)

# Patch chart 3: Produtos
old_produtos = '''const produtosBarChartCtx = document.getElementById('produtosBarChart');'''
new_produtos = '''const produtosBarChartCtx = document.getElementById('produtosBarChart');
                    const ctxResumoProdutos = document.getElementById('resumoProdutosChart');
                    if (ctxResumoProdutos) {
                        if (window.resumoProdutosBarChart) {
                            window.resumoProdutosBarChart.data.labels = barLabels;
                            window.resumoProdutosBarChart.data.datasets[0].data = barData;
                            window.resumoProdutosBarChart.update();
                        } else {
                            window.resumoProdutosBarChart = new Chart(ctxResumoProdutos, {
                                type: 'bar',
                                data: { labels: barLabels, datasets: [{ data: barData, backgroundColor: 'rgba(139,92,246,0.7)', borderRadius: 4 }] },
                                options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { x: { display: false }, y: { display: false } } }
                            });
                        }
                    }'''
content_js = content_js.replace(old_produtos, new_produtos)

with open(script_path, 'w', encoding='utf-8') as f:
    f.write(content_js)

print('Dashboard summary charts injected successfully.')
