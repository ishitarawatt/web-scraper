# 🕷️ Web Scraper — Product Data to CSV

> Collects product titles, prices and ratings from web pages and saves them to a spreadsheet-ready CSV.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-43B02A?style=flat-square)
![Requests](https://img.shields.io/badge/Requests-2C5BB4?style=flat-square)

## Features

- 🏷️ Extracts **title, price and rating**
- 📄 Handles **pagination** across multiple result pages
- ⏱️ Adds a **delay between requests** to be polite and avoid blocks
- 📤 Exports to **CSV**

## Files

| File | Purpose |
|---|---|
| `scraper.py` | The scraper |
| `products.csv` | Sample output |

## Run

```bash
git clone https://github.com/ishitarawatt/web-scraper.git
cd web-scraper
pip install requests beautifulsoup4
python scraper.py
```

## Tech stack

Python · Requests · BeautifulSoup

## Scrape responsibly

Check a site's terms of service and `robots.txt` before scraping, and keep the delay between requests.
