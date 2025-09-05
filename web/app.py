import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request
from scraper.indonetwork_scraper import IndonetworkScraper
from scraper.kompass_scraper import KompassScraper

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    keyword = ""
    if request.method == "POST":
        keyword = request.form.get("keyword")

        scrapers = [
            IndonetworkScraper(),
            KompassScraper()
            # tambahkan scrapers lain kalau mau
        ]

        for scraper in scrapers:
            try:
                data = scraper.scrape(keyword, page=1)
                results.extend(data)
            except Exception as e:
                print(f"Error {scraper.__class__.__name__}: {e}")

    return render_template("index.html", results=results, keyword=keyword)

if __name__ == "__main__":
    app.run(debug=True)
