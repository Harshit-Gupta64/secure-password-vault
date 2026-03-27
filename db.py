import sqlite3

def get_connection():
    conn = sqlite3.connect("vault.db")
    return conn

def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        username TEXT PRIMARY KEY,
        master_hash TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS passwords(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        site TEXT,
        site_username TEXT,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()