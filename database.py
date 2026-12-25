
import sqlite3

DB_NAME = "medicine.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            brands TEXT,
            general_use TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_medicine(name, brands, general_use):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO medicines (name, brands, general_use)
        VALUES (?, ?, ?)
    """, (name, brands, general_use))

    conn.commit()
    conn.close()



def get_medicine(name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM medicines
        WHERE LOWER(name) = LOWER(?)
        OR (
            ',' || REPLACE(LOWER(brands), ' ', '') || ','
        ) LIKE '%,' || LOWER(?) || ',%'
    """, (name, name))

    result = cursor.fetchone()
    conn.close()

    return result

def get_all_medicines():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM medicines")
    results = cursor.fetchall()

    conn.close()
    return results
