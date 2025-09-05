from scraper.indonetwork_scraper import IndonetworkScraper
from scraper.kompass_scraper import KompassScraper

def run_all_scrapers(keyword):
    scrapers = [
        IndonetworkScraper(),
        KompassScraper()
    ]

    all_data = []
    for scraper in scrapers:
        try:
            print(f"🔍 Running {scraper.__class__.__name__}...")
            data = scraper.scrape(keyword, page=1)
            all_data.extend(data)
        except Exception as e:
            print(f"❌ Error in {scraper.__class__.__name__}: {e}")
    return all_data


if __name__ == "__main__":
    results = run_all_scrapers("software")
    print(f"Total hasil: {len(results)}")
    for r in results[:5]:  # contoh print 5 pertama
        print(r)
    print("Selesai semua scraper.")