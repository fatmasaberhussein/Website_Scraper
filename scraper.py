
import csv
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


URL = "https://books.toscrape.com/"
TIMEOUT = 10
CSV_FILE = Path(__file__).resolve().parent / "books.csv"

CSV_FIELDS = ["title", "price", "rating"]


# ==========================================
# Fetch Page
# ==========================================

def fetch_page(url):
    """Fetch the HTML content of a webpage."""

    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
        response.encoding = response.apparent_encoding

        return response.text

    except requests.exceptions.Timeout:
        print("Error: The request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the website.")

    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: {error}")

    except requests.exceptions.RequestException as error:
        print(f"Request Error: {error}")

    return None


# ==========================================
# Extract Books
# ==========================================

def extract_books(html):
    """Extract book information from HTML content."""

    soup = BeautifulSoup(html, "html.parser")

    book_elements = soup.find_all(
        "article",
        class_="product_pod"
    )

    books = []

    for book in book_elements:
        title = book.find("h3").find("a")["title"]
        price = book.find("p", class_="price_color").text
        rating = book.find("p", class_="star-rating")["class"][1]

        books.append({
            "title": title,
            "price": price,
            "rating": rating
        })

    return books


# ==========================================
# Find Next Page
# ==========================================

def get_next_page_url(html, current_url):
    """Find the URL of the next page."""

    soup = BeautifulSoup(html, "html.parser")

    next_page = soup.find("li", class_="next")

    if next_page is None:
        return None

    link = next_page.find("a")

    if link is None or not link.get("href"):
        return None

    return urljoin(current_url, link["href"])


# ==========================================
# Scrape All Pages
# ==========================================

def scrape_all_books(start_url):
    """Extract books from all available pages."""

    all_books = []
    current_url = start_url
    visited_urls = set()

    while current_url and current_url not in visited_urls:

        visited_urls.add(current_url)

        html = fetch_page(current_url)

        if html is None:
            break

        books = extract_books(html)
        all_books.extend(books)

        current_url = get_next_page_url(
            html,
            current_url
        )

    return all_books


# ==========================================
# Display Books
# ==========================================

def display_books(books):
    """Display extracted books in the terminal."""

    for book in books:
        print(f"Title: {book['title']}")
        print(f"Price: {book['price']}")
        print(f"Rating: {book['rating']}")
        print("-" * 30)


# ==========================================
# Save Books to CSV
# ==========================================

def save_books_to_csv(books, filename=CSV_FILE):
    """Save extracted books to a CSV file."""

    with open(
        filename,
        mode="w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=CSV_FIELDS
        )

        writer.writeheader()
        writer.writerows(books)

    return Path(filename)


# ==========================================
# Main
# ==========================================

def main():
    books = scrape_all_books(URL)

    display_books(books)

    print(f"\nTotal books extracted: {len(books)}")

    csv_path = save_books_to_csv(books)

    print(f"CSV file saved: {csv_path}")


if __name__ == "__main__":
    main()
