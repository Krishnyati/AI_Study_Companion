import sqlite3

DATABASE_NAME = "database/study_companion.db"


def connect_db():
    conn = sqlite3.connect(DATABASE_NAME)
    return conn


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Chat History
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        question TEXT,
        answer TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Quiz Scores
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS quiz_scores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        subject TEXT,
        score INTEGER,
        total_marks INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Study Planner
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS study_planner(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        subject TEXT,
        study_date TEXT,
        completed INTEGER DEFAULT 0
    )
    """)
    # Analytics
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analytics(
        user_id INTEGER PRIMARY KEY,
        pdf_count INTEGER DEFAULT 0,
        quiz_count INTEGER DEFAULT 0,
        chat_count INTEGER DEFAULT 0,
        notes_count INTEGER DEFAULT 0,
        planner_count INTEGER DEFAULT 0,
        FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)
    

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_tables()
    print("Database created successfully!")