import requests
from bs4 import BeautifulSoup
from .base_scraper import BaseScraper

class IndonetworkScraper(BaseScraper):
    def scrape(self, keyword: str, page: int = 1):
        url = f"https://www.indonetwork.co.id/search?keywords={keyword}&page={page}"
        headers = {"User-Agent": "Mozilla/5.0"}
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")

        items = []
        for div in soup.select(".company-list .item-company"):
            name = div.select_one(".company-name")
            address = div.select_one(".company-address")
            
            items.append({
                "name": name.get_text(strip=True) if name else None,
                "address": address.get_text(strip=True) if address else None,
                "source": "indonetwork.co.id"
            })
        return items
