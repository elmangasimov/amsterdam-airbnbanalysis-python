import pandas as pd
import matplotlib.pyplot as plt

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Load and clean
df = pd.read_csv("listings.csv.gz")
cols = ["id", "room_type", "accommodates", "price", "minimum_nights",
        "number_of_reviews", "review_scores_rating"]
df = df[cols].copy()
df["price"] = pd.to_numeric(
    df["price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)
df = df.dropna(subset=["price"])
df = df[(df["price"] > 0) & (df["price"] <= df["price"].quantile(0.99))]

# Group: 7+ nights minimum vs. under 7
df["stay_type"] = df["minimum_nights"].apply(
    lambda n: "7+ nights minimum" if n >= 7 else "Under 7 nights"
)

# Summary comparison
summary = df.groupby("stay_type").agg(
    listings=("id", "count"),
    avg_price=("price", "mean"),
    median_price=("price", "median"),
    avg_reviews=("number_of_reviews", "mean"),
    avg_rating=("review_scores_rating", "mean"),
    avg_guests=("accommodates", "mean"),
).round(2)
print("Long vs. short minimum stay")
print(summary)

# Room type mix inside each group (%)
mix = (pd.crosstab(df["stay_type"], df["room_type"], normalize="index") * 100).round(1)
print("\nRoom type mix within each group (%)")
print(mix)

# Chart: share of listings and median price
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
summary["listings"].plot(kind="bar", ax=ax[0], rot=0)
ax[0].set_title("Number of listings")
ax[0].set_xlabel("")
summary["median_price"].plot(kind="bar", ax=ax[1], rot=0)
ax[1].set_title("Median price per night")
ax[1].set_xlabel("")
plt.tight_layout()
plt.savefig("q3_stay_comparison.png")
plt.show()