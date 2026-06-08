#!/usr/bin/env python3

import requests
from bs4 import BeautifulSoup
import cowsay
import random
import itertools
import json
import os
import hashlib
from datetime import date
from urllib.parse import unquote
from colored import Fore, Style

CACHE_DIR = os.path.expanduser("~/.cache/jargon")
os.makedirs(CACHE_DIR, exist_ok=True)

TODAY = date.today().isoformat()

colors = [
    Fore.RED, Fore.YELLOW, Fore.GREEN,
    Fore.CYAN, Fore.BLUE, Fore.MAGENTA,
]
color_cycle = itertools.cycle(colors)


def rainbow_text(text):
    return ''.join(next(color_cycle) + ch + Style.RESET for ch in text)


def _cache_path(key):
    return os.path.join(CACHE_DIR, f"{key}-{TODAY}.json")


def _load_cache(key):
    path = _cache_path(key)
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None


def _save_cache(key, data):
    with open(_cache_path(key), "w") as f:
        json.dump(data, f)


def get_word():
    cached = _load_cache("word")
    if cached:
        return cached

    try:
        r = requests.get("https://www.bgjargon.com/word/random", timeout=5)
        soup = BeautifulSoup(r.text, "html.parser")
        word_el = soup.find("h2")
        if not word_el:
            return None
        word = word_el.get_text(strip=True)
        slug = r.url.rstrip("/").split("/")[-1]
        url = f"https://www.bgjargon.com/word/meaning/{unquote(slug)}"
        data = {"word": word, "url": url}
        _save_cache("word", data)
        return data
    except Exception:
        return None


def get_quote():
    cached = _load_cache("quote")
    if cached:
        return cached

    try:
        r = requests.get("https://type.fit/api/quotes", timeout=5)
        quotes = r.json()
        # Deterministic pick by date so it's stable all day
        idx = int(hashlib.md5(TODAY.encode()).hexdigest(), 16) % len(quotes)
        data = quotes[idx]
        _save_cache("quote", data)
        return data
    except Exception:
        return None


word_data = get_word()
quote_data = get_quote()

if word_data or quote_data:
    animals = cowsay.list_cows()
    random.seed(TODAY)
    cow_art = cowsay.get_cow(random.choice(animals))
    # Replace $thoughts/$eyes/$tongue placeholders with defaults
    cow_art = cow_art.replace('$thoughts', '\\').replace('$eyes', 'oo').replace('$tongue', '  ')

    lines = []
    if word_data:
        lines.append(f"Дума: {word_data['word']}")
        lines.append(f"  {word_data['url']}")
    if word_data and quote_data:
        lines.append("")
        lines.append("")
    if quote_data:
        author = quote_data.get("author") or "Unknown"
        lines.append(f'"{quote_data["text"]}"')
        lines.append(f"  — {author}")

    for line in lines:
        print(rainbow_text(line))
    print(rainbow_text(cow_art))
