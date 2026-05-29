import sqlite3
import os

db_path = os.path.join('..', 'tech now', 'tech now.db')
conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Create lista_desejos table
cur.execute('''
CREATE TABLE IF NOT EXISTS lista_desejos (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cliente INTEGER NOT NULL,
    id_produto INTEGER NOT NULL,
    data_adicao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(id_cliente) REFERENCES clientes(ID),
    FOREIGN KEY(id_produto) REFERENCES produtos(ID),
    UNIQUE(id_cliente, id_produto)
)
''')

conn.commit()
conn.close()

print("Tabela lista_desejos criada ou já existente.")
