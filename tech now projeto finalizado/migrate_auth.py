import sqlite3
import os
from werkzeug.security import generate_password_hash

db_path = os.path.join('..', 'tech now', 'tech now.db')
conn = sqlite3.connect(db_path)
cur = conn.cursor()

try:
    # 1. Adicionar coluna senha na tabela clientes (se não existir)
    cur.execute("ALTER TABLE clientes ADD COLUMN senha TEXT")
    print("Coluna 'senha' adicionada em clientes.")
except sqlite3.OperationalError as e:
    if "duplicate column name" in str(e):
        print("A coluna 'senha' já existe em clientes.")
    else:
        raise e

# Definir senhas dummy para os clientes existentes
dummy_pwd = generate_password_hash("123456")
cur.execute("UPDATE clientes SET senha = ? WHERE senha IS NULL", (dummy_pwd,))

# 2. Criar tabela gerentes
cur.execute("""
CREATE TABLE IF NOT EXISTS gerentes (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    senha TEXT NOT NULL
)
""")
print("Tabela 'gerentes' garantida.")

# 3. Inserir gerente padrão
admin_email = "admin@technow.com.br"
cur.execute("SELECT ID FROM gerentes WHERE email = ?", (admin_email,))
if not cur.fetchone():
    admin_pwd = generate_password_hash("admin123")
    cur.execute("INSERT INTO gerentes (nome, email, senha) VALUES (?, ?, ?)", ("Administrador Geral", admin_email, admin_pwd))
    print("Gerente padrão inserido (admin@technow.com.br / admin123).")

conn.commit()
conn.close()
print("Migração concluída.")
