import re

def preprocess_text(text):

    # 1. Convert to lowercase
    text = text.lower()

    # 2. Remove punctuation and special characters
    text = re.sub(r"[^a-z\s]", "", text)

    # 3. Tokenization
    words = text.split()

    # 4. Remove stopwords
    stopwords = {"is", "a", "the", "this", "my", "very"}

    words = [word for word in words if word not in stopwords]

    return words


review = "THIS cream is NOT GOOD!!!"

result = preprocess_text(review)

print(result)
