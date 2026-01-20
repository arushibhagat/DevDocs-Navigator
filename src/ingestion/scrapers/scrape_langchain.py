from .base_scraper import BaseScraper
from bs4 import BeautifulSoup

class LangChainScraper(BaseScraper):
    def extract_main(self, html: str):
        soup = BeautifulSoup(html, "html.parser")

        # Primary selector for LangChain docs
        main = soup.select_one("div.theme-doc-markdown.markdown")

        # Fallback if structure changes
        if not main:
            main = soup.find("main")

        return str(main) if main else html


def run():
    scraper = LangChainScraper(
        base_url="https://docs.langchain.com/oss/python/langchain",
        out_dir="data/raw/langchain"
    )

    pages = {
        "intro.md": "/overview",
        "models.md": "/models",
        "agents.md": "/agents",
        "tools.md": "/tools",
        "retrieval.md": "/retrieval",
        "messages.md": "/messages"   # Highly recommended
    }

    for filename, route in pages.items():
        full_url = scraper.base_url + route
        print(f"Scraping LangChain → {full_url}")
        scraper.scrape_page(full_url, filename)
