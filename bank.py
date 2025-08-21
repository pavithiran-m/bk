import sqlite3
from database import connect_db

def register_user(username, password):
    conn = connect_db()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        user_id = c.lastrowid
        c.execute("INSERT INTO accounts (user_id, balance) VALUES (?, ?)", (user_id, 0.0))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def login(username, password):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT id FROM users WHERE username = ? AND password = ?", (username, password))
    user = c.fetchone()
    conn.close()
    if user:
        return user[0]  # user_id
    return None

def check_balance(user_id):
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT balance FROM accounts WHERE user_id = ?", (user_id,))
    balance = c.fetchone()
    conn.close()
    if balance:
        return balance[0]
    return None

def deposit(user_id, amount):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE accounts SET balance = balance + ? WHERE user_id = ?", (amount, user_id))
    conn.commit()
    conn.close()

def withdraw(user_id, amount):
    current_balance = check_balance(user_id)
    if current_balance is None or current_balance < amount:
        return False
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE accounts SET balance = balance - ? WHERE user_id = ?", (amount, user_id))
    conn.commit()
    conn.close()
    return True
