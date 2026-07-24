import sqlite3
from shortener.models.url_model import URL
from shortener.db.database import get_connection
from nanoid import generate

class URLService:
    def __init__(self):
        self.db = get_connection()

    def create_short_url(self, original_url: str) -> URL:
        short_code = generate(size=7)
        while self._code_exists(short_code):
            short_code = generate(size=7)
        row = self.db.execute(
            "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
            (short_code, original_url)
        )
        self.db.commit()
        return URL(short_code=short_code, original_url=original_url, id=row.lastrowid)

    def get_url(self, short_code: str) -> URL | None:
        row = self.db.execute(
            "SELECT * FROM urls WHERE short_code = ?", (short_code,)
        ).fetchone()
        return URL.from_row(row) if row else None

    def increment_clicks(self, short_code: str) -> None:
        self.db.execute(
            "UPDATE urls SET click_count = click_count + 1 WHERE short_code = ?",
            (short_code,)
        )
        self.db.commit()

    def get_stats(self, short_code: str) -> URL | None:
        row = self.db.execute(
            "SELECT * FROM urls WHERE short_code = ?", (short_code,)
        ).fetchone()
        return URL.from_row(row) if row else None

    def _code_exists(self, code: str) -> bool:
        row = self.db.execute("SELECT 1 FROM urls WHERE short_code = ?", (code,)).fetchone()
        return row is not None
