import sqlite3
import hashlib
from database.analytics import create_user_analytics

DATABASE = "database/study_companion.db"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_user(full_name, email, password):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users(full_name,email,password)
            VALUES(?,?,?)
            """,
            (full_name, email, hash_password(password))
        )

        conn.commit()

        # Get newly created user id
        user_id = cursor.lastrowid

        # Create analytics row for this user
        create_user_analytics(user_id)

        return True, "Registration Successful"

    except sqlite3.IntegrityError:

        return False, "Email already exists"

    finally:

        conn.close()


def login_user(email, password):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE email=? AND password=?
        """,
        (email, hash_password(password))
    )

    user = cursor.fetchone()

    conn.close()

    return user