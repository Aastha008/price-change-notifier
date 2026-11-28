import sqlite3
from typing import List, Optional
from src.models import Product, PriceHistory

class Database:
    def __init__(self, db_path: str = "prices.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_tables()

    def _create_tables(self):
        self.conn.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, url TEXT, name TEXT, target_price REAL, last_price REAL)")
        self.conn.execute("CREATE TABLE IF NOT EXISTS history (product_id INTEGER, price REAL, timestamp TEXT)")

    def add_product(self, p: Product):
        cursor = self.conn.execute("INSERT INTO products (url, name, target_price) VALUES (?, ?, ?)", (str(p.url), p.name, p.target_price))
        return cursor.lastrowid

    def get_all_products(self) -> List[Product]:
        cursor = self.conn.execute("SELECT id, url, name, target_price, last_price FROM products")
        return [Product(id=r[0], url=r[1], name=r[2], target_price=r[3], last_price=r[4]) for r in cursor.fetchall()]

    def update_price(self, product_id: int, price: float):
        self.conn.execute("UPDATE products SET last_price = ? WHERE id = ?", (price, product_id))
        self.conn.execute("INSERT INTO history (product_id, price, timestamp) VALUES (?, ?, datetime('now'))", (product_id, price))
        self.conn.commit()