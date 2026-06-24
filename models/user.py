from database import get_db
from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, id, username, email, password, location=None, skills=None, is_admin=0, created_at=None):
        self.id = id
        self.username = username
        self.email = email
        self.password = password
        self.location = location
        self.skills = skills
        self.is_admin = bool(is_admin)
        self.created_at = created_at

    @staticmethod
    def get_by_id(user_id):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(**dict(row))
        return None

    @staticmethod
    def get_by_email(email):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(**dict(row))
        return None

    @staticmethod
    def create(username, email, password, location=None, skills=None):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (username, email, password, location, skills)
            VALUES (?, ?, ?, ?, ?)
        """, (username, email, password, location, skills))
        conn.commit()
        conn.close()