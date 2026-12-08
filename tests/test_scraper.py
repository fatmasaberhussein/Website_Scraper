
import csv
import requests
import scraper


# ==========================================
# Test HTML
# ==========================================

def make_html(title, next_page=None):
    next_link = ""

    if next_page:
        next_link = f"""
        <li class="next">
            <a href="{next_page}">next</a>
        </li>
        """

    return f"""
    <html>
        <body>
            <article class="product_pod">
                <h3>
                    <a href="book.html" title="{title}">
                        {title}
                    </a>
                </h3>
                <p class="price_color">£25.99</p>
                <p class="star-rating Three"></p>
            </article>

            {next_link}
        </body>
    </html>
    """


# ==========================================
# Fetch Page Tests
# ==========================================

def test_fetch_page_success(monkeypatch):
    class FakeResponse:
        text = "<html>Success</html>"
        apparent_encoding = "utf-8"

        def raise_for_status(self):
            pass

    def fake_get(url, timeout):
        assert url == scraper.URL
        assert timeout == scraper.TIMEOUT
        return FakeResponse()

    monkeypatch.setattr(scraper.requests, "get", fake_get)

    assert scraper.fetch_page(scraper.URL) == "<html>Success</html>"


def test_fetch_page_timeout(monkeypatch, capsys):
    def fake_get(url, timeout):
        raise requests.exceptions.Timeout

    monkeypatch.setattr(scraper.requests, "get", fake_get)

    assert scraper.fetch_page(scraper.URL) is None
    assert "timed out" in capsys.readouterr().out


def test_fetch_page_connection_error(monkeypatch, capsys):
    def fake_get(url, timeout):
        raise requests.exceptions.ConnectionError

    monkeypatch.setattr(scraper.requests, "get", fake_get)

    assert scraper.fetch_page(scraper.URL) is None
    assert "Could not connect" in capsys.readouterr().out


def test_fetch_page_http_error(monkeypatch, capsys):
    def fake_get(url, timeout):
        raise requests.exceptions.HTTPError("404 Not Found")

    monkeypatch.setattr(scraper.requests, "get", fake_get)

    assert scraper.fetch_page(scraper.URL) is None
    assert "HTTP Error" in capsys.readouterr().out


# ==========================================
# Extract Books Tests
# ==========================================

def test_extract_one_book():
    books = scraper.extract_books(make_html("Test Book"))

    assert len(books) == 1

    assert books[0] == {
        "title": "Test Book",
        "price": "£25.99",
        "rating": "Three"
    }


def test_extract_multiple_books():
    html = make_html("Book One") + make_html("Book Two")

    books = scraper.extract_books(html)

    assert len(books) == 2
    assert books[0]["title"] == "Book One"
    assert books[1]["title"] == "Book Two"


def test_extract_books_when_no_books_exist():
    html = "<html><body>No books</body></html>"

    assert scraper.extract_books(html) == []


# ==========================================
# Next Page Tests
# ==========================================

def test_get_next_page_url():
    html = make_html("Book One", "catalogue/page-2.html")

    result = scraper.get_next_page_url(
        html,
        "https://books.toscrape.com/"
    )

    assert result == "https://books.toscrape.com/catalogue/page-2.html"


def test_get_next_page_url_absolute_link():
    html = make_html(
        "Book One",
        "https://books.toscrape.com/catalogue/page-2.html"
    )

    result = scraper.get_next_page_url(
        html,
        "https://books.toscrape.com/"
    )

    assert result == "https://books.toscrape.com/catalogue/page-2.html"


def test_get_next_page_when_no_next_exists():
    html = make_html("Last Book")

    assert scraper.get_next_page_url(
        html,
        "https://books.toscrape.com/catalogue/page-50.html"
    ) is None


def test_get_next_page_when_link_is_missing():
    html = """
    <html>
        <body>
            <li class="next"></li>
        </body>
    </html>
    """

    assert scraper.get_next_page_url(
        html,
        "https://books.toscrape.com/"
    ) is None


# ==========================================
# Scrape All Pages Tests
# ==========================================

