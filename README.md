# Roanoke Regional Chamber Directory Scraper

> **Archived Project Note:** This is a historical web scraping project archived for portfolio reference. The target Roanoke Regional Chamber of Commerce directory layout or HTML structure may have changed since this code was written.

## Overview

A lightweight Python scraper that crawls the Roanoke Regional Chamber of Commerce online business directory (`business.roanokechamber.org/list`) across all alphabetical index pages and exports member profiles to a structured CSV file.

## Features

- Traverses the alphabetical directory toolbar (`A–Z` / numeric listings).
- Visits each member detail page and parses structured `itemprop` and GrowthZone card elements via XPath.
- Extracts 27 fields per business: name, categories, full street address, phone numbers, fax, email, website, about section, business hours, social media links (Facebook, Twitter/X, LinkedIn, and all listed links), up to three representative contacts (name, title, phone), and source URL.
- Streams records incrementally to `Dataset.csv`.

## Project Structure

```text
roanoke-chamber-directory-scraper/
├── roanokechamber.py    # Directory crawler and XPath parser
├── requirements.txt     # Python dependencies
├── .gitignore
└── README.md
```

## Tech Stack

- **HTTP Client:** `requests`
- **HTML Parsing:** `scrapy` (`Selector` / XPath)
- **Data Output:** Python standard library `csv`

## Setup & Usage

### Installation

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Running the Scraper

```bash
python roanokechamber.py
```

Extracted records will be written to `Dataset.csv` in the working directory.

## Disclaimer

This repository is provided for educational and portfolio demonstration purposes only. Always respect target websites' Terms of Service, `robots.txt`, and rate limits.
