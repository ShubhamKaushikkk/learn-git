import json

from fastapi import APIRouter
from product_model import Product
from database import product_collection
from redis_client import redis_client

router = APIRouter()

@router.post("/products/")
def create_product(product: Product):
    product_collection.insert_one(product.model_dump())
    return {"message": "Product created successfully!"}

@router.get("/products/{product_id}")
def get_product(product_id: int):
    # Check Redis cache first
    cached_product = redis_client.get(str(product_id))
    if cached_product:
        return {"source": "cache", "product": json.loads(cached_product)}

    # If not in cache, fetch from MongoDB
    product_data = product_collection.find_one({"id": product_id}, {"_id": 0})

    if not product_data:
        return {"message": "Product not found!"}
    
    # Cache the product data in Redis
    redis_client.setex(str(product_id), 60, json.dumps(product_data))
    return {"source": "database", "product": product_data}
