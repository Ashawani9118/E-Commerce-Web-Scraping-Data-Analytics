"""Beginner-friendly scraper for the Books to Scrape practice website."""
from pathlib import Path
from urllib.parse import urljoin
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
OUTPUT_FILE = Path("data/books_raw.csv")
HEADERS = {"User-Agent": "EducationalStudentScraper/1.0"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_soup(url: str) -> BeautifulSoup:
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def scrape_catalogue() -> list[dict]:
    next_url = BASE_URL
    visited = set()
    books = []

    while next_url and next_url not in visited:
        visited.add(next_url)
        print(f"Scraping: {next_url}")
        soup = get_soup(next_url)

        for item in soup.select("article.product_pod"):
            title = item.select_one("h3 a")
            price = item.select_one(".price_color")
            availability = item.select_one(".availability")
            rating_tag = item.select_one("p.star-rating")
            if not all((title, price, availability, rating_tag)):
                continue

            rating_word = next(
                (word for word in rating_tag.get("class", []) if word in RATING_MAP),
                None,
            )
            books.append({
                "title": title.get("title", title.get_text(strip=True)),
                "price_gbp": price.get_text(strip=True).replace("£", ""),
                "rating": RATING_MAP.get(rating_word),
                "availability": " ".join(availability.get_text(" ", strip=True).split()),
                "product_url": urljoin(next_url, title.get("href", "")),
            })

        next_link = soup.select_one("li.next a")
        next_url = urljoin(next_url, next_link["href"]) if next_link else None
        time.sleep(0.5)

    return books


def main() -> None:
    books = scrape_catalogue()
    if not books:
        print("No books collected. Check connection and HTML selectors.")
        return
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(books).drop_duplicates(subset=["product_url"])
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
    print(f"Saved {len(df)} unique books to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
