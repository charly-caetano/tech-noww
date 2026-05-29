import sqlite3
import os

db_path = os.path.join('..', 'tech now', 'tech now.db')
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT sql FROM sqlite_master WHERE type='table';")
for row in cur.fetchall():
    if row[0]:
        print(row[0])
