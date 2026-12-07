from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Select database
db = client["cosmeticiq"]

# Select collections
products_collection = db["products"]
reviews_collection = db["reviews"]

print("Connected to CosmeticIQ database!")