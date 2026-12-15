# Data

The three CSV files are not committed to this repository. Place them in
this folder with exactly these filenames before running the notebook:

| File | Rows | Columns | SHA-256 of the audited copy |
|---|---:|---:|---|
| `NY-House-Dataset.csv` | 4,383 | 17 | `9aed27dd1b09e09297544b7aceeec8ef50a3dbba8964c415186f460e8bceb2ca` |
| `MTA_Subway_Stations.csv` | 496 | 19 | `723cd5f9248d1d3f2c7ac9ad2fb08cc191ef0d0403529dfaa6af5a27045e40a8` |
| `NYPD_Crime_2025.csv` | 433,275 | 8 | `de7ce12ae331084a0fd05c5ddc304ba1d81f1f7a51fe507fb1498cf0c84ff407` |

## Sources

**Housing listings (`NY-House-Dataset.csv`).** Scraped listing records
with broker title, type, price, beds, baths, square footage, address
fields, locality/sublocality, and coordinates. The exact source dataset
and its redistribution rights are unconfirmed (the schema matches the
Kaggle "NY House Dataset" family), and the file carries exact property
addresses, so it is not redistributed here. Obtain a copy with the same
schema and verify it against the checksum above; the results in the README
were produced from a copy matching this checksum.
**Subway stations (`MTA_Subway_Stations.csv`).** MTA Subway Stations,
New York State Open Data, dataset `39hk-dx4f`
(https://data.ny.gov/d/39hk-dx4f). Government open data, redistributable
with attribution. `scripts/download_open_data.py` fetches it and renames
API fields to the display headers the notebook expects.

**Crime complaints (`NYPD_Crime_2025.csv`).** NYPD Complaint Data via
NYC Open Data: Historic (`qgea-i56i`) plus Current Year To Date
(`5uac-w243`), filtered to complaint dates 2024-10-01 to 2025-09-30
despite the filename. Columns kept: `CMPLNT_NUM`, `ADDR_PCT_CD`,
`BORO_NM`, `CMPLNT_FR_DT`, `CMPLNT_FR_TM`, `LAW_CAT_CD`, `Latitude`,
`Longitude`. Government open data, redistributable with attribution;
incident-level complaint numbers and coordinates are why the file is
still not committed here. The download script reproduces the filter.
Portals revise records over time, so a fresh download may not match the
audited row count or checksum exactly.
