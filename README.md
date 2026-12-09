# Same Air, Different Rulers

**Why India's air looks purple "from the UK": re-grading India's own official readings on three national scales.**

*Abhirami Ramadas · working paper, December 2026*

### → [Read the paper (interactive)](https://abhiramiramadas.github.io/same-air/)

![The same 127 cities, graded on India's scale (top) and the UK's scale (bottom)](assets/fig2-india.png)
![](assets/fig2-uk.png)

*The same 127 Indian cities, placed by PM2.5 concentration from India's own official bulletin. Top: India's scale. Bottom: the UK's. The dots don't move; only the ruler changes.*

---

## Abstract

A widely shared Instagram reel shows India almost entirely purple on an air-quality map labelled "from the UK", and suggests that Google Maps shows Indian users a softer picture. This paper tests a simpler explanation: the same pollution graded on a different scale.

Using only the Indian government's own figures (the CPCB national AQI bulletin for 18 November 2025), we recover the PM2.5 concentration behind each city's published index and grade it on India's National AQI, the US EPA AQI and the UK Daily Air Quality Index.

| Of 127 cities where PM2.5 is the dominant pollutant | |
|---|---|
| At the UK's worst level (10, purple) | **59%** |
| Very Poor or Severe on India's own scale | **12%** |
| Rated Good / Satisfactory / Moderate in India, but UK level 10 | **37 cities** |
| Above the WHO 24-hour guideline (15 µg/m³) | **100%** |

**Mumbai** is the reel's example: officially **AQI 158, "Moderate"** on that day, which is about **77.7 µg/m³** of PM2.5. That is US AQI 167 ("Unhealthy"), **UK level 10**, and 5.2× the WHO guideline. The reel labels Mumbai "9–10", which is a UK-scale number (India's index runs 0–500).

**Conclusion.** A purple map of India does not require different data: India's own numbers, measured with a UK ruler, are purple. The air is poor on every scale; the scales disagree on what to call it. We do **not** test whether Google serves different data by country, and give a protocol for doing so.

---

## 1. Three rulers

![Figure 1: one concentration, three scales](assets/fig1-rulers.png)

| | India NAQI | US EPA AQI (2024) | UK DAQI |
|---|---|---|---|
| Range | 0–500, 6 categories | 0–500, 6 categories | 1–10, 4 bands |
| Worst-level threshold (PM2.5, 24 h) | Severe > 250 µg/m³ | Hazardous ≥ 225.5 | **Level 10 ≥ 71** |
| 71–90 µg/m³ is called | Moderate | Unhealthy | Very High (10) |

## 2. Method

1. **Data.** The CPCB bulletin for 18 Nov 2025, 4 PM (24-hour averages), 240 cities, as published by the Government of India: [`data/`](data/cpcb_aqi_bulletin_2025-11-18.csv).
2. **Keep only PM2.5-led cities (127).** India's AQI is the highest pollutant sub-index, so when PM2.5 is the prominent pollutant, the published AQI *is* the PM2.5 sub-index.
3. **Invert it.** Within each band, the sub-index is linear: `C = C_lo + (AQI − I_lo)(C_hi − C_lo)/(I_hi − I_lo)`. Check: re-grading each recovered value on India's scale reproduces the published category for all 127 cities (a test enforces this).
4. **Re-grade** each concentration on the US EPA AQI (May 2024 breakpoints) and the UK DAQI, and compare with the WHO 2021 guideline.

Nothing else is modelled: no new measurements, no adjustments.

## 3. Results

![Figure 3: share of cities per category, by scale](assets/fig3-shares.png)

The gap is largest in the middle of the distribution. Between 71 and 90 µg/m³, a city is "Moderate" in India, "Unhealthy" in the US, and at the UK's top level.

## 4. What this does and doesn't show

- **It shows** that the reel's image can be produced from India's published numbers with no difference in the underlying data, just by applying UK thresholds, and that the reel's "9–10" labels point to that scale.
- **It doesn't show** that Google serves identical data everywhere. Google's air-quality product supports a universal index and dozens of local ones, and says its India model follows the National AQI. Whether concentrations (not just labels) ever differ by viewer location is a separate question we haven't tested.
- **It doesn't assess** CPCB's monitoring accuracy.
- **Neither ruler is "the truth."** India's categories are anchored to its 60 µg/m³ 24-hour standard; the UK's to health advice in a country where urban PM2.5 averages about 8 µg/m³. Each is a choice about when to warn people, but "Moderate" and "Very High — reduce exertion" tell people different things about the same air.

## 5. Limitations

One day of data (not the reel's date). PM2.5-led cities only. India's "Severe" band has no published upper limit, so we assume 380 µg/m³ (affects one city). Each index combines several pollutants; only PM2.5 is compared.

## 6. Replicating the original claim

To test whether Google shows different **data** by country, not just a different scale:

1. At the same minute, look up the same coordinates (e.g. Mumbai, Delhi, Chennai) from an Indian and a UK network.
2. Record the **pollutant concentrations** (µg/m³) shown, not the colour, and which index is named.
3. Repeat over several hours and days.
4. Same concentrations with different labels means a presentation difference. Different concentrations would be real evidence for the reel's claim.

If you run this, please open an issue with your results.

---

## Reproduce

```bash
git clone https://github.com/abhiramiramadas/same-air
cd same-air
python -m analysis.run        # regenerates docs/data/results.json (standard library only)
pip install pytest && python -m pytest    # 5 tests
cd docs && python -m http.server 8000     # the interactive paper
```

## References

1. Central Pollution Control Board, *National Air Quality Index* (2014); *AQI Bulletin*, 18 Nov 2025.
2. US EPA, *Final Updates to the Air Quality Index for Particulate Matter* (Feb 2024; effective 6 May 2024).
3. UK Government / Defra, *Pollutant concentrations for the Daily Air Quality Index (DAQI)*; *Using the Daily Air Quality Index*.
4. World Health Organization, *WHO Global Air Quality Guidelines* (2021).
5. Google, *Air quality on Google* (Maps Help); *Air Quality API* documentation; *Air View+* announcement (Nov 2024).
6. mrearthguy, "Google Maps isn't giving you the whole picture", Instagram reel, Dec 2026.

Text CC BY 4.0 · code MIT · Abhirami Ramadas
