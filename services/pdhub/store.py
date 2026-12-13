import json, sqlite3
from pathlib import Path
from .models import Product

class Store:
    def __init__(self, path: str):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.execute("CREATE TABLE IF NOT EXISTS products (id TEXT PRIMARY KEY, payload TEXT NOT NULL)")
        self.db.commit()
    def put(self, product: Product):
        self.db.execute("INSERT OR REPLACE INTO products VALUES (?,?)", (product.pseudonym_id, product.model_dump_json()))
        self.db.commit()
    def all(self):
        return [Product.model_validate_json(r[0]) for r in self.db.execute("SELECT payload FROM products")]
    def get(self, pid):
        row = self.db.execute("SELECT payload FROM products WHERE id=?", (pid,)).fetchone()
        return Product.model_validate_json(row[0]) if row else None
