#!/usr/bin/env python3
"""
B2B Trend Scout - Google Trends RSS Fetcher
Fetches daily trending search topics from Google Trends RSS feeds.
"""

import sys
import json
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime

# Market geo codes mapping
MARKETS = {
    "US": "United States",
    "GB": "United Kingdom",
    "DE": "Germany",
    "JP": "Japan",
    "CA": "Canada",
    "AU": "Australia",
    "AE": "United Arab Emirates",
    "IN": "India",
    "BR": "Brazil",
    "FR": "France",
    "IT": "Italy",
    "ES": "Spain",
    "KR": "South Korea",
    "MX": "Mexico",
    "NL": "Netherlands",
    "SE": "Sweden",
    "SG": "Singapore",
    "TH": "Thailand",
    "VN": "Vietnam",
    "PH": "Philippines",
}

RSS_URL_TEMPLATE = "https://trends.google.com/trending/rss?geo={code}"

# Noise keywords to filter out
NOISE_KEYWORDS = [
    "election", "vote", "voting", "presidential", "congress", "senator",
    "gossip", "celebrity", "dating", "divorce", "affair",
    "vs", "vs.", "prediction", "picks", "odds", "nba", "wnba", "mlb", "nfl",
    "game", "match", "championship", "tournament", "score",
    "movie", "tv show", "streaming", "box office",
    "song", "album release", "music video",
    "fashion trend", "outfit", "makeup",
    "ticketmaster", "concert", "tour dates",
]


def fetch_rss(geo_code="US"):
    """Fetch and parse Google Trends RSS for a given market."""
    url = RSS_URL_TEMPLATE.format(code=geo_code)
    market_name = MARKETS.get(geo_code, geo_code)

    print(f"[INFO] Fetching Google Trends RSS for {market_name} ({geo_code})...")
    print(f"[INFO] URL: {url}")

    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "B2B-Trend-Scout/1.0",
            "Accept": "application/rss+xml, application/xml, text/xml"
        })
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        print(f"[ERROR] HTTP {e.code}: {e.reason}")
        return None
    except urllib.error.URLError as e:
        print(f"[ERROR] URL Error: {e.reason}")
        return None
    except Exception as e:
        print(f"[ERROR] {type(e).__name__}: {e}")
        return None

    return parse_rss(data, geo_code, market_name)


