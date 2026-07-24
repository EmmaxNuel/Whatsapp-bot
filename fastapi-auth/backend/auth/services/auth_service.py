import sqlite3
import hashlib
from auth.models.user_model import User
from auth.db.database import get_connection

class AuthService:
    def __init__(self):
        self.db = get_connection()

    def _hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def register(self, username: str, email: str, password: str) -> User:
        password_hash = self._hash_password(password)
        cursor = self.db.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, password_hash)
        )
        self.db.commit()
        return User(id=cursor.lastrowid, username=username, email=email, password_hash=password_hash)

    def login(self, username: str, password: str) -> User | None:
        password_hash = self._hash_password(password)
        row = self.db.execute(
            "SELECT * FROM users WHERE username = ? AND password_hash = ?",
            (username, password_hash)
        ).fetchone()
        return User.from_row(row) if row else None

    def get_user(self, user_id: int) -> User | None:
        row = self.db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        return User.from_row(row) if row else None
