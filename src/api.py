from fastapi import FastAPI
from src.database import Database
from src.models import Product

app = FastAPI()
db = Database()

@app.post("/products")
def add_product(p: Product):
    return {"id": db.add_product(p)}

@app.get("/products")
def list_products():
    return db.get_all_products()