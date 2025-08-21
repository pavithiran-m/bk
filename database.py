import sqlite3

def connect_db():
    conn = sqlite3.connect('bank.db')
    return conn

def create_tables():
    conn = connect_db()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
                )''')
    c.execute('''CREATE TABLE IF NOT EXISTS accounts (
                user_id INTEGER PRIMARY KEY,
                balance REAL NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
                )''')
    conn.commit()
    conn.close()
