
import csv
import shutil
from pathlib import Path

file_path = Path("data/reviews.csv")
backup_path = Path("data/reviews_before_expansion.csv")

new_reviews = [
    ("I absolutely love how this moisturizer feels", "positive"),
    ("My skin looks healthier after using this cream", "positive"),
    ("This lotion makes my face feel silky", "positive"),
    ("I am delighted with these results", "positive"),
    ("The cream absorbed beautifully into my skin", "positive"),
    ("This is my favorite skincare product", "positive"),
    ("My complexion looks brighter and healthier", "positive"),
    ("The moisturizer worked wonderfully for me", "positive"),
    ("This moisturizer is worth every penny", "positive"),
    ("This product leaves my skin glowing", "positive"),
    ("The texture is light and comfortable", "positive"),
    ("My skin feels softer every day", "positive"),
    ("My skin stays hydrated for hours", "positive"),
    ("This cream gave my skin a healthy glow", "positive"),
    ("The results are better than expected", "positive"),
    ("I really enjoy using this lotion", "positive"),
    ("The moisturizer feels comfortable on my skin", "positive"),
    ("This product is gentle on my skin", "positive"),
    ("The moisturizer has a pleasant texture", "positive"),
    ("I am impressed by how well it works", "positive"),

    ("I hated the greasy feeling of this cream", "negative"),
    ("This moisturizer made my face uncomfortable", "negative"),
    ("My skin became red after using this product", "negative"),
    ("The lotion left an unpleasant sticky layer", "negative"),
    ("I regret purchasing this skincare product", "negative"),
    ("This cream caused painful breakouts", "negative"),
    ("My face felt irritated throughout the day", "negative"),
    ("This product failed to deliver the promised results", "negative"),
    ("This moisturizer made my skin feel rough", "negative"),
    ("My skin showed no improvement at all", "negative"),
    ("The texture feels heavy and unpleasant", "negative"),
    ("This lotion caused excessive oiliness", "negative"),
    ("My skin reacted badly to this cream", "negative"),
    ("I am frustrated with the poor results", "negative"),
    ("The product left my face feeling greasy", "negative"),
    ("This cream made my skin uncomfortable and itchy", "negative"),
    ("I will not purchase this product again", "negative"),
    ("The moisturizer caused more irritation", "negative"),
    ("My face felt dry and tight after application", "negative"),
    ("This product was a waste of money", "negative")
]

with open(file_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

existing_reviews = {
    row["review"].strip().lower()
    for row in rows
}

candidate_reviews = [review.lower() for review, _ in new_reviews]

if len(candidate_reviews) != len(set(candidate_reviews)):
    raise ValueError("New review list contains duplicates!")

duplicates = [
    review for review, _ in new_reviews
    if review.strip().lower() in existing_reviews
]

if duplicates:
    print("Some reviews already exist. No changes made:")
    for review in duplicates:
        print("-", review)
    raise SystemExit

if backup_path.exists():
    print("Backup already exists. No changes made.")
    raise SystemExit

shutil.copy2(file_path, backup_path)

with open(file_path, "a", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(new_reviews)

print("New reviews added:", len(new_reviews))
print("Positive reviews added:", sum(s == "positive" for _, s in new_reviews))
print("Negative reviews added:", sum(s == "negative" for _, s in new_reviews))
print("Backup created:", backup_path)
print("Dataset expansion completed!")
