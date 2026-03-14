from __future__ import annotations

import time
from datetime import datetime
from typing import Iterable

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://fashion-studio.dicoding.dev"
DEFAULT_START_PAGE = 1
DEFAULT_END_PAGE = 50
REQUEST_TIMEOUT = 15
RATE_LIMIT_SECONDS = 0.2


def build_page_urls(page: int) -> list[str]:
    if page <= 1:
        return [f"{BASE_URL}/"]
    return [
        f"{BASE_URL}/page{page}/",
        f"{BASE_URL}/page/{page}/",
        f"{BASE_URL}/?page={page}",
    ]


def fetch_html(url: str, timeout: int = REQUEST_TIMEOUT) -> str:
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (ETL-Pipeline; +https://dicoding.com)",
            "Accept": "text/html,application/xhtml+xml",
        }
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        return response.text
    except Exception as exc: 
        print(f"[extract] fetch_html failed for {url}: {exc}")
        return ""


def _clean_text(value: str | None) -> str | None:
    if value is None:
        return None
    text = " ".join(value.split())
    return text.strip()


def parse_product_card(card) -> dict | None:
    try:
        title_el = card.select_one(".product-title, h3, h2, h1")
        price_el = card.select_one(".price")

        detail_elements = card.find_all(["p", "li", "span"])
        detail_texts = []
        for el in detail_elements:
            classes = " ".join(el.get("class", [])).lower()
            if "price" in classes or "product-title" in classes:
                continue
            detail_texts.append(el.get_text(" ", strip=True))

        title = _clean_text(title_el.get_text(strip=True) if title_el else None)
        price = _clean_text(price_el.get_text(strip=True) if price_el else None)

        rating = None
        colors = None
        size = None
        gender = None

        for text in detail_texts:
            lower = text.lower()
            if lower.startswith("rating"):
                rating = text
            elif "colors" in lower:
                colors = text
            elif lower.startswith("size"):
                size = text
            elif lower.startswith("gender"):
                gender = text

        return {
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Colors": colors,
            "Size": size,
            "Gender": gender,
        }
    except Exception as exc:
        print(f"[extract] parse_product_card failed: {exc}")
        return None


def _find_product_cards(soup: BeautifulSoup) -> Iterable:
    selectors = [
        ".product-details",
        ".product-card",
        ".product",
        ".card",
    ]
    for selector in selectors:
        cards = soup.select(selector)
        if cards:
            return cards

    # Fallback: find any div with a class containing "product"
    return soup.find_all(
        lambda tag: tag.name == "div"
        and tag.get("class")
        and "product" in " ".join(tag.get("class")).lower()
    )


def parse_page(html: str, timestamp: str | None = None) -> list[dict]:
    try:
        soup = BeautifulSoup(html, "html.parser")
        cards = _find_product_cards(soup)
        products: list[dict] = []
        for card in cards:
            product = parse_product_card(card)
            if product:
                if timestamp:
                    product["timestamp"] = timestamp
                products.append(product)
        return products
    except Exception as exc:
        print(f"[extract] parse_page failed: {exc}")
        return []


def scrape_all_pages(
    start_page: int = DEFAULT_START_PAGE,
    end_page: int = DEFAULT_END_PAGE,
    rate_limit_seconds: float = RATE_LIMIT_SECONDS,
) -> list[dict]:
    timestamp = datetime.now().isoformat(sep=" ", timespec="seconds")
    all_products: list[dict] = []
    for page in range(start_page, end_page + 1):
        page_products: list[dict] = []
        for url in build_page_urls(page):
            html = fetch_html(url)
            if not html:
                continue
            page_products = parse_page(html, timestamp=timestamp)
            if page_products:
                break
        all_products.extend(page_products)
        time.sleep(rate_limit_seconds)
    return all_products


__all__ = [
    "build_page_urls",
    "fetch_html",
    "parse_product_card",
    "parse_page",
    "scrape_all_pages",
]