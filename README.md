# E-Commerce Web Scraping & Data Analytics

**Trainee:** Ashawani Singh | **Duration:** 30 days | **Level:** Beginner  
**Practice source:** https://books.toscrape.com/

## Overview
An educational Python project that scrapes book catalogue data from the Books to Scrape practice website, cleans it with pandas, exports CSV/Excel files, and creates simple charts.

## Features
- Extract book title, price (GBP), star rating, availability, and product URL.
- Follow catalogue pagination.
- Remove duplicate product URLs.
- Export raw and cleaned data to CSV and Excel.
- Generate price-distribution and rating-count charts.

## Setup
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
``

## Run
```bash
python scraper.py
python analysis.py
``
Outputs are written to `data/` and `output/`.

## Files
- `scraper.py` — catalogue scraper with pagination.
- `analysis.py` — cleaning, summary statistics, Excel export, and charts.
- `requirements.txt` — required packages.
- `INTERNSHIP_PLAN.md` — 30-day learning schedule.

## Responsible use
Books to Scrape is a practice site. For other websites, check terms of service and robots.txt, comply with applicable laws, use reasonable delays, and never collect personal or sensitive information.

**Portfolio note:** Add screenshots and findings from your own successful runs. This self-learning project is not a company-issued internship or proof of attendance.
