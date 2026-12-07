
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Training data
reviews = [
    "amazing product",
    "very good moisturizer",
    "love this cream",
    "terrible product",
    "very bad experience",
    "waste of money",
    "product is okay",
    "average moisturizer",
    "nothing special"
]

# Sentiment labels
sentiments = [
    "positive",
    "positive",
    "positive",
    "negative",
    "negative",
    "negative",
    "neutral",
    "neutral",
    "neutral"
]

# Convert text into numerical features
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(reviews)

# Train Logistic Regression
model = LogisticRegression()
model.fit(X, sentiments)

# Test with a new review
new_review = ["this is an amazing moisturizer"]

new_review_vector = vectorizer.transform(new_review)

prediction = model.predict(new_review_vector)

print("Customer Review:", new_review[0])
print("Predicted Sentiment:", prediction[0])
