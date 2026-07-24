from dataclasses import dataclass, field
from typing import Optional

@dataclass
class User:
    username: str
    email: str
    password_hash: str
    id: Optional[int] = None
    created_at: str = ""

    @classmethod
    def from_row(cls, row):
        return cls(
            id=row["id"],
            username=row["username"],
            email=row["email"],
            password_hash=row["password_hash"],
            created_at=row["created_at"]
        )
