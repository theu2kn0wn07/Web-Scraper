# 🕷️ Quote Scraper

My fourth Python project and my first time pulling real data from the internet.

---

## 💡 What It Does

Scrapes quotes and authors from [quotes.toscrape.com](https://quotes.toscrape.com/) and saves them to a `quotes.json` file.

---

## ▶️ How to Run

Python 3.6 or higher is required. Install dependencies first:

```
pip install requests beautifulsoup4
```

Then run:

```
python scraper.py
```

`quotes.json` will be created automatically — no setup needed.

---

## 🧠 What I Learned Building This

- **`requests`** — fetching a live webpage with Python *(new)*
- **`BeautifulSoup`** — parsing HTML and extracting specific elements *(new)*
- **Status code checking** — verifying the page loaded before scraping *(new)*
- **`find_all()` / `find()`** — navigating HTML tags and classes *(new)*
- **`json`** — saving scraped data to a file (used this in my quiz app too)
- **Functions** — keeping the scraper organised into clear steps

---

## 📁 Output

```json
[
    {
        "text": "The world as we have created it...",
        "author": "Albert Einstein"
    },
    ...
]
```

---

*Made with Python and lots of practice.*
