# Dataset Card — Lichess Chess Games Sample

## Overview
- **Source:** Lichess tournament games extract (`lichess_sample.csv` / `lichess_month.parquet`).
- **Licence:** Lichess open tournament data / Open Database License (ODbL) terms.
- **Format:** CSV (`lichess_sample.csv`) and Parquet (`lichess_month.parquet`).
- **Size:** 6,314 rows (records) × 13 columns (`Event`, `Site`, `White`, `Black`, `Result`, `WhiteElo`, `BlackElo`, `WhiteRatingDiff`, `BlackRatingDiff`, `UTCDate`, `UTCTime`, `TimeControl`, `Termination`).
- **Date Range / Collection:** Games played from `2015-05-09` to `2015-05-16` (analyzed in 2026).
- **What One Record Represents:** One chess game played between `White` and `Black` within a specific tournament (`Event`), uniquely identified by its game link (`Site`).
- **Anonymisation:** Uses Lichess account usernames rather than real personal names, phone numbers, or national IDs.

## Data Quality Report (Unmodified Raw Data)
No data cleaning or edits were applied to `data/raw/lichess_sample.csv` in Phase II.

- **Total Rows:** 6,314
- **Total Columns:** 13
- **Missing Values:**
  - `WhiteRatingDiff`: 532 missing
  - `BlackRatingDiff`: 532 missing
  - All other columns (`Event`, `Site`, `White`, `Black`, `Result`, `WhiteElo`, `BlackElo`, `UTCDate`, `UTCTime`, `TimeControl`, `Termination`): 0 missing
- **Duplicate Rows:** 0
- **Duplicate Game Links (`Site`):** 0
- **Self-Play Games (`White == Black`):** 0
- **Unique Players (`White` + `Black`):** 880
- **Distinct Tournaments (`Event`):** 12
- **Value Counts:**
  - `Result`: `1-0` (3,135), `0-1` (3,003), `1/2-1/2` (176)
  - `Termination`: `Normal` (3,401), `Time forfeit` (2,602), `Abandoned` (311)
  - `TimeControl`: `60+0` (4,756), `300+0` (1,558)
- **Numeric Ranges (stored as text in raw CSV):**
  - `WhiteElo`: 864 to 2,691 (0 non-numeric/missing)
  - `BlackElo`: 884 to 2,700 (0 non-numeric/missing)
  - `WhiteRatingDiff`: -315.0 to 332.0 (532 missing/non-numeric)
  - `BlackRatingDiff`: -555.0 to 568.0 (532 missing/non-numeric)
- **Date & Time:** `UTCDate` from `2015-05-09` to `2015-05-16` (0 unparseable), `UTCTime` (0 missing).