import pandas as pd
import matplotlib.pyplot as plt

# Load and clean
df = pd.read_csv("listings.csv.gz")
df = df[["id", "latitude", "longitude", "price"]].copy()
df["price"] = pd.to_numeric(
    df["price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)
df = df.dropna(subset=["price", "latitude", "longitude"])
df = df[(df["price"] > 0) & (df["price"] <= df["price"].quantile(0.99))]

# Map: one dot per listing, colour = price
plt.figure(figsize=(9, 8))
sc = plt.scatter(
    df["longitude"], df["latitude"],
    c=df["price"],
    cmap="viridis",
    s=6,
    alpha=0.7,
    vmax=df["price"].quantile(0.95)   # cap the colour scale so a few high prices don't wash it out
)
plt.colorbar(sc, label="Price per night")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Listings coloured by price")
plt.gca().set_aspect(1.6)   # roughly correct shape at Amsterdam's latitude
plt.tight_layout()
plt.savefig("q2_price_map.png")
plt.show()

print("Listings plotted:", len(df))