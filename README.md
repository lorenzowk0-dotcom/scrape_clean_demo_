# Scrape and CSV Cleanup Demo

Scrapes public book listings into a deduplicated, normalized CSV file (`clean_books.csv`) and exposes a `POST /scrape` FastAPI endpoint.

## Run Locally
1. Run `py -m pip install -r requirements.txt`.
2. Run `py scraper.py` to generate `clean_books.csv`.
3. Run `py -m uvicorn app:app` and trigger `POST /scrape` at `/docs`.
