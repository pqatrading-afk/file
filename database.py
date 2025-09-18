import sqlite3

def init_db():
    conn = sqlite3.connect("company.db")
    c = conn.cursor()

    # Khách hàng
    c.execute("""CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        debt REAL DEFAULT 0
    )""")

    # Hàng hóa
    c.execute("""CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        category TEXT,
        price REAL,
        stock REAL DEFAULT 0
    )""")

    # Dữ liệu mẫu
    c.execute("INSERT OR IGNORE INTO customers (id, name, phone, debt) VALUES (1, 'Công ty A', '0123456789', 1000000)")
    c.execute("INSERT OR IGNORE INTO products (id, name, category, price, stock) VALUES (1, 'Thép cuộn', 'Nguyên vật liệu', 12000, 100)")
    c.execute("INSERT OR IGNORE INTO products (id, name, category, price, stock) VALUES (2, 'Sơn chống rỉ', 'Thương mại', 50000, 50)")

    conn.commit()
    conn.close()
