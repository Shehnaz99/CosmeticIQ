
import joblib

# Load the saved sentiment model
model = joblib.load("models/sentiment_model.pkl")

# New customer reviews
reviews = [
    "My skin feels soft",
    "My skin feels smooth",
    "My skin feels hydrated",
    "My skin feels dry",
    "My skin feels irritated",
    "This product made my skin glow",
    "This product damaged my skin",
    "I am happy with this moisturizer",
    "I am unhappy with this moisturizer",
    "The cream feels wonderful"
]

# Predict sentiments
predictions = model.predict(reviews)

# Display results
print("CosmeticIQ Sentiment Predictions")

for review, sentiment in zip(reviews, predictions):
    print("\nReview:", review)
    print("Sentiment:", sentiment)
