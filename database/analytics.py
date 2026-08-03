import sqlite3

DATABASE_NAME = "database/study_companion.db"


def connect_db():
    return sqlite3.connect(DATABASE_NAME)


def create_user_analytics(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO analytics(user_id)
        VALUES(?)
    """, (user_id,))

    conn.commit()
    conn.close()


def increment_chat(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE analytics
        SET chat_count = chat_count + 1
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()


def increment_pdf(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE analytics
        SET pdf_count = pdf_count + 1
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()


def increment_quiz(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE analytics
        SET quiz_count = quiz_count + 1
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()


def increment_notes(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE analytics
        SET notes_count = notes_count + 1
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()


def increment_planner(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE analytics
        SET planner_count = planner_count + 1
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()


def get_analytics(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT pdf_count,
               quiz_count,
               chat_count,
               notes_count,
               planner_count
        FROM analytics
        WHERE user_id=?
    """, (user_id,))

    data = cursor.fetchone()

    conn.close()

    return data