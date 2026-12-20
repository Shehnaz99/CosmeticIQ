
import csv
from collections import Counter

positive_reviews = [
    "My dry skin feels comfortable after using this moisturizer",
    "This cream helped improve my dry skin",
    "My face feels soft and smooth",
    "My skin looks brighter and healthier",
    "The moisturizer keeps my face hydrated",
    "I am very happy with this skincare product",
    "My skin feels nourished after application",
    "This lotion leaves my skin feeling supple",
    "I noticed a healthy glow on my face",
    "The cream feels gentle on my skin",
    "My skin texture has improved",
    "This product makes my face feel fresh",
    "My sensitive skin tolerates this cream well",
    "The moisturizer absorbs nicely into my skin",
    "My face feels moisturized throughout the day",
    "This product reduced the roughness of my skin",
    "My skin feels soft and hydrated",
    "The cream improved the appearance of my skin",
    "I love how smooth my skin feels",
    "This moisturizer works wonderfully"
]

negative_reviews = [
    "This cream made my skin dry and rough",
    "My face became irritated after using this product",
    "The moisturizer caused redness on my skin",
    "My skin feels tight and uncomfortable",
    "This product failed to hydrate my skin",
    "I am disappointed with this moisturizer",
    "The lotion made my skin itchy",
    "My face became dry after application",
    "This cream caused an unpleasant reaction",
    "My skin looks worse after using this product",
    "The moisturizer did not improve my dry skin",
    "I experienced burning after applying this cream",
    "This product made my skin flaky",
    "My face feels irritated and uncomfortable",
    "The cream caused excessive dryness",
    "I noticed redness after applying the lotion",
    "This moisturizer leaves my skin feeling rough",
    "My skin became itchy and dry",
    "The product did not suit my skin",
    "I am unhappy with the results"
]

with open("data/reviews.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    existing = list(reader)

counts = Counter(row["sentiment"] for row in existing)

assert len(existing) == 200, "Expected exactly 200 existing reviews!"
assert counts == {"positive": 100, "negative": 100}, "Existing dataset is not balanced!"

with open("data/reviews.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["review", "sentiment"])

    for review in positive_reviews:
        writer.writerow({
            "review": review,
            "sentiment": "positive"
        })

    for review in negative_reviews:
        writer.writerow({
            "review": review,
            "sentiment": "negative"
        })

print("Added 40 skincare reviews successfully!")
print("Total reviews:", len(existing) + 40)
