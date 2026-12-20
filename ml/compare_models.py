
import csv
from collections import Counter

from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_score,
    train_test_split
)
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

X = []
y = []

with open("data/reviews.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        X.append(row["review"])
        y.append(row["sentiment"])

print("Total reviews:", len(X))
print("Sentiment distribution:", Counter(y))

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

models = {
    "Unigrams and Bigrams": (1, 2),
    "Unigrams, Bigrams and Trigrams": (1, 3)
}

skf = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

for name, ngram_range in models.items():

    print("\n" + "=" * 50)
    print("Model:", name)

    pipeline = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(ngram_range=ngram_range)
        ),
        (
            "model",
            LogisticRegression(max_iter=1000)
        )
    ])

    scores = cross_val_score(
        pipeline,
        X_train,
        y_train,
        cv=skf,
        scoring="accuracy"
    )

    print("Cross-validation scores:", scores)
    print("Average CV accuracy:", scores.mean())

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    print("Test accuracy:", accuracy_score(y_test, predictions))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))
