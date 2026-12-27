"""Job-listing aggregator logic for an n8n-style workflow demo.

Self-made learning project with synthetic listings only. It models the
steps an n8n workflow could call: normalise, check schema drift, and
deduplicate. No network calls, credentials, or API keys are used.
"""
import re

EXPECTED_FIELDS = {"title", "company", "location", "url"}


def normalise_text(value):
    return re.sub(r"\s+", " ", str(value).strip().lower())


def normalise_listing(listing):
    return {
        "title": normalise_text(listing.get("title", "")),
        "company": normalise_text(listing.get("company", "")),
        "location": normalise_text(listing.get("location", "")),
        "url": str(listing.get("url", "")).strip().lower().rstrip("/"),
        "source": listing.get("source", "synthetic"),
    }


def schema_drift(listings):
    """Report missing/extra fields per source, like a drift check node."""
    report = {}
    for listing in listings:
        source = listing.get("source", "synthetic")
        fields = set(listing) - {"source"}
        entry = report.setdefault(source, {"missing": set(), "extra": set()})
        entry["missing"] |= EXPECTED_FIELDS - fields
        entry["extra"] |= fields - EXPECTED_FIELDS
    return {
        source: {key: sorted(value) for key, value in entry.items()}
        for source, entry in report.items()
    }


def dedupe(listings):
    seen, unique = set(), []
    for raw in listings:
        listing = normalise_listing(raw)
        key = (listing["title"], listing["company"], listing["location"])
        if key not in seen and listing["title"]:
            seen.add(key)
            unique.append(listing)
    return unique


def aggregate(sources):
    """sources: dict of source name -> synthetic listing dicts."""
    all_listings = []
    for source, listings in sources.items():
        all_listings.extend({**item, "source": source} for item in listings)
    return {
        "listings": dedupe(all_listings),
        "drift": schema_drift(all_listings),
        "input_count": len(all_listings),
    }


SYNTHETIC_SOURCES = {
    "board_a": [
        {"title": "Junior Python Developer", "company": "Example Co", "location": "Amman", "url": "https://example.com/jobs/1"},
        {"title": "Data Entry Specialist", "company": "Sample Ltd", "location": "Remote", "url": "https://example.com/jobs/2"},
    ],
    "board_b": [
        {"title": " junior  python developer ", "company": "Example Co", "location": "Amman", "url": "https://example.com/jobs/1/"},
        {"title": "Support Agent", "company": "Demo LLC", "salary": "synthetic"},
    ],
}


if __name__ == "__main__":
    result = aggregate(SYNTHETIC_SOURCES)
    print(result["input_count"], "input ->", len(result["listings"]), "unique")
    for listing in result["listings"]:
        print(listing)
    print("drift:", result["drift"])
