"""Clean scraped book data and create analysis outputs."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

INPUT_FILE = Path("data/books_raw.csv")
OUTPUT_DIR = Path("output")


def main() -> None:
    if not INPUT_FILE.exists():
        raise FileNotFoundError("Run 'python scraper.py' before analysis.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(INPUT_FILE)
    df["price_gbp"] = pd.to_numeric(df["price_gbp"], errors="coerce")
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df.dropna(subset=["title", "price_gbp", "rating"])
    df = df.drop_duplicates(subset=["product_url"])

    df.to_csv(OUTPUT_DIR / "books_cleaned.csv", index=False)
    df.to_excel(OUTPUT_DIR / "books_cleaned.xlsx", index=False)

    print(f"Total books: {len(df)}")
    print(f"Average price: £{df['price_gbp'].mean():.2f}")
    print(f"Average rating: {df['rating'].mean():.2f}/5")
    print("Books by rating:")
    print(df["rating"].value_counts().sort_index())

    plt.figure(figsize=(8, 5))
    df["price_gbp"].plot(kind="hist", bins=15, edgecolor="black")
    plt.title("Distribution of Book Prices")
    plt.xlabel("Price (GBP)")
    plt.ylabel("Number of books")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "price_distribution.png")
    plt.close()

    plt.figure(figsize=(7, 5))
    df["rating"].value_counts().sort_index().plot(kind="bar")
    plt.title("Number of Books by Star Rating")
    plt.xlabel("Star rating")
    plt.ylabel("Number of books")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "rating_counts.png")
    plt.close()
    print(f"Outputs saved in {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
