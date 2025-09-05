import requests
from bs4 import BeautifulSoup
from datetime import datetime
from db.mongo_client import companies
from utils.cleaner import clean_text
from utils.logger import logger

def scrape_yellowpages(keyword="software", page=1):
    headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/116.0.0.0 Safari/537.36"
}

    url = "https://www.yellowpages.co.id/search?what=software&page=1"
    logger.info(f"Scraping {url}")
    
    res = requests.get(url, timeout=10)
    print(res.status_code)
    if res.status_code != 200:
        logger.error(f"Gagal ambil halaman: {url}")
        return []

    soup = BeautifulSoup(res.text, "html.parser")

    items = []
    for div in soup.select(".item-box"):
        name = clean_text(div.select_one(".business-name").get_text()) if div.select_one(".business-name") else None
        phone = clean_text(div.select_one(".phone").get_text()) if div.select_one(".phone") else None
        address = clean_text(div.select_one(".address").get_text()) if div.select_one(".address") else None

        doc = {
            "name": name,
            "phone": phone,
            "address": address,
            "source": "yellowpages.co.id",
            "scraped_at": datetime.utcnow()
        }

        companies.update_one(
            {"name": name, "phone": phone},
            {"$set": doc},
            upsert=True
        )
        items.append(doc)

    logger.success(f"{len(items)} perusahaan berhasil disimpan")
    return items
