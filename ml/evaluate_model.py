
import csv
import joblib
from collections import Counter
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

model = joblib.load("models/sentiment_model.pkl")

X = []
y = []

with open("data/real_reviews.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        X.append(row["review"])
        y.append(row["sentiment"])

print("Total evaluation reviews:", len(X))
print("Sentiment distribution:", Counter(y))

if not X:
    raise ValueError("The evaluation dataset is empty!")

if set(y) != {"positive", "negative"}:
    raise ValueError("Dataset must contain positive and negative reviews!")

predictions = model.predict(X)

print("\nEvaluation Accuracy:", accuracy_score(y, predictions))

print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y,
        predictions,
        labels=["negative", "positive"]
    )
)

print("\nClassification Report:")
print(
    classification_report(
        y,
        predictions,
        labels=["negative", "positive"],
        zero_division=0
    )
)

print("\nIncorrect Predictions:")

for review, actual, predicted in zip(X, y, predictions):
    if actual != predicted:
        print("\nReview:", review)
        print("Actual Sentiment:", actual)
        print("Predicted Sentiment:", predicted)

print("\nEvaluation completed!")
