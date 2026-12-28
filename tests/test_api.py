from unittest.mock import patch
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_post_scrape_returns_expected_keys_and_sample_limit():
    fake_rows = [
        {"title": "Book 1", "price": 10.0},
        {"title": "Book 2", "price": 12.5},
        {"title": "Book 3", "price": 15.0},
        {"title": "Book 4", "price": 20.0},
    ]
    with patch("app.scrape_and_clean", return_value=fake_rows):
        response = client.post("/scrape")

    assert response.status_code == 200
    body = response.json()
    assert body["row_count"] == 4
    assert len(body["sample"]) == 3
    assert body["csv_file"] == "clean_books.csv"


def test_post_scrape_with_empty_rows():
    with patch("app.scrape_and_clean", return_value=[]):
        response = client.post("/scrape")

    assert response.status_code == 200
    assert response.json() == {
        "row_count": 0,
        "sample": [],
        "csv_file": "clean_books.csv",
    }


def test_get_scrape_rejected_with_405():
    response = client.get("/scrape")
    assert response.status_code == 405
