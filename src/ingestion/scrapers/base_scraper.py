# Reusable Template

import requests
from pathlib import Path
from markdownify import markdownify as md
from bs4 import BeautifulSoup

class BaseScraper:
    def __init__(self, base_url: str, out_dir: str):
        self.base_url = base_url
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)

    def fetch(self, url: str):
        """Fetch HTML content."""
        response = requests.get(url)
        response.raise_for_status()
        return response.text

    def extract_main(self, html: str):
        """Extract main content area — override per site."""
        raise NotImplementedError

    def save_markdown(self, content: str, filename: str):
        """Save markdown file."""
        path = self.out_dir / filename
        path.write_text(content, encoding="utf-8")

    def convert_html_to_md(self, html: str):
        return md(html)

    def scrape_page(self, url: str, filename: str):
        html = self.fetch(url)
        main_content = self.extract_main(html)
        markdown = self.convert_html_to_md(main_content)
        self.save_markdown(markdown, filename)
