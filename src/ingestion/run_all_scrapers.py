from scrapers.scrape_fastapi import run as run_fastapi
from scrapers.scrape_langchain import run as run_langchain
from scrapers.scrape_docker import run as run_docker

if __name__ == "__main__":
    print("=== Scraping FastAPI Docs ===")
    run_fastapi()

    print("\n=== Scraping LangChain Docs ===")
    run_langchain()

    print("\n=== Scraping Docker Docs ===")
    run_docker()

    print("\n✔ All documentation scraped successfully!")