# Currency Converter

A simple Python CLI tool that converts an amount from one currency to another using live exchange rates.

## What it does

- Takes an amount, source currency code, and target currency code as input
- Fetches live exchange rates from the ExchangeRate API
- Converts and displays the result
- Handles invalid currency codes and failed API requests gracefully

## Tech Used

- Python
- ExchangeRate API (open.er-api.com)
- requests

## How to Run

1. Clone the repo
2. Install dependencies: pip install -r requirements.txt
3. Run: python main.py
4. Enter the amount, source currency code (e.g. USD), and target currency code (e.g. INR)