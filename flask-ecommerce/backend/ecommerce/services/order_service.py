import sqlite3
from typing import Optional, List
from ecommerce.models.order_model import Order
from ecommerce.models.product_model import Product
from ecommerce.db.database import get_connection
from ecommerce.services.product_service import ProductService


class OrderService:
    def __init__(self):
        self.db = get_connection()

    def list_all(self) -> List[Order]:
        rows = self.db.execute("SELECT * FROM orders ORDER BY created_at DESC").fetchall()
        return [Order.from_row(row) for row in rows]

    def get_by_id(self, order_id: int) -> Optional[Order]:
        row = self.db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
        return Order.from_row(row) if row else None

    def create(self, product_id: int, quantity: int, customer_name: str, customer_email: str) -> Optional[Order]:
        product_svc = ProductService()
        product = product_svc.get_by_id(product_id)
        if not product or product.stock < quantity:
            return None
        product_svc.reduce_stock(product_id, quantity)
        cursor = self.db.execute(
            "INSERT INTO orders (product_id, quantity, customer_name, customer_email) VALUES (?, ?, ?, ?)",
            (product_id, quantity, customer_name, customer_email)
        )
        self.db.commit()
        return Order(id=cursor.lastrowid, product_id=product_id, quantity=quantity, customer_name=customer_name, customer_email=customer_email)

    def update_status(self, order_id: int, status: str) -> Optional[Order]:
        order = self.get_by_id(order_id)
        if not order:
            return None
        self.db.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
        self.db.commit()
        return self.get_by_id(order_id)

    def delete(self, order_id: int) -> bool:
        existing = self.get_by_id(order_id)
        if not existing:
            return False
        self.db.execute("DELETE FROM orders WHERE id = ?", (order_id,))
        self.db.commit()
        return True
