# Data Sources and Ingestion

## 1. Priority Sources
- Bureau of Labor Statistics (BLS)
- Indeed Hiring Lab
- FRED (strongly recommended)

## 2. Source-Specific Notes
- BLS: official labor indicators; reliable monthly cadence.
- Indeed Hiring Lab: near-real-time labor demand insights.
- FRED: broad macro time series; easy benchmark comparisons.

Environment config:
- Keep source credentials and connector runtime parameters in `.env`.
- Example: `BLS_API_KEY`, `BLS_SERIES_IDS`, `BLS_START_YEAR`, `BLS_END_YEAR`.
- Example: `INDEED_API_KEY`, `INDEED_BASE_URL`, `INDEED_SERIES_ENDPOINT`, `INDEED_SERIES_IDS`, `INDEED_START_DATE`, `INDEED_END_DATE`.
- Example: `FRED_API_KEY`, `FRED_BASE_URL`, `FRED_SERIES_IDS`, `FRED_START_DATE`, `FRED_END_DATE`.

## 3. Ingestion Contract
For each source connector:
- `fetch()` returns raw records + source metadata
- `normalize()` maps to canonical indicator schema
- `validate()` enforces type/unit/date constraints
- `upsert()` writes idempotently

## 4. Freshness Policy
- Daily poll for high-frequency series
- Weekly poll for low-frequency series
- Freshness SLO encoded per indicator

## 5. Data Quality Checks
- null and type checks
- monotonic date checks
- outlier range checks
- revision detection

## 6. Fallback Behavior
If source unavailable:
- keep last good snapshot
- mark stale indicators
- include stale notice in chat/report output
