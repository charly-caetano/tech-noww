from app import app, db
from sqlalchemy import text
with app.app_context():
    res = db.session.execute(text("SELECT name FROM sqlite_master WHERE type='table';")).fetchall()
    print('Tables:', res)
