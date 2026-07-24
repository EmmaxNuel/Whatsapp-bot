from dataclasses import dataclass
from typing import Optional

@dataclass
class Order:
    product_id: int
    quantity: int
    customer_name: str
    customer_email: str
    status: str = "pending"
    id: Optional[int] = None
    created_at: str = ""

    @classmethod
    def from_row(cls, row):
        return cls(
            id=row["id"],
            product_id=row["product_id"],
            quantity=row["quantity"],
            customer_name=row["customer_name"],
            customer_email=row["customer_email"],
            status=row["status"],
            created_at=row["created_at"]
        )
