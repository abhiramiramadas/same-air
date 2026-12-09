"""
Re-grade India's own official air-quality readings on the US and UK scales.

    python -m analysis.run

Input:  data/cpcb_aqi_bulletin_2025-11-18.csv  (CPCB national bulletin, 18 Nov 2025, 4 PM,
        24-hour averages, as published)
Output: docs/data/results.json and assets/*.png
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from .scales import (COLOURS, INDIA, UK_DAQI, US_EPA_2024, WHO_24H_GUIDELINE, india_aqi_to_pm25,
                     india_category, uk_daqi, us_aqi)

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "cpcb_aqi_bulletin_2025-11-18.csv"


def load():
    rows = list(csv.DictReader(DATA.open()))
    for r in rows:
        r["aqi"] = int(r["aqi"])
    return rows


def main():
    rows = load()
    # Only cities where PM2.5 is a prominent pollutant: there, the published AQI IS the PM2.5 sub-index,
    # so the concentration can be recovered exactly from the official number.
    pm = [r for r in rows if "PM2.5" in r["prominent_pollutant"].split(";")]
    cities = []
    for r in pm:
        c = india_aqi_to_pm25(r["aqi"])
        ua, uc = us_aqi(c)
        dl, db = uk_daqi(c)
        cities.append({
            "city": r["city"], "india_aqi": r["aqi"], "india_category": r["category"],
            "india_category_check": india_category(c), "pm25": round(c, 1),
            "us_aqi": ua, "us_category": uc, "uk_daqi": dl, "uk_band": db,
            "x_who": round(c / WHO_24H_GUIDELINE, 1), "stations": r["stations"],
        })
    cities.sort(key=lambda d: d["pm25"])

    n = len(cities)
    ind, us, uk = Counter(c["india_category"] for c in cities), Counter(c["us_category"] for c in cities), Counter(c["uk_band"] for c in cities)
    ok_in_india = [c for c in cities if c["india_category"] in ("Good", "Satisfactory", "Moderate")]
    ok_but_uk10 = [c for c in ok_in_india if c["uk_daqi"] == 10]
    summary = {
        "bulletin": "CPCB National AQI Bulletin, 18 Nov 2025, 4 PM (24-hour average)",
        "cities_total": len(rows), "cities_pm25": n,
        "india_categories": ind, "us_categories": us, "uk_bands": uk,
        "share_uk_level10": round(sum(c["uk_daqi"] == 10 for c in cities) / n, 3),
        "share_india_very_poor_or_severe": round(sum(c["india_category"] in ("Very Poor", "Severe") for c in cities) / n, 3),
        "share_above_who": round(sum(c["pm25"] > WHO_24H_GUIDELINE for c in cities) / n, 3),
        "ok_in_india_but_uk_level10": len(ok_but_uk10), "ok_in_india": len(ok_in_india),
        "median_pm25": cities[n // 2]["pm25"],
        "category_mismatches_after_inversion": sum(c["india_category"] != c["india_category_check"] for c in cities),
    }
    mumbai = next(c for c in cities if c["city"] == "Mumbai")
    out = {"summary": summary, "mumbai": mumbai, "cities": cities, "who_24h": WHO_24H_GUIDELINE,
           "scales": {"india": INDIA, "us": US_EPA_2024, "uk": [list(x) for x in UK_DAQI[:-1]] + [[10, 71, 400, "Very High"]]},
           "colours": COLOURS}
    (ROOT / "docs" / "data").mkdir(parents=True, exist_ok=True)
    (ROOT / "docs" / "data" / "results.json").write_text(json.dumps(out, indent=1))

    print(f"{n} of {len(rows)} cities have PM2.5 as a prominent pollutant")
    print("India:", dict(ind)); print("US:   ", dict(us)); print("UK:   ", dict(uk))
    print(f"UK level 10 (purple): {summary['share_uk_level10']:.0%}  |  India Very Poor/Severe: {summary['share_india_very_poor_or_severe']:.0%}")
    print(f"'Good/Satisfactory/Moderate' in India but UK level 10: {len(ok_but_uk10)} of {len(ok_in_india)}")
    print(f"above WHO 24h guideline: {summary['share_above_who']:.0%}   median PM2.5: {summary['median_pm25']}")
    print("Mumbai:", mumbai)
    print("inversion check mismatches:", summary["category_mismatches_after_inversion"])


if __name__ == "__main__":
    main()
