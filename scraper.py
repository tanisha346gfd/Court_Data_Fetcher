# scraper.py (for demo - mocked data)
def scrape_case_details(case_type, case_number, filing_year):
    result = {
        "parties": "SABNAM vs JAHID",
        "filing_date": "18-06-2020",
        "hearing_date": "29-04-2025",
        "pdf_link": "https://example.com/fake-order.pdf"
    }
    return {
        "parsed": result,
        "raw_html": "<html>Mocked HTML</html>",
        "error": None
    }
