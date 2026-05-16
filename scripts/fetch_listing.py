#!/usr/bin/env python3
"""
Apple App Store Public Listing Fetcher

Reads what's publicly visible on the App Store for one or more apps via the
free iTunes Search API. No API key, no account, no third-party service.

Three lookup modes:
  --id        Numeric App Store ID(s), comma-separated. Multiple in one call.
  --bundle-id Bundle identifier (e.g., com.example.app).
  --url       Full App Store URL — extracts the trailing /idDIGITS.
  --search    Free-text search; returns up to --limit matches (default 20, max 200).

Options:
  --country   Two-letter App Store country code (default: us).
  --field     Print only this top-level field per result (e.g., trackName).
  --raw       Dump every field returned by Apple, not the ASO-relevant subset.
  --pretty    Pretty-print JSON (default). Use --no-pretty for compact output.

What this WILL return:
  app name, developer, category/genres, rating + count, description,
  release notes, version, release dates, supported locales, price,
  screenshot URLs, bundle ID, App Store URL.

What this WILL NOT return (Apple does not expose them in the public API):
  Subtitle. Keywords field. Promotional Text.
  These are visible only inside App Store Connect.
"""

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

ITUNES_LOOKUP = "https://itunes.apple.com/lookup"
ITUNES_SEARCH = "https://itunes.apple.com/search"

# Fields kept in the default (non-raw) output. Ordered for readability.
ASO_FIELDS = [
    "trackId",
    "bundleId",
    "trackName",
    "sellerName",
    "artistName",
    "primaryGenreName",
    "genres",
    "averageUserRating",
    "userRatingCount",
    "averageUserRatingForCurrentVersion",
    "userRatingCountForCurrentVersion",
    "contentAdvisoryRating",
    "price",
    "formattedPrice",
    "currency",
    "version",
    "releaseDate",
    "currentVersionReleaseDate",
    "languageCodesISO2A",
    "minimumOsVersion",
    "description",
    "releaseNotes",
    "screenshotUrls",
    "ipadScreenshotUrls",
    "artworkUrl512",
    "trackViewUrl",
]


def extract_id_from_url(url: str) -> Optional[str]:
    m = re.search(r"/id(\d+)", url)
    return m.group(1) if m else None


def http_get_json(url: str) -> Dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": "apple-app-store-aso/0.2"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def lookup(params: Dict[str, str]) -> List[Dict[str, Any]]:
    url = ITUNES_LOOKUP + "?" + urllib.parse.urlencode(params)
    data = http_get_json(url)
    return data.get("results", [])


def search(params: Dict[str, str]) -> List[Dict[str, Any]]:
    url = ITUNES_SEARCH + "?" + urllib.parse.urlencode(params)
    data = http_get_json(url)
    return data.get("results", [])


def filter_aso_fields(result: Dict[str, Any]) -> Dict[str, Any]:
    return {k: result.get(k) for k in ASO_FIELDS if k in result}


def main() -> int:
    p = argparse.ArgumentParser(
        description="Fetch public Apple App Store listing data via the free iTunes Search API.",
        epilog="Note: subtitle, keywords field, and promotional text are NOT returned. "
        "Apple does not expose them in the public API.",
    )
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--id", dest="ids", help="App Store numeric ID(s), comma-separated.")
    mode.add_argument("--bundle-id", dest="bundle_id", help="App bundle identifier.")
    mode.add_argument("--url", dest="url", help="App Store URL (any locale).")
    mode.add_argument("--search", dest="search_term", help="Free-text search.")
    p.add_argument("--country", default="us", help="Two-letter App Store country code (default: us).")
    p.add_argument("--limit", type=int, default=20, help="Max search results (default: 20, max: 200).")
    p.add_argument("--field", help="Print only this top-level field per result.")
    p.add_argument("--raw", action="store_true", help="Dump all fields, not just the ASO subset.")
    p.add_argument("--pretty", action="store_true", default=True)
    p.add_argument("--no-pretty", dest="pretty", action="store_false")
    args = p.parse_args()

    if args.search_term:
        results = search({
            "term": args.search_term,
            "country": args.country,
            "entity": "software",
            "limit": max(1, min(args.limit, 200)),
        })
    elif args.bundle_id:
        results = lookup({"bundleId": args.bundle_id, "country": args.country})
    elif args.url:
        track_id = extract_id_from_url(args.url)
        if not track_id:
            print(f"Could not extract numeric ID from URL: {args.url}", file=sys.stderr)
            return 2
        results = lookup({"id": track_id, "country": args.country, "entity": "software"})
    else:  # args.ids
        results = lookup({"id": args.ids, "country": args.country, "entity": "software"})

    if not results:
        print("No results.", file=sys.stderr)
        return 1

    if not args.raw:
        results = [filter_aso_fields(r) for r in results]

    if args.field:
        for r in results:
            v = r.get(args.field)
            print(v if not isinstance(v, (list, dict)) else json.dumps(v, ensure_ascii=False))
    else:
        indent = 2 if args.pretty else None
        print(json.dumps(results, ensure_ascii=False, indent=indent))

    return 0


if __name__ == "__main__":
    sys.exit(main())
