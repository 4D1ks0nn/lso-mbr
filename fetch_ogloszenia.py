#!/usr/bin/env python3
"""Pobiera ogłoszenia parafialne z kanału RSS strony parafii i zapisuje je do data/ogloszenia.json."""
import json, os, re, sys, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser

FEED = "https://mbrozancowa.pl/category/ogloszenia-parafialne/feed/"
OUT = "data/ogloszenia.json"
LIMIT = 12
# Pomijamy wzmianki o zmarłych parafianach (imię, wiek, ulica). Usuń tę linię, jeśli parafia woli je pokazywać.
SKIP = re.compile(r"^(?:w tym tygodniu\s+)?zmar[łl]", re.I)
NS = "{http://purl.org/rss/1.0/modules/content/}encoded"

class Blocks(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.cur = None
    def handle_starttag(self, tag, attrs):
        if tag in ("p", "li"): self.cur = []
        elif tag == "br" and self.cur is not None: self.cur.append(" ")
    def handle_endtag(self, tag):
        if tag in ("p", "li") and self.cur is not None:
            t = re.sub(r"\s+", " ", "".join(self.cur).replace("\xa0", " ")).strip()
            t = re.sub(r"^\d+\s*[.)]\s*", "", t)
            if t and not SKIP.match(t): self.out.append(t)
            self.cur = None
    def handle_data(self, d):
        if self.cur is not None: self.cur.append(d)

def main():
    if os.environ.get("FEED_FILE"):
        raw = open(os.environ["FEED_FILE"], "rb").read()
    else:
        req = urllib.request.Request(FEED, headers={"User-Agent": "lso-mbr-gdynia/1.0"})
        raw = urllib.request.urlopen(req, timeout=30).read()
    posts = []
    for it in ET.fromstring(raw).iter("item"):
        p = Blocks(); p.feed(it.findtext(NS) or "")
        posts.append({"title": re.sub(r"\s+", " ", (it.findtext("title") or "").replace("\xa0", " ")).strip(),
                      "date": parsedate_to_datetime(it.findtext("pubDate")).isoformat(),
                      "url": it.findtext("link") or "", "items": p.out})
    posts = [p for p in posts if p["items"]][:LIMIT]
    if not posts: sys.exit("Brak ogłoszeń w kanale. Nic nie zapisuję.")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(json.dumps(posts, ensure_ascii=False, indent=1) + "\n")
    print("Zapisano", len(posts), "wpisów")

if __name__ == "__main__": main()
