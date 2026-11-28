import pandas as pd
import matplotlib.pyplot as plt

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Load and clean
df = pd.read_csv("listings.csv.gz")
df = df[["id", "neighbourhood_cleansed", "room_type", "price"]].copy()
df["price"] = pd.to_numeric(
    df["price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)
df = df.dropna(subset=["price"])
df = df[(df["price"] > 0) & (df["price"] <= df["price"].quantile(0.99))]

# 1a. Price by neighbourhood
by_n = df.groupby("neighbourhood_cleansed")["price"].agg(["count", "mean", "median"])
by_n = by_n[by_n["count"] >= 30].sort_values("median", ascending=False).round(1)
print("Price by neighbourhood (30+ listings)")
print(by_n)

# 1b. Price by neighbourhood and room type
pivot = df.pivot_table(index="neighbourhood_cleansed", columns="room_type",
                       values="price", aggfunc="median").round(1)
print("\nMedian price by neighbourhood and room type")
print(pivot)

# Chart 1: median price by neighbourhood
by_n["median"].sort_values().plot(kind="barh", figsize=(10, 7))
plt.xlabel("Median price per night")
plt.title("Median price by neighbourhood")
plt.tight_layout()
plt.savefig("q1_price_by_neighbourhood.png")
plt.show()

# Chart 2: price spread by room type
df.boxplot(column="price", by="room_type", figsize=(9, 5), showfliers=False)
plt.suptitle("")
plt.title("Price by room type")
plt.ylabel("Price per night")
plt.tight_layout()
plt.savefig("q1_price_by_room_type.png")
plt.show()