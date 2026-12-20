
import csv

keywords = [
    "dry",
    "irritated",
    "glow",
    "wonderful",
    "soft",
    "hydrated"
]

with open("data/reviews.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for keyword in keywords:
        print(f"\n--- Reviews containing '{keyword}' ---")

        for row in reader:
            if keyword in row["review"].lower():
                print(row["sentiment"], ":", row["review"])

        file.seek(0)
        reader = csv.DictReader(file)
