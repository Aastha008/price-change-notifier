import requests
from bs4 import BeautifulSoup

class Scraper:
    @staticmethod
    def get_price(url: str, selector: str = "span.price") -> float:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.text, "html.parser")
        element = soup.select_one(selector)
        if not element:
            raise ValueError(f"Could not find price at {url}")
        return float(element.text.replace("$", "").replace(",", ""))