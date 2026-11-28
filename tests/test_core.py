import pytest
from src.database import Database
from src.models import Product
from pydantic import HttpUrl

def test_db_operations():
    db = Database(":memory:")
    # Use a valid HttpUrl string
    p = Product(url="https://example.com", name="Test", target_price=10.0)
    pid = db.add_product(p)
    assert pid > 0
    products = db.get_all_products()
    assert len(products) == 1