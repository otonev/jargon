# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A single-file Python terminal greeter (`jargon.py`) that displays a random Bulgarian slang word from [bgjargon.com](https://www.bgjargon.com) and a daily quote, rendered via a colourful ASCII cow. Intended to be sourced from `~/.zshrc` / `~/.bashrc`.

## Commands

```bash
make install   # create .venv and install dependencies (uses /opt/homebrew/bin/python3.13)
make run       # run jargon.py with the venv Python
make           # install + run
```

Direct run (after install): `.venv/bin/python jargon.py`

## Architecture

Everything lives in `jargon.py` — no packages, no modules. Key design points:

- **Cache** (`~/.cache/jargon/`): both the word and the quote are fetched once per day and stored as `word-YYYY-MM-DD.json` / `quote-YYYY-MM-DD.json`. Cache helpers: `_cache_path`, `_load_cache`, `_save_cache`.
- **Word fetch** (`get_word`): hits `bgjargon.com/word/random`, scrapes the `<h2>` for the word, extracts the slug from the redirect URL for the definition link.
- **Quote fetch** (`get_quote`): pulls all quotes from `stoic-quotes.com/api/quotes` (Stoic philosophers), then picks one deterministically via `md5(today)` so it's stable across the whole day.
- **Rendering**: `rainbow_text` cycles through six terminal colours character-by-character using `colored`. The ASCII animal is chosen randomly but seeded with today's date so the same animal appears all day.

## Dependencies

`requests`, `beautifulsoup4` (`bs4`), `python-cowsay`, `colored`. (`termcolor` is listed in requirements.txt but unused.)
