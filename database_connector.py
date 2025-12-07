import sqlite3

DB_FILE = "data.db"

# Підключення до бази даних
def create_connection():
    conn = sqlite3.connect(DB_FILE)
    return conn

# Створення таблиці users, якщо її ще немає
def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Отримати всіх користувачів
def get_all_users():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age FROM users")
    rows = cursor.fetchall()
    conn.close()
    users = [{"id": r[0], "name": r[1], "age": r[2]} for r in rows]
    return users

# Додати користувача
def add_user(name, age):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (name, age))
    conn.commit()
    conn.close()

# Отримати користувача по id
def get_user_by_id(user_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, age FROM users WHERE id=?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "name": row[1], "age": row[2]}
    return None

# Оновити користувача
def update_user(user_id, name, age):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET name=?, age=? WHERE id=?", (name, age, user_id))
    conn.commit()
    conn.close()

# Видалити користувача
def delete_user(user_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()
