
from backend.database.db import products_collection

product = {
    "product_name": "Hydrating Face Moisturizer",
    "brand": "GlowCare",
    "category": "Moisturizer",
    "price": 499,
    "skin_type": ["Dry", "Normal"]
}

result = products_collection.update_one(
    {"product_name": product["product_name"]},
    {"$setOnInsert": product},
    upsert=True
)

if result.upserted_id:
    print("Product inserted successfully!")
    print("Product ID:", result.upserted_id)
else:
    print("Product already exists. No duplicate created.")

