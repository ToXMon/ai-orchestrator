#!/usr/bin/env python3
"""App Store REA (Reverse Engineer Anything) probe: pull an app's store metadata
and mine recent reviews for complaint and praise themes. No API key needed.

Usage:
  python3 appstore_rea.py 6464476667 6502747597          # one or more app ids
  python3 appstore_rea.py --search "room visualizer AI"  # search, then probe top hits
"""
import json, sys, urllib.request, urllib.parse

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=20))

def lookup(aid):
    r = get(f"https://itunes.apple.com/lookup?id={aid}&entity=software&country=us")["results"]
    return r[0] if r else None

def reviews(aid):
    r = get(f"https://itunes.apple.com/us/rss/customerreviews/id={aid}/sortBy=mostRecent/json")
    rows = r.get("feed", {}).get("entry", [])
    return rows if isinstance(rows, list) else [rows]

def probe(aid):
    meta = lookup(aid)
    print("=" * 72)
    print(aid, "|", meta["trackName"] if meta else "NOT FOUND", "|",
          meta.get("userRatingCount"), "ratings @", meta.get("averageUserRating") if meta else "")
    if meta:
        print("PRICE:", meta.get("formattedPrice"))
        print("DESC head:", meta.get("description", "")[:400].replace("\n", " | "))
    rows = reviews(aid)
    lows = [r for r in rows if int(r.get("im:rating", {}).get("label", "5")) <= 3]
    print(f"--- complaints ({len(lows)}/{len(rows)}) ---")
    for r in lows[:12]:
        print(f"[{r.get('im:rating',{}).get('label')}] {r.get('title',{}).get('label','')} :: "
              f"{r.get('content',{}).get('label','')[:200]}")
    print("--- praise ---")
    for r in [r for r in rows if int(r.get("im:rating", {}).get("label", "1")) == 5][:5]:
        print(f"[5] {r.get('title',{}).get('label','')} :: {r.get('content',{}).get('label','')[:140]}")

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--search":
        term = urllib.parse.quote(" ".join(args[1:]))
        for r in get(f"https://itunes.apple.com/search?term={term}&entity=software&limit=6&country=us")["results"]:
            print(r["trackName"], "|", r["trackId"], "|", r.get("userRatingCount"), "ratings")
        sys.exit(0)
    if not args:
        print(__doc__); sys.exit(1)
    for aid in args:
        try:
            probe(aid)
        except Exception as e:
            print(aid, "FAIL:", e)
