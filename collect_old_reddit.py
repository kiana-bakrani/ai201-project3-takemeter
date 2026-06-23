import csv
import html
import re
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE = "https://old.reddit.com"
SUBREDDIT = "csMajors"
OUTFILE = Path("raw_reddit_examples.csv")

HEADERS = {
    "User-Agent": "Mozilla/5.0 AI201 TakeMeter student project"
}

MAX_POST_PAGES = 15
MAX_THREADS_TO_VISIT = 160
MAX_EXAMPLES = 500

def clean_text(text):
    text = html.unescape(text or "")
    text = re.sub(r"\s+", " ", text)
    text = text.replace("\u200b", "")
    return text.strip()

def keep_text(text):
    if not text:
        return False

    lowered = text.lower().strip()

    if lowered in {"[removed]", "[deleted]", "removed", "deleted"}:
        return False

    words = text.split()

    if len(words) < 8:
        return False

    if len(words) > 220:
        return False

    return True

def fetch(url):
    print(f"Fetching: {url}")
    response = requests.get(url, headers=HEADERS, timeout=25)

    if response.status_code != 200:
        print(f"Skipped status code: {response.status_code}")
        return None

    time.sleep(1.5)
    return BeautifulSoup(response.text, "html.parser")

def add_row(rows, seen, text, source_type, source_url):
    text = clean_text(text)

    if not keep_text(text):
        return

    key = text.lower()

    if key in seen:
        return

    seen.add(key)
    rows.append({
        "text": text,
        "source_type": source_type,
        "source_url": source_url,
    })

rows = []
seen = set()
thread_urls = []
listing_url = f"{BASE}/r/{SUBREDDIT}/"

for page_num in range(MAX_POST_PAGES):
    soup = fetch(listing_url)

    if soup is None:
        break

    # Collect post titles and comment links from listing page.
    for thing in soup.select("div.thing.link"):
        title_el = thing.select_one("a.title")
        comments_el = thing.select_one("a.comments")

        if title_el:
            title = clean_text(title_el.get_text(" "))
            post_url = urljoin(BASE, title_el.get("href", ""))
            add_row(rows, seen, title, "post_title", post_url)

        if comments_el:
            thread_url = urljoin(BASE, comments_el.get("href", ""))
            if thread_url not in thread_urls:
                thread_urls.append(thread_url)

    next_el = soup.select_one("span.next-button a")

    if not next_el:
        break

    listing_url = urljoin(BASE, next_el.get("href", ""))

print(f"\nFound {len(thread_urls)} thread URLs from listing pages.")
print(f"Collected {len(rows)} title examples so far.")

# Visit threads and collect selftext + comments.
for thread_url in thread_urls[:MAX_THREADS_TO_VISIT]:
    if len(rows) >= MAX_EXAMPLES:
        break

    soup = fetch(thread_url)

    if soup is None:
        continue

    # First usertext blocks usually include post selftext and comments.
    for body in soup.select("div.usertext-body"):
        if len(rows) >= MAX_EXAMPLES:
            break

        text = clean_text(body.get_text(" "))
        add_row(rows, seen, text, "post_or_comment_body", thread_url)

print(f"\nCollected {len(rows)} unique examples.")

with OUTFILE.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "source_type", "source_url"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved to {OUTFILE}")
