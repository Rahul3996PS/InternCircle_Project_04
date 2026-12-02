
import json
import time
import requests
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urljoin


# Website settings
BASE_URL = "https://quotes.toscrape.com"
HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper)"
}


# Scrape quotes from all available pages
def scrape():

    url = BASE_URL + "/"
    quotes = []

    print("\nStarting web scraper...\n")

    while url:

        print("Fetching:", url)

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

        except requests.exceptions.RequestException as error:
            print("Error fetching webpage:", error)
            break

        soup = BeautifulSoup(response.text, "html.parser")

        # Find all quote containers
        quote_boxes = soup.select("div.quote")

        for q in quote_boxes:

            text_element = q.select_one("span.text")
            author_element = q.select_one("small.author")

            # Check required elements exist
            if text_element is None or author_element is None:
                continue

            quote_text = text_element.get_text(strip=True)
            author = author_element.get_text(strip=True)

            # Extract tags
            tags = [
                tag.get_text(strip=True)
                for tag in q.select("a.tag")
            ]

            # Store quote details
            quote = {
                "text": quote_text,
                "author": author,
                "tags": tags
            }

            quotes.append(quote)

        # Find the Next page link
        next_page = soup.select_one("li.next a")

        if next_page:
            url = urljoin(BASE_URL, next_page["href"])
            time.sleep(1)
        else:
            url = None

    return quotes


# Save quotes into JSON file
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\nQuotes saved to quotes.json")


# Save quotes into readable text file
def save_text(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for number, quote in enumerate(quotes, start=1):

            file.write(f"Quote {number}\n")
            file.write("Quote: " + quote["text"] + "\n")
            file.write("Author: " + quote["author"] + "\n")
            file.write(
                "Tags: " + ", ".join(quote["tags"]) + "\n"
            )
            file.write("-" * 50 + "\n")

    print("Quotes saved to quotes.txt")


# Display summary of collected quotes
def show_summary(quotes):

    if not quotes:
        print("\nNo quotes were collected.")
        return

    authors = Counter(
        quote["author"] for quote in quotes
    )

    all_tags = []

    for quote in quotes:
        all_tags.extend(quote["tags"])

    tag_counts = Counter(all_tags)

    print("\n================================")
    print("        SCRAPING SUMMARY")
    print("================================")

    print("Total quotes collected:", len(quotes))

    if authors:
        author, count = authors.most_common(1)[0]
        print("Most quoted author:", author)
        print("Quotes by this author:", count)

    if tag_counts:
        tag, count = tag_counts.most_common(1)[0]
        print("Most common tag:", tag)
        print("Tag frequency:", count)


# Main function
def main():

    quotes = scrape()

    if not quotes:
        print("\nNo quotes collected. Please check your internet connection.")
        return

    save_json(quotes)
    save_text(quotes)
    show_summary(quotes)

    print("\nScraping completed successfully!")


# Run the program
if __name__ == "__main__":
    main()