def parse_rss(xml_text, geo_code, market_name):
    """Parse RSS XML and extract trend items."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as e:
        print(f"[ERROR] XML Parse Error: {e}")
        return None

    items = []
    # Handle namespace
    ns = {"ht": "https://trends.google.com/trending/rss"}

    for item_elem in root.iter("item"):
        title = item_elem.findtext("title", default="").strip()
        traffic = item_elem.findtext("ht:approx_traffic", default="", namespaces=ns).strip()
        pub_date = item_elem.findtext("pubDate", default="").strip()
        link = item_elem.findtext("link", default="").strip()

        # Extract news items
        news_items = []
        for news_elem in item_elem.findall("ht:news_item", namespaces=ns):
            news_title = news_elem.findtext("ht:news_item_title", default="", namespaces=ns).strip()
            news_url = news_elem.findtext("ht:news_item_url", default="", namespaces=ns).strip()
            news_source = news_elem.findtext("ht:news_item_source", default="", namespaces=ns).strip()
            news_snippet = news_elem.findtext("ht:news_item_snippet", default="", namespaces=ns).strip()
            if news_title:
                news_items.append({
                    "title": news_title,
                    "url": news_url,
                    "source": news_source,
                    "snippet": news_snippet,
                })

        if title:
            items.append({
                "trend_keyword": title,
                "approx_traffic": traffic,
                "pub_date": pub_date,
                "link": link,
                "news_items": news_items,
                "is_noise": is_noise(title),
                "b2b_relevance": assess_b2b_relevance(title, news_items),
            })

    result = {
        "fetch_time": datetime.now().isoformat(),
        "market": market_name,
        "geo_code": geo_code,
        "total_items": len(items),
        "noise_filtered": len([i for i in items if i["is_noise"]]),
        "b2b_relevant": len([i for i in items if i["b2b_relevance"] == "relevant"]),
        "b2b_possible": len([i for i in items if i["b2b_relevance"] == "possible"]),
        "items": items,
    }

    return result


def is_noise(title):
    """Check if a trend keyword is likely noise (non-B2B)."""
    title_lower = title.lower()
    for kw in NOISE_KEYWORDS:
        if kw in title_lower:
            return True
    return False


def assess_b2b_relevance(title, news_items):
    """Quick assessment of B2B relevance based on keyword and news context."""
    title_lower = title.lower()

    # High B2B relevance keywords
    b2b_strong = [
        "regulation", "regulatory", "compliance", "standard", "certification",
        "infrastructure", "power grid", "energy", "renewable", "solar", "wind",
        "electric vehicle", "ev charging", "battery", "storage",
        "construction", "building", "pipeline", "cable", "wire",
        "manufacturing", "factory", "automation", "robot", "sensor",
        "safety", "fire", "hazard", "industrial",
        "supply chain", "export", "import", "tariff",
        "climate", "heat wave", "flood", "storm damage", "drought",
        "agriculture", "irrigation", "farming",
        "mining", "oil", "gas", "refinery",
        "medical device", "healthcare", "pharmaceutical", "disease outbreak",
        "illness", "contamination", "food safety", "hygiene", "sanitation",
        "electricity", "voltage", "transformer", "distribution",
        "cooling", "heating", "ventilation", "air quality",
        "water treatment", "pump", "valve",
    ]

    for kw in b2b_strong:
        if kw in title_lower:
            return "relevant"

    # Check news items for B2B context
    if news_items:
        for ni in news_items:
            ni_text = (ni.get("title", "") + " " + ni.get("snippet", "")).lower()
            for kw in b2b_strong:
                if kw in ni_text:
                    return "possible"

    return "uncertain"


def print_summary(result):
    """Print a human-readable summary."""
    if not result:
        print("[ERROR] No data fetched.")
        return

    print(f"\n{'='*60}")
    print(f"  B2B Trend Scout — {result['market']} ({result['geo_code']})")
    print(f"  Fetch time: {result['fetch_time']}")
    print(f"{'='*60}")
    print(f"  Total trends: {result['total_items']}")
    print(f"  Noise (filtered): {result['noise_filtered']}")
    print(f"  B2B relevant: {result['b2b_relevant']}")
    print(f"  B2B possible: {result['b2b_possible']}")
    print(f"{'='*60}\n")

    # Print B2B relevant items first
    print("--- B2B RELEVANT ---")
    for item in result["items"]:
        if item["b2b_relevance"] == "relevant" and not item["is_noise"]:
            print(f"  [{item['approx_traffic']}] {item['trend_keyword']}")
            if item["news_items"]:
                for ni in item["news_items"][:2]:
                    print(f"    → {ni['title']} ({ni['source']})")
            print()

    # Print B2B possible items
    print("--- B2B POSSIBLE ---")
    for item in result["items"]:
        if item["b2b_relevance"] == "possible" and not item["is_noise"]:
            print(f"  [{item['approx_traffic']}] {item['trend_keyword']}")
            print()

    # Print noise items (for reference)
    print("--- NOISE (filtered) ---")
    for item in result["items"]:
        if item["is_noise"]:
            print(f"  {item['trend_keyword']}")
    print()


def main():
    """Main entry point."""
    geo = "US"
    verbose = False
    output_json = False

    for arg in sys.argv[1:]:
        if arg.startswith("--geo="):
            geo = arg.split("=")[1]
        elif arg == "--verbose" or arg == "-v":
            verbose = True
        elif arg == "--json":
            output_json = True
        elif arg == "--help":
            print("Usage: fetch-google-trends.py [--geo=US] [--verbose] [--json]")
            print("  --geo=XX   Market code (US, GB, DE, JP, etc.)")
            print("  --verbose  Show all items including noise")
            print("  --json     Output as JSON")
            print(f"\nAvailable markets: {', '.join(MARKETS.keys())}")
            return

    result = fetch_rss(geo)
    if not result:
        sys.exit(1)

    if output_json:
        # Filter out noise unless verbose
        if not verbose:
            result["items"] = [i for i in result["items"] if not i["is_noise"]]
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_summary(result)
        if verbose:
            # Show all items including uncertain
            print("--- ALL ITEMS (verbose) ---")
            for item in result["items"]:
                rel = item["b2b_relevance"]
                noise = "NOISE" if item["is_noise"] else ""
                print(f"  [{item['approx_traffic']}] {item['trend_keyword']}  ({rel}) {noise}")


if __name__ == "__main__":
    main()
