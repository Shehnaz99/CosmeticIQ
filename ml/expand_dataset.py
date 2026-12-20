
import csv

positive_reviews = [
    "My skin feels hydrated and fresh",
    "This cream gives excellent moisture",
    "The lotion feels light on my face",
    "My dry skin feels much better",
    "I love the smooth texture",
    "This moisturizer absorbs very quickly",
    "My face looks healthy and glowing",
    "The cream keeps my skin soft",
    "Excellent product for daily use",
    "I am very satisfied with this moisturizer",
    "The formula feels gentle and soothing",
    "My skin feels nourished after application",
    "This product works wonderfully",
    "The moisturizer is worth the money",
    "I love its refreshing fragrance",
    "My skin feels comfortable all day",
    "The cream spreads very easily",
    "It gives my face a natural glow",
    "Great hydration without stickiness",
    "I would happily buy this again",
    "This lotion improved my skin texture",
    "The moisturizer feels silky and smooth",
    "My face stays moisturized for hours",
    "A great product for sensitive skin",
    "The cream makes my skin feel fresh",
    "I noticed visible improvement in dryness",
    "This product exceeded my expectations",
    "The lightweight formula is excellent",
    "My skin feels soft every morning",
    "I really enjoy using this cream",
    "The product has a pleasant fragrance",
    "It works well with my skincare routine",
    "My face feels smooth and refreshed",
    "The quality is impressive",
    "This moisturizer is perfect for winter",
    "I am happy with the results",
    "The cream provides lasting hydration",
    "My skin looks brighter than before",
    "It leaves no uncomfortable residue",
    "The product feels luxurious",
    "Very pleased with this purchase",
    "This lotion is easy to apply",
    "My skin feels healthy and moisturized",
    "The cream has a lovely consistency",
    "It helped make my skin softer",
    "An excellent addition to my routine",
    "The moisturizer feels comfortable under makeup",
    "I love how fresh my face feels",
    "This cream is gentle and effective",
    "Definitely a good skincare purchase"
]

negative_reviews = [
    "This cream made my skin extremely dry",
    "The moisturizer feels sticky on my face",
    "My skin became red after application",
    "I dislike the strong fragrance",
    "This product caused uncomfortable itching",
    "The cream did not moisturize my skin",
    "My face became oily after using it",
    "The lotion feels heavy and greasy",
    "I regret purchasing this moisturizer",
    "The product caused several breakouts",
    "It made my skin feel rough",
    "The cream takes forever to absorb",
    "I am unhappy with the results",
    "This moisturizer irritated my face",
    "The texture is unpleasant",
    "It was a waste of money",
    "My skin became uncomfortable after use",
    "The product smells terrible",
    "I noticed no improvement in dryness",
    "This cream does not suit my skin",
    "The moisturizer leaves a greasy layer",
    "I experienced redness and irritation",
    "The product quality is disappointing",
    "It failed to keep my skin hydrated",
    "The lotion feels too thick",
    "I would never purchase this again",
    "My face started itching immediately",
    "The cream caused small pimples",
    "This product is disappointing",
    "The fragrance gives me a headache",
    "My skin feels worse after using it",
    "The moisturizer is difficult to spread",
    "I am not satisfied with this cream",
    "The product is overpriced and ineffective",
    "It left my skin feeling tight",
    "The packaging was damaged",
    "This lotion did not work for me",
    "My face became irritated and dry",
    "The cream feels uncomfortable throughout the day",
    "I dislike the oily finish",
    "The product failed to meet expectations",
    "It caused an unpleasant reaction",
    "The moisturizer feels cheap",
    "My skin looks dull after using this",
    "The cream has a very thick consistency",
    "I noticed more dryness after application",
    "This was a disappointing experience",
    "The lotion does not absorb properly",
    "I would not recommend this product",
    "The moisturizer made my skin itchy"
]

assert len(positive_reviews) == 50
assert len(negative_reviews) == 50

with open("data/reviews.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    existing = list(reader)

assert len(existing) == 100, "Expected exactly 100 existing reviews!"

with open("data/reviews.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    for review in positive_reviews:
        writer.writerow([review, "positive"])

    for review in negative_reviews:
        writer.writerow([review, "negative"])

print("50 positive reviews added.")
print("50 negative reviews added.")
print("Total reviews:", len(existing) + 100)
