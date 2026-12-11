#!/usr/bin/env python3

import re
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

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CUSTOM_COW_DIR = os.path.join(SCRIPT_DIR, "cows")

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
        r = requests.get("https://stoic-quotes.com/api/quotes", timeout=5)
        quotes = r.json()
        idx = int(hashlib.md5(TODAY.encode()).hexdigest(), 16) % len(quotes)
        data = quotes[idx]
        _save_cache("quote", data)
        return data
    except Exception:
        return None


def get_joke():
    cached = _load_cache("joke")
    if cached:
        return cached

    try:
        r = requests.get(
            "https://icanhazdadjoke.com/",
            headers={"Accept": "application/json"},
            timeout=5,
        )
        data = {"text": r.json()["joke"], "author": "icanhazdadjoke.com"}
        _save_cache("joke", data)
        return data
    except Exception:
        return None


word_data = get_word()

# Alternate between stoic quote and dad joke based on day parity
day_num = int(hashlib.md5(TODAY.encode()).hexdigest(), 16)
if day_num % 2 == 0:
    quote_data = get_quote()
else:
    quote_data = get_joke()

_COLOR_BLOCK = re.compile(r'\[48;5;')


def _is_ascii_cow(name, path):
    try:
        with open(os.path.join(path, f"{name}.cow")) as f:
            return not _COLOR_BLOCK.search(f.read())
    except OSError:
        return False


if word_data or quote_data:
    builtin_animals = [(name, None) for name in cowsay.list_cows()]
    custom_animals = []
    if os.path.isdir(CUSTOM_COW_DIR):
        custom_animals = [
            (name, CUSTOM_COW_DIR)
            for name in cowsay.list_cows(CUSTOM_COW_DIR)
            if _is_ascii_cow(name, CUSTOM_COW_DIR)
        ]
    all_animals = builtin_animals + custom_animals

    random.seed(TODAY)
    cow_name, cow_path = random.choice(all_animals)
    if cow_path:
        cow_art = cowsay.get_cow(cow_name, cow_path)
    else:
        cow_art = cowsay.get_cow(cow_name)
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
