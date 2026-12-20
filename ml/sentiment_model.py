
import csv
import joblib
from pathlib import Path
from collections import Counter

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer

X = []
y = []

with open("data/reviews.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        X.append(row["review"])
        y.append(row["sentiment"])

print("Total reviews:", len(X))
print("Sentiment distribution:", Counter(y))

assert len(X) == 294
assert Counter(y) == {
    "positive": 148,
    "negative": 146
}

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining reviews:", len(X_train))
print("Testing reviews:", len(X_test))

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("model", LogisticRegression(C=10, max_iter=1000))
])

pipeline.fit(X_train, y_train)

Path("models").mkdir(exist_ok=True)
joblib.dump(pipeline, "models/sentiment_model.pkl")

print("\nFinal model saved successfully!")

predictions = pipeline.predict(X_test)

print("\nTest Accuracy:", accuracy_score(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["negative", "positive"]
))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    labels=["negative", "positive"]
))

new_reviews = [
    "This moisturizer made my skin soft and glowing",
    "This cream caused itching and redness",
    "I love this product",
    "Very disappointed with the results",
    "My skin feels fresh and hydrated",
    "I hated the greasy feeling of this cream"
]

predictions = pipeline.predict(new_reviews)

print("\nTesting New Reviews:")

for review, sentiment in zip(new_reviews, predictions):
    print("\nReview:", review)
    print("Predicted Sentiment:", sentiment)
