from typing import List, Tuple

import httpx

from bs4 import BeautifulSoup     # web scraping library

UPSTOX_URL = (
"https://upstox.com/"
"stocks-market/"
"share-market-listed-company-in-india/"
)

def fetch_upstox_companies(
) -> List[Tuple[str, str]]:
    
    response = httpx.get(
        UPSTOX_URL,
        timeout=15
    )

    response.raise_for_status()   # succeed or not

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    links = soup.find_all("a")   # find <a>

    companies = []      # example - APPLE, https://www.apple.com

    for link in links:

        name = link.get_text(

        )

        href = link.get("href")

        if (
            "/stocks/" not in href
        ):
            continue

        full_url = (
            f"https://upstox.com{href}"
        )

        companies.append(
            (name, full_url)
        )

        return companies






