
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["cosmeticiq"]

products_collection = db["products"]
reviews_collection = db["reviews"]

print("Connected to CosmeticIQ database!")

product = products_collection.find_one({
    "product_name": "Hydrating Face Moisturizer"
})

if product:
    review = {
        "product_id": product["_id"],
        "review_text": "This moisturizer keeps my skin hydrated, but it feels a little greasy.",
        "rating": 4
    }

    result = reviews_collection.insert_one(review)

    print("Review inserted successfully!")
    print("Review ID:", result.inserted_id)
else:
    print("Product not found!")
