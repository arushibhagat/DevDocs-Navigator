from .base_scraper import BaseScraper
from bs4 import BeautifulSoup

class FastAPIScraper(BaseScraper):
    def extract_main(self, html: str):
        soup = BeautifulSoup(html, "html.parser")

        # MkDocs main content container
        selectors = [
            "article.md-content__inner.markdown",
            "article.md-content__inner",
            "div.md-content__inner"
        ]

        for sel in selectors:
            found = soup.select_one(sel)
            if found:
                return str(found)

        # Fallback to <main>
        fallback = soup.find("main")
        return str(fallback) if fallback else html


def run():
    scraper = FastAPIScraper(
        base_url="https://fastapi.tiangolo.com",
        out_dir="data/raw/fastapi"
    )

    pages = {
        "tutorial.md": "/tutorial/",
        "path_params.md": "/tutorial/path-params/",
        "query_params.md": "/tutorial/query-params/",
        "body.md": "/tutorial/body/",
        "dependencies.md": "/tutorial/dependencies/"
    }

    for filename, route in pages.items():
        full_url = scraper.base_url + route
        print(f"Scraping FastAPI → {full_url}")
        scraper.scrape_page(full_url, filename)
