
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(
    title="Performance Testing Application",
    description="Sample application for performance testing",
    version="1.0.0"
)

Instrumentator().instrument(app).expose(app)


# Sample product data
products = [
    {
        "id": 1,
        "name": "Laptop",
        "category": "Electronics",
        "price": 55000,
        "stock": 20
    },
    {
        "id": 2,
        "name": "Mobile Phone",
        "category": "Electronics",
        "price": 25000,
        "stock": 50
    },
    {
        "id": 3,
        "name": "Headphones",
        "category": "Accessories",
        "price": 2000,
        "stock": 100
    },
    {
        "id": 4,
        "name": "Keyboard",
        "category": "Accessories",
        "price": 1500,
        "stock": 75
    },
    {
        "id": 5,
        "name": "Monitor",
        "category": "Electronics",
        "price": 12000,
        "stock": 30
    }
]

# In-memory order storage
orders = []


# Request model for creating an order
class OrderCreate(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)
    customer_id: int = Field(gt=0)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to the Performance Testing Framework",
        "status": "running"
    }


# Health endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Retrieve all products
@app.get("/products")
def get_products():
    return {
        "total_products": len(products),
        "products": products
    }


# Retrieve a product by ID
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


# Create a new order
@app.post("/orders", status_code=201)
def create_order(order: OrderCreate):
    product = next(
        (p for p in products if p["id"] == order.product_id),
        None
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if order.quantity > product["stock"]:
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )

    new_order = {
        "order_id": len(orders) + 1,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "customer_id": order.customer_id,
        "total_price": product["price"] * order.quantity,
        "status": "confirmed"
    }

    orders.append(new_order)

    return new_order


# Retrieve all orders
@app.get("/orders")
def get_orders():
    return {
        "total_orders": len(orders),
        "orders": orders
    }
