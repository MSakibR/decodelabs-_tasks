from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Products API")

products = [
    {"id": 1, "name": "Laptop", "price": 800},
    {"id": 2, "name": "Phone", "price": 500},
]


class Product(BaseModel):
    id: int
    name: str
    price: float


@app.get("/")
def home():
    return {"message": "Welcome to Products API"}


@app.get("/products")
def get_products():
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


@app.post("/products", status_code=status.HTTP_201_CREATED)
def add_product(product: Product):

    if product.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than zero")

    products.append(product.model_dump())

    return {"message": "Product Added", "product": product}
