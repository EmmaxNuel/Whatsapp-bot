from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class URL:
    short_code: str
    original_url: str
    created_at: str = ""
    click_count: int = 0
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row):
        return cls(
            id=row["id"],
            short_code=row["short_code"],
            original_url=row["original_url"],
            created_at=row["created_at"],
            click_count=row["click_count"]
        )
