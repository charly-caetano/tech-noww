import sqlite3
import os
import uuid

db_path = os.path.join('..', 'tech now', 'tech now.db')
conn = sqlite3.connect(db_path)
cur = conn.cursor()

try:
    cur.execute("ALTER TABLE vendas ADD COLUMN codigo_pedido TEXT")
    print("Coluna 'codigo_pedido' adicionada em vendas.")
except sqlite3.OperationalError as e:
    if "duplicate column name" in str(e):
        print("A coluna 'codigo_pedido' já existe em vendas.")
    else:
        raise e

# Gerar códigos para as vendas já existentes
cur.execute("SELECT ID FROM vendas WHERE codigo_pedido IS NULL")
vendas_sem_codigo = cur.fetchall()

for (vid,) in vendas_sem_codigo:
    # Gera um código curto, ex: PED-A1B2C3
    codigo = f"PED-{uuid.uuid4().hex[:6].upper()}"
    cur.execute("UPDATE vendas SET codigo_pedido = ? WHERE ID = ?", (codigo, vid))

conn.commit()
conn.close()
print("Migração de vendas concluída.")
