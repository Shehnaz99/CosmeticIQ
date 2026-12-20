
import csv
from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_score,
    train_test_split,
    GridSearchCV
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

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("model", LogisticRegression(max_iter=1000))
])

parameters = {
    "model__C": [0.1, 0.5, 1, 2, 5, 10]
}

skf = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

search = GridSearchCV(
    pipeline,
    parameters,
    cv=skf,
    scoring="accuracy"
)

search.fit(X_train, y_train)

print("Best parameters:", search.best_params_)
print("Best cross-validation accuracy:", search.best_score_)

best_model = search.best_estimator_

predictions = best_model.predict(X_test)

print("\nTest accuracy:", accuracy_score(y_test, predictions))
print("\nClassification Report:")
print(classification_report(y_test, predictions))
