import sqlite3
from typing import Optional, List
from ecommerce.models.product_model import Product
from ecommerce.db.database import get_connection

class ProductService:
    def __init__(self):
        self.db = get_connection()

    def list_all(self) -> List[Product]:
        rows = self.db.execute("SELECT * FROM products ORDER BY created_at DESC").fetchall()
        return [Product.from_row(row) for row in rows]

    def get_by_id(self, product_id: int) -> Optional[Product]:
        row = self.db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        return Product.from_row(row) if row else None

    def create(self, name: str, price: float, description: str = "", stock: int = 0) -> Product:
        cursor = self.db.execute(
            "INSERT INTO products (name, description, price, stock) VALUES (?, ?, ?, ?)",
            (name, description, price, stock)
        )
        self.db.commit()
        return Product(id=cursor.lastrowid, name=name, description=description, price=price, stock=stock)

    def update(self, product_id: int, name: Optional[str] = None, price: Optional[float] = None, description: Optional[str] = None, stock: Optional[int] = None) -> Optional[Product]:
        existing = self.get_by_id(product_id)
        if not existing:
            return None
        new_name = name if name is not None else existing.name
        new_price = price if price is not None else existing.price
        new_desc = description if description is not None else existing.description
        new_stock = stock if stock is not None else existing.stock
        self.db.execute(
            "UPDATE products SET name = ?, description = ?, price = ?, stock = ? WHERE id = ?",
            (new_name, new_desc, new_price, new_stock, product_id)
        )
        self.db.commit()
        return self.get_by_id(product_id)

    def delete(self, product_id: int) -> bool:
        existing = self.get_by_id(product_id)
        if not existing:
            return False
        self.db.execute("DELETE FROM products WHERE id = ?", (product_id,))
        self.db.commit()
        return True

    def reduce_stock(self, product_id: int, quantity: int) -> bool:
        product = self.get_by_id(product_id)
        if not product or product.stock < quantity:
            return False
        self.db.execute(
            "UPDATE products SET stock = stock - ? WHERE id = ?",
            (quantity, product_id)
        )
        self.db.commit()
        return True
