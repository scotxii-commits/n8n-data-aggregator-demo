# n8n Data Aggregator Demo

A small, self-made Python demo by Mohammed Abdelsalam modelling the data-cleaning logic behind an n8n-style job-listing aggregation workflow.

## What it does

- Normalises titles, companies, locations, and URLs.
- Deduplicates the same synthetic listing arriving from different sources.
- Reports schema drift: missing or extra fields per source.
- Returns input count, unique listings, and a drift report.

## Honest scope

- Learning/demo project, not a client or production workflow.
- All listings are synthetic. No scraping, network calls, credentials, or API keys.
- In n8n, this logic would sit in a Code node between source nodes and a storage/notification node; this repo demonstrates the logic itself in testable Python.

## Run

```bash
python aggregator.py
python -m unittest -v
```

## Files

- `aggregator.py` — normalisation, dedupe, drift check, synthetic sources.
- `test_aggregator.py` — unit tests for dedupe, drift, and aggregation.
