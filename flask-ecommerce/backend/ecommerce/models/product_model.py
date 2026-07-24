from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Product:
    name: str
    description: str = ""
    price: float = 0.0
    stock: int = 0
    id: Optional[int] = None
    created_at: str = ""

    @classmethod
    def from_row(cls, row):
        return cls(
            id=row["id"],
            name=row["name"],
            description=row.get("description", ""),
            price=row["price"],
            stock=row["stock"],
            created_at=row["created_at"]
        )
