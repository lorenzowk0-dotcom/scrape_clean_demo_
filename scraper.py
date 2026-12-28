import csv
import re
from pathlib import Path
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

def clean_price(raw_price: str) -> float:
    digits = re.sub(r"[^0-9.]", "", raw_price)
    return round(float(digits), 2) if digits else 0.0

def clean_text(value: str) -> str:
    return " ".join(value.split()).strip()

def scrape_and_clean(url: str = BASE_URL, output_file: str = "clean_books.csv") -> list[dict]:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    seen_titles: set[str] = set()
    rows: list[dict] = []
    for card in soup.select("article.product_pod"):
        link_tag = card.select_one("h3 a")
        price_tag = card.select_one("p.price_color")
        stock_tag = card.select_one("p.instock.availability")
        rating_tag = card.select_one("p.star-rating")
        if not link_tag:
            continue
        title = clean_text(link_tag.get("title", link_tag.get_text()))
        title_key = title.lower()
        if not title or title_key in seen_titles:
            continue
        seen_titles.add(title_key)
        rating_word = rating_tag.get("class", ["", ""])[1] if rating_tag else ""
        relative_href = link_tag.get("href", "")
        rows.append({"title": title, "price_gbp": clean_price(price_tag.get_text() if price_tag else ""), "rating": RATING_MAP.get(rating_word, 0), "availability": clean_text(stock_tag.get_text() if stock_tag else ""), "product_url": urljoin(url, relative_href)})
    out_path = Path(output_file)
    fieldnames = ["title", "price_gbp", "rating", "availability", "product_url"]
    with out_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return rows

if __name__ == "__main__":
    cleaned = scrape_and_clean()
    print(f"Saved {len(cleaned)} cleaned rows to clean_books.csv")
