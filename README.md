# jargon

A terminal greeter that shows a random Bulgarian slang word of the day and a quote of the day, delivered by a colourful ASCII cow.

```
Дума: арпалия
  https://www.bgjargon.com/word/meaning/арпалия


"You can observe a lot just by watching."
  — Yogi Berra
    \
     \
                               .::!!!!!!!:.
  .!!!!!:.                        .:!!!!!!!!!!!!
  ~~~~!!!!!!.                 .:!!!!!!!!!UWWW$$$
```

## Features

- **Word of the day** — random Bulgarian slang from [bgjargon.com](https://www.bgjargon.com), with a link to its definition
- **Quote of the day** — a daily quote from a pool of ~1600 classics, stable across the whole day
- **Daily cache** — both entries are fetched once and cached in `~/.cache/jargon/`, so subsequent terminal opens are instant (~0.15s)
- **Rainbow cow** — a randomly chosen ASCII animal renders the content in rotating terminal colours

## Setup

```bash
make install
```

This creates a `.venv` virtualenv and installs all dependencies.

## Usage

Run once manually:

```bash
make run
```

### Auto-run on terminal start

Add to your `~/.zshrc` or `~/.bashrc`:

```bash
/path/to/jargon/.venv/bin/python /path/to/jargon/jargon.py
```

## Dependencies

| Package | Purpose |
|---|---|
| `requests` | HTTP fetching |
| `beautifulsoup4` | Scraping the word from bgjargon.com |
| `python-cowsay` | ASCII animal art |
| `colored` | Terminal colour codes |
