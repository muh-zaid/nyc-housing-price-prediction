"""Download the two government open-data files used by the notebook.

Housing listings are NOT downloaded by this script: the original file
(NY-House-Dataset.csv) came from a scraped-listings dataset whose source
and redistribution rights are unconfirmed, so it must be obtained
separately and placed in data/ manually. See data/README.md.

Subway stations: MTA Subway Stations, New York State Open Data
(dataset 39hk-dx4f). Crime: NYPD Complaint Data Historic (qgea-i56i)
plus NYPD Complaint Data Current Year To Date (5uac-w243), NYC Open
Data, filtered to the original window 2024-10-01 to 2025-09-30.
Note that the portals revise records over time, so a fresh download
may not reproduce the original row counts or checksums exactly.
"""
import csv
import io
import pathlib
import urllib.parse
import urllib.request

DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"


def fetch_csv(url, params):
    query = urllib.parse.urlencode(params)
    with urllib.request.urlopen(f"{url}?{query}", timeout=300) as resp:
        return resp.read().decode("utf-8")


def download_subway():
    # Socrata CSV export uses API field names; rename to the display
    # headers the notebook expects.
    text = fetch_csv(
        "https://data.ny.gov/resource/39hk-dx4f.csv", {"$limit": 5000}
    )
    rows = list(csv.DictReader(io.StringIO(text)))
    rename = {
        "gtfs_stop_id": "GTFS Stop ID", "station_id": "Station ID",
        "complex_id": "Complex ID", "division": "Division",
        "line": "Line", "stop_name": "Stop Name", "borough": "Borough",
        "cbd": "CBD", "daytime_routes": "Daytime Routes",
        "structure": "Structure", "gtfs_latitude": "GTFS Latitude",
        "gtfs_longitude": "GTFS Longitude",
        "north_direction_label": "North Direction Label",
        "south_direction_label": "South Direction Label", "ada": "ADA",
        "ada_northbound": "ADA Northbound",
        "ada_southbound": "ADA Southbound", "ada_notes": "ADA Notes",
        "georeference": "Georeference",
    }
    out = DATA_DIR / "MTA_Subway_Stations.csv"
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rename.values()))
        writer.writeheader()
        for row in rows:
            writer.writerow({v: row.get(k, "") for k, v in rename.items()})
    print(f"Wrote {out} ({len(rows)} rows)")


def download_crime():
    # Original file columns: CMPLNT_NUM, ADDR_PCT_CD, BORO_NM,
    # CMPLNT_FR_DT, CMPLNT_FR_TM, LAW_CAT_CD, Latitude, Longitude.
    select = ("cmplnt_num,addr_pct_cd,boro_nm,cmplnt_fr_dt,"
              "cmplnt_fr_tm,law_cat_cd,latitude,longitude")
    header = ["CMPLNT_NUM", "ADDR_PCT_CD", "BORO_NM", "CMPLNT_FR_DT",
              "CMPLNT_FR_TM", "LAW_CAT_CD", "Latitude", "Longitude"]
    api_cols = select.split(",")
    all_rows = []
    for dataset in ("qgea-i56i", "5uac-w243"):
        offset = 0
        while True:
            text = fetch_csv(
                f"https://data.cityofnewyork.us/resource/{dataset}.csv",
                {
                    "$select": select,
                    "$where": ("cmplnt_fr_dt between "
                               "'2024-10-01T00:00:00' and "
                               "'2025-09-30T23:59:59'"),
                    "$limit": 50000,
                    "$offset": offset,
                    "$order": "cmplnt_num",
                },
            )
            rows = list(csv.DictReader(io.StringIO(text)))
            if not rows:
                break
            all_rows.extend(rows)
            offset += len(rows)
            if len(rows) < 50000:
                break
    # Deduplicate by complaint number across the two datasets.
    seen, unique = set(), []
    for row in all_rows:
        if row["cmplnt_num"] not in seen:
            seen.add(row["cmplnt_num"])
            unique.append(row)
    out = DATA_DIR / "NYPD_Crime_2025.csv"
    with out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for row in unique:
            writer.writerow([row.get(c, "") for c in api_cols])
    print(f"Wrote {out} ({len(unique)} rows)")


if __name__ == "__main__":
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    download_subway()
    download_crime()
    print("Place NY-House-Dataset.csv in data/ manually; see data/README.md")
