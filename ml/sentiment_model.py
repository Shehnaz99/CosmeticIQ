from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score

# Customer reviews
X = [
    "Amazing moisturizer",
    "Very good product",
    "Loved this cream",
    "Worst product ever",
    "Waste of money",
    "Very bad quality",
    "Excellent for dry skin",
    "Not worth buying",
    "Really helpful product",
    "I hate this cream"
]

# Sentiment labels
y = [
    "positive",
    "positive",
    "positive",
    "negative",
    "negative",
    "negative",
    "positive",
    "negative",
    "positive",
    "negative"
]

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Training reviews:", len(X_train))
print("Testing reviews:", len(X_test))

# Convert text into numerical values
tfidf = TfidfVectorizer()

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# Create and train the model
model = LogisticRegression()
model.fit(X_train_tfidf, y_train)

# Make predictions
y_pred = model.predict(X_test_tfidf)

print("\nPredicted sentiments:", y_pred)
print("Actual sentiments:", y_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")
print(cm)

print("\nClassification Report:")

print(classification_report(y_test, y_pred))
