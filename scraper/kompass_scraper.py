import requests
from bs4 import BeautifulSoup
from .base_scraper import BaseScraper

class KompassScraper(BaseScraper):
    def scrape(self, keyword: str, page: int = 1):
        url = f"https://id.kompass.com/en/searchCompanies/{keyword}/page-{page}/"
        headers = {"User-Agent": "Mozilla/5.0"}
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")

        items = []
        for div in soup.select(".search-list .company-card"):
            name = div.select_one(".company-card__name a")
            address = div.select_one(".company-card__address")
            
            items.append({
                "name": name.get_text(strip=True) if name else None,
                "address": address.get_text(strip=True) if address else None,
                "source": "kompass.com"
            })
        return items
