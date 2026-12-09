"""
Three national air-quality scales for 24-hour PM2.5, from their official breakpoint tables.

  India  National Air Quality Index (CPCB, 2014)          0-500, six categories
  US     EPA AQI, PM2.5 breakpoints revised May 2024      0-500, six categories
  UK     Daily Air Quality Index (DAQI, Defra/COMEAP)     1-10, four bands

Plus the WHO 2021 air quality guideline for 24-hour PM2.5 (15 ug/m3), as a reference line.
"""

from __future__ import annotations

# (AQI low, AQI high, conc low, conc high, category)
INDIA = [
    (0, 50, 0, 30, "Good"),
    (51, 100, 31, 60, "Satisfactory"),
    (101, 200, 61, 90, "Moderate"),
    (201, 300, 91, 120, "Poor"),
    (301, 400, 121, 250, "Very Poor"),
    # CPCB lists Severe as "250+". The sub-index needs a top; 380 is an assumption that only
    # affects cities above AQI 400 (one in this dataset, Ghaziabad).
    (401, 500, 251, 380, "Severe"),
]

US_EPA_2024 = [
    (0, 50, 0.0, 9.0, "Good"),
    (51, 100, 9.1, 35.4, "Moderate"),
    (101, 150, 35.5, 55.4, "Unhealthy for Sensitive Groups"),
    (151, 200, 55.5, 125.4, "Unhealthy"),
    (201, 300, 125.5, 225.4, "Very Unhealthy"),
    (301, 500, 225.5, 325.4, "Hazardous"),
]

# DAQI level: (conc low, conc high, band)
UK_DAQI = [
    (1, 0, 11, "Low"), (2, 12, 23, "Low"), (3, 24, 35, "Low"),
    (4, 36, 41, "Moderate"), (5, 42, 47, "Moderate"), (6, 48, 53, "Moderate"),
    (7, 54, 58, "High"), (8, 59, 64, "High"), (9, 65, 70, "High"),
    (10, 71, float("inf"), "Very High"),
]

WHO_24H_GUIDELINE = 15.0

COLOURS = {
    "india": {"Good": "#00b050", "Satisfactory": "#92d050", "Moderate": "#ffff00",
              "Poor": "#ff9900", "Very Poor": "#ff0000", "Severe": "#c00000"},
    "us": {"Good": "#00e400", "Moderate": "#ffff00", "Unhealthy for Sensitive Groups": "#ff7e00",
           "Unhealthy": "#ff0000", "Very Unhealthy": "#8f3f97", "Hazardous": "#7e0023"},
    "uk": {"Low": "#31ff00", "Moderate": "#ffcf00", "High": "#ff0000", "Very High": "#ce30ff"},
}


def india_aqi_to_pm25(aqi: float) -> float:
    """Invert India's PM2.5 sub-index: an AQI value back to a 24-hour concentration (ug/m3)."""
    for ilo, ihi, clo, chi, _ in INDIA:
        if aqi <= ihi:
            return clo + (aqi - ilo) * (chi - clo) / (ihi - ilo)
    return INDIA[-1][3]


def india_category(pm25: float) -> str:
    for _, _, clo, chi, cat in INDIA:
        if pm25 < chi + 1:          # CPCB bands are written as integer ranges (0-30, 31-60, ...)
            return cat
    return "Severe"


def us_aqi(pm25: float) -> tuple[int, str]:
    c = round(pm25, 1)              # EPA truncates/rounds PM2.5 to one decimal
    for ilo, ihi, clo, chi, cat in US_EPA_2024:
        if c <= chi:
            return round(ilo + (c - clo) * (ihi - ilo) / (chi - clo)), cat
    return 500, "Hazardous"


def uk_daqi(pm25: float) -> tuple[int, str]:
    c = round(pm25)                 # DAQI bands are whole numbers of ug/m3
    for level, lo, hi, band in UK_DAQI:
        if c <= hi:
            return level, band
    return 10, "Very High"
