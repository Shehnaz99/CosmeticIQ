
import joblib

from backend.database.db import (
    products_collection,
    reviews_collection
)

# Load the trained sentiment model
model = joblib.load("models/sentiment_model.pkl")


def add_review(product_name, review_text, rating):

    # Find the product
    product = products_collection.find_one({
        "product_name": product_name
    })

    if not product:
        print("Product not found!")
        return None

    # Predict sentiment
    sentiment = model.predict([review_text])[0]

    # Prepare review document
    review = {
        "product_id": product["_id"],
        "review_text": review_text,
        "rating": rating,
        "sentiment": sentiment
    }

    # Store review in MongoDB
    result = reviews_collection.insert_one(review)

    print("\nReview inserted successfully!")
    print("Review ID:", result.inserted_id)
    print("Review:", review_text)
    print("Predicted sentiment:", sentiment)
    return sentiment


# Test the functionality

if __name__ == "__main__":

    product_name = "Hydrating Face Moisturizer"

    while True:

        review_text = input("\nEnter your review (or type 'exit' to stop): ")

        if review_text.lower() == "exit":
            print("Review session ended!")
            break

        rating = int(input("Enter rating (1-5): "))

        if rating < 1 or rating > 5:
            print("Please enter a rating between 1 and 5.")
            continue

        add_review(product_name, review_text, rating)

