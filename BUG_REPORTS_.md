# Defect Reports for Scrape and CSV Cleanup API

## Report 1: Unhandled scraper failure returns HTTP 500 on POST /scrape
* **Severity:** High
* **Priority:** High
* **Status:** Open
* **Environment:** Local FastAPI app (app.py) calling scrape_and_clean() from scraper.py
* **Steps to reproduce:**
  1. Start the FastAPI server running app.py.
  2. Trigger POST /scrape when the target site is unreachable, times out, or changes HTML markup.
  3. Inspect the HTTP status code and JSON response body.
* **Expected result:** Endpoint catches upstream request or parsing errors and returns HTTP 502 or 503 with a structured error message instead of crashing.
* **Actual result:** run_scrape() calls scrape_and_clean() directly without exception handling, allowing raised errors to bubble up as an unhandled HTTP 500 response.

## Report 2: Hardcoded csv_file value returned regardless of scraper output
* **Severity:** Medium
* **Priority:** Medium
* **Status:** Open
* **Environment:** Local FastAPI app (app.py)
* **Steps to reproduce:**
  1. Run POST /scrape when scrape_and_clean() returns an empty list or writes to another filename.
  2. Inspect the returned JSON keys (row_count, sample, and csv_file).
* **Expected result:** csv_file reflects the actual file written on disk (or null when row_count is 0).
* **Actual result:** run_scrape() always returns the literal string clean_books.csv even if zero rows were scraped or no file was created.

## Report 3: Wrong HTTP method on /scrape returns HTTP 405
* **Severity:** Low
* **Priority:** Low
* **Status:** Verified
* **Environment:** Local FastAPI app (app.py)
* **Steps to reproduce:**
  1. Send GET /scrape in a browser or HTTP client instead of POST /scrape.
  2. Inspect the status code and JSON body.
* **Expected result:** FastAPI rejects GET with HTTP 405 Method Not Allowed because /scrape triggers a write to clean_books.csv.
* **Actual result:** Confirmed during endpoint checks that only POST is accepted on /scrape.