def test_scrape_all_pages(monkeypatch):
    first_url = "https://books.toscrape.com/"
    second_url = "https://books.toscrape.com/catalogue/page-2.html"

    pages = {
        first_url: make_html("Book One", "catalogue/page-2.html"),
        second_url: make_html("Book Two")
    }

    requested_urls = []

    def fake_fetch(url):
        requested_urls.append(url)
        return pages.get(url)

    monkeypatch.setattr(scraper, "fetch_page", fake_fetch)

    books = scraper.scrape_all_books(first_url)

    assert len(books) == 2
    assert books[0]["title"] == "Book One"
    assert books[1]["title"] == "Book Two"
    assert requested_urls == [first_url, second_url]


def test_scrape_stops_when_fetch_fails(monkeypatch):
    first_url = "https://books.toscrape.com/"

    monkeypatch.setattr(
        scraper,
        "fetch_page",
        lambda url: None
    )

    books = scraper.scrape_all_books(first_url)

    assert books == []


def test_scrape_stops_after_page_failure(monkeypatch):
    first_url = "https://books.toscrape.com/"
    second_url = "https://books.toscrape.com/catalogue/page-2.html"

    def fake_fetch(url):
        if url == first_url:
            return make_html("Book One", "catalogue/page-2.html")

        return None

    monkeypatch.setattr(scraper, "fetch_page", fake_fetch)

    books = scraper.scrape_all_books(first_url)

    assert len(books) == 1
    assert books[0]["title"] == "Book One"


def test_scrape_does_not_visit_same_page_twice(monkeypatch):
    first_url = "https://books.toscrape.com/"

    html = make_html("Book One", first_url)

    requested_urls = []

    def fake_fetch(url):
        requested_urls.append(url)
        return html

    monkeypatch.setattr(scraper, "fetch_page", fake_fetch)

    books = scraper.scrape_all_books(first_url)

    assert len(books) == 1
    assert requested_urls == [first_url]


# ==========================================
# Display Tests
# ==========================================

def test_display_books(capsys):
    books = [{
        "title": "Test Book",
        "price": "£25.99",
        "rating": "Three"
    }]

    scraper.display_books(books)

    output = capsys.readouterr().out

    assert "Test Book" in output
    assert "£25.99" in output
    assert "Three" in output


def test_display_empty_books(capsys):
    scraper.display_books([])

    assert capsys.readouterr().out == ""


# ==========================================
# CSV Tests
# ==========================================

def test_save_books_to_csv(tmp_path):
    books = [
        {
            "title": "Book One",
            "price": "£25.99",
            "rating": "Three"
        },
        {
            "title": "Book Two",
            "price": "£30.50",
            "rating": "Five"
        }
    ]

    filename = tmp_path / "books.csv"

    result = scraper.save_books_to_csv(
        books,
        filename
    )

    assert result == filename
    assert filename.exists()

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert reader.fieldnames == ["title", "price", "rating"]
    assert len(rows) == 2
    assert rows[0]["title"] == "Book One"
    assert rows[1]["price"] == "£30.50"


def test_save_books_to_csv_with_unicode(tmp_path):
    books = [
        {
            "title": "كتاب تجريبي",
            "price": "£20.00",
            "rating": "Four"
        }
    ]

    filename = tmp_path / "unicode_books.csv"

    scraper.save_books_to_csv(books, filename)

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert rows[0]["title"] == "كتاب تجريبي"


def test_save_empty_books_to_csv(tmp_path):
    filename = tmp_path / "empty_books.csv"

    scraper.save_books_to_csv([], filename)

    assert filename.exists()

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert reader.fieldnames == ["title", "price", "rating"]
    assert rows == []


# ==========================================
# Main Tests
# ==========================================

def test_main(monkeypatch, capsys):
    books = [{
        "title": "Test Book",
        "price": "£25.99",
        "rating": "Three"
    }]

    monkeypatch.setattr(
        scraper,
        "scrape_all_books",
        lambda url: books
    )

    monkeypatch.setattr(
        scraper,
        "display_books",
        lambda items: None
    )

    monkeypatch.setattr(
        scraper,
        "save_books_to_csv",
        lambda items: "books.csv"
    )

    scraper.main()

    output = capsys.readouterr().out

    assert "Total books extracted: 1" in output
    assert "CSV file saved" in output
