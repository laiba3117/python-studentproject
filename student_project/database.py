import sqlite3

def connect():
    return sqlite3.connect("students.db")

def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        username TEXT PRIMARY KEY,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        course TEXT
    )
    """)

    cursor.execute("INSERT OR IGNORE INTO users VALUES ('admin', 'admin123')")
    conn.commit()
    conn.close()

def check_login(username, password):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                   (username, password))
    result = cursor.fetchone()
    conn.close()
    return result

def insert_student(name, age, course):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, age, course) VALUES (?,?,?)",
                   (name, age, course))
    conn.commit()
    conn.close()

def get_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()

def update_student(student_id, name, age, course):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE students SET name=?, age=?, course=? WHERE id=?
    """, (name, age, course, student_id))
    conn.commit()
    conn.close()
