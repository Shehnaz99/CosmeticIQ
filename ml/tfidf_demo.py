from sklearn.feature_extraction.text import TfidfVectorizer

# Sample customer reviews
reviews = [
    "moisturizer is amazing",
    "moisturizer is good",
    "cream is amazing"
]

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer()

# Convert text into numerical values
tfidf_matrix = vectorizer.fit_transform(reviews)

# Display words
print("Words:", vectorizer.get_feature_names_out())

# Display numerical values
print("\nTF-IDF Matrix:")
print(tfidf_matrix.toarray())
