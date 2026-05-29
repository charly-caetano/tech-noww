import os
index_path = os.path.join('templates', 'index.html')
with open(index_path, 'r', encoding='utf-8') as f:
    content = f.read()

socket_io_script = '''
    <!-- Socket.io -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <script>
        const socket = io();
        socket.on('nova_venda', function(data) {
            alert('Nova Venda em Tempo Real! ' + data.message);
            // Atualiza os dados chamando carregarDadosDashboard novamente
            if (typeof carregarDadosDashboard === "function") {
                carregarDadosDashboard();
            }
        });
    </script>
</body>
'''
content = content.replace('</body>', socket_io_script)

# Add flash messages
flash_script = '''
<div id="flash-messages">
    {% with messages = get_flashed_messages(with_categories=true) %}
      {% if messages %}
        {% for category, message in messages %}
          <div class="alert alert-{{ category }}">{{ message }}</div>
        {% endfor %}
      {% endif %}
    {% endwith %}
</div>
'''
content = content.replace('<div class="dashboard">', flash_script + '\n<div class="dashboard">')

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('index.html updated for SocketIO and Flash')
