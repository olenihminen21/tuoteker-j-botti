
E-commerce Product Scraper (Web Scraping to Excel)

An automated Python tool that extracts product names, prices, stock availability, and URLs across multiple pages and exports the cleaned data directly into a ready-to-use Excel spreadsheet (.xlsx).

Key Features

• Automated Data Collection: Scrapes dozens or hundreds of product listings in seconds.
• Clean Excel Output: Formats prices as numbers and organizes everything into structured columns.
• Rate-Limited Requests: Includes polite delays between page requests to avoid overloading target servers.

Tech Stack

• Python 3
• Requests & BeautifulSoup4 (HTTP requests and HTML parsing)
• Pandas & OpenPyXL (Data structuring and .xlsx export)

How to Run

1. Install dependencies:bash
pip install requests beautifulsoup4 pandas openpyxl
Use code with caution.
2. Run the script:bash
python tuotekerääjä.py
Use code with caution.
3. The output file verkkokaupan_tuotteet.xlsx will be generated automatically.
Need a custom web scraper or automated price tracker for a specific website? Feel free to reach out!
