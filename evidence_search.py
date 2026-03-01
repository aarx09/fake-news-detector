import requests
from bs4 import BeautifulSoup
from urllib.parse import quote


def search_news(query):

    search_url = f"https://duckduckgo.com/html/?q={quote(query)}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(search_url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    links = []

    for a in soup.select("a.result__a"):

        href = a.get("href")

        if href:
            links.append(href)

        if len(links) >= 5:
            break

    return links