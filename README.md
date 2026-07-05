# Lead Scraper - Django/Flask Fix Finder

A multi-platform lead scraper that finds people who need Django, Flask, and API fixes across the web.

## Features

- Scrapes **Reddit**, **Stack Overflow**, **GitHub**, **Twitter/X**, and **Quora**
- Filters out "FOR HIRE" posts (only finds people who NEED help)
- Web dashboard to view and filter leads
- Export leads to CSV for cold emailing
- No API keys required (uses RSS and public data)

## Tech Stack

- Python
- Flask
- BeautifulSoup4
- Feedparser
- Requests

## Installation

```bash
git clone https://github.com/kcollino39/lead-scraper.git
cd lead-scraper
pip install -r requirements.txt
python app.py