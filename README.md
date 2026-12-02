# Project 04: Web Scraper for Quotes

## Description
A Python web scraping project that collects quotes, authors, and tags from a practice website using Requests and BeautifulSoup.

## Features
- Fetches quotes from multiple pages.
- Extracts quote text, author names, and tags.
- Handles HTTP requests and errors.
- Saves collected data in JSON and text files.
- Displays a summary of collected quotes.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Website Used
https://quotes.toscrape.com/

This is a practice website designed for learning web scraping.

## Output Files
- `quotes.json` – Stores quotes in JSON format.
- `quotes.txt` – Stores quotes in readable text format.

## How to Run

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

Run the scraper:

```bash
python scraper.py
```

## Scraping Summary
Results from the current run:
- Total quotes collected: 100
- Most quoted author: Albert Einstein
- Most common tag: love

## Responsible Scraping
- Scrapes only publicly accessible practice pages.
- Uses a 1-second delay between page requests.
- Uses a request timeout.
- Does not collect personal information or access login-protected content.