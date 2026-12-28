from fastapi import FastAPI
from scraper import scrape_and_clean

app = FastAPI(title="Scrape and CSV Cleanup API")

@app.post("/scrape")
def run_scrape():
    rows = scrape_and_clean()
    return {"row_count": len(rows), "sample": rows[:3], "csv_file": "clean_books.csv"}
