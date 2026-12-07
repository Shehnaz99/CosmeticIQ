from db import products_collection

# Sample cosmetic product
product = {
    "product_name": "Hydrating Face Moisturizer",
    "brand": "GlowCare",
    "category": "Moisturizer",
    "price": 499,
    "skin_type": ["Dry", "Normal"]
}

# Insert product into MongoDB
result = products_collection.insert_one(product)

print("Product inserted successfully!")
print("Product ID:", result.inserted_id)