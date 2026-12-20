
from flask import Flask, request, jsonify
from flask_cors import CORS

from backend.routes.review_prediction import add_review
from backend.database.db import products_collection

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to CosmeticIQ API!"
    })


@app.route("/products", methods=["GET"])
def get_products():
    products = list(products_collection.find(
        {},
        {
            "_id": 0,
            "product_name": 1,
            "brand": 1,
            "category": 1,
            "price": 1,
            "skin_type": 1
        }
    ))

    return jsonify(products)


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)

    if not data or not all(
        key in data for key in ("product", "review", "rating")
    ):
        return jsonify({
            "error": "Please provide product, review and rating"
        }), 400

    review = data["review"]
    rating = data["rating"]
    product = data["product"]

    if not isinstance(review, str) or not review.strip():
        return jsonify({"error": "Review cannot be empty"}), 400

    if not isinstance(product, str) or not product.strip():
        return jsonify({"error": "Please select a valid product"}), 400

    if type(rating) is not int or rating < 1 or rating > 5:
        return jsonify({"error": "Rating must be between 1 and 5"}), 400

    # Remove unnecessary spaces
    review = review.strip()
    product = product.strip()

    try:
        sentiment = add_review(product, review, rating)

        if sentiment is None:
            return jsonify({"error": "Product not found"}), 404

        return jsonify({
            "review": review,
            "rating": rating,
            "predicted_sentiment": sentiment,
            "message": "Review saved successfully!"
        })

    except Exception as error:
        print("Prediction error:", error)
        return jsonify({
            "error": "Something went wrong while processing your review"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
