from .base_scraper import BaseScraper
from bs4 import BeautifulSoup

class DockerScraper(BaseScraper):
    def extract_main(self, html: str):
        soup = BeautifulSoup(html, "html.parser")

        # Hugo docs have inconsistent structure → cascade of fallbacks
        selectors = [
            "div.td-content__main",     # Most Docker pages
            "div.td-content",           # Many guides
            "main.page-content",        # Some reference pages
            "section#main-content",     # Occasional
            "section",                  # General fallback
            "main"
        ]

        for sel in selectors:
            found = soup.select_one(sel)
            if found:
                return str(found)

        # LAST-RESORT fallback (avoid returning None)
        return str(soup.body)


def run():
    scraper = DockerScraper(
        base_url="https://docs.docker.com",
        out_dir="data/raw/docker"
    )

    pages = {
        "getting_started.md": "/get-started/",
        "compose.md": "/compose/",
        "docker_cli.md": "/engine/reference/commandline/docker/",
        "build.md": "/build/",
        "images.md": "/engine/reference/commandline/images/"
    }

    for filename, route in pages.items():
        full_url = scraper.base_url + route
        print(f"Scraping Docker → {full_url}")
        scraper.scrape_page(full_url, filename)
