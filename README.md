# Same Air, Different Rulers

**Re-grading India's own official air-quality readings on the Indian, US and UK scales.**

*Abhirami Ramadas · working paper, December 2026*

### → [Read the paper (interactive)](https://abhiramiramadas.github.io/same-air/)

![The same 127 cities, graded on India's scale (top) and the UK's scale (bottom)](assets/fig2-india.png)
![](assets/fig2-uk.png)

*The same 127 Indian cities, placed by PM2.5 concentration recovered from India's official bulletin. Top: India's scale. Bottom: the UK's. The dots don't move; only the scale changes.*

---

## Abstract

Each winter, Indian residents see the same city's air rated very differently by official and private sources [8, 9, 10]. In December 2026, a widely reported comparison suggested that Google Maps' air-quality layer looks cleaner when viewed from an Indian IP address [11]. Press coverage attributes these differences to national air-quality scales, but does not quantify them.

This paper does so, using only the Indian government's own figures. From the Central Pollution Control Board's national bulletin for 18 November 2025 [2], we recover the PM2.5 concentration behind each city's published index and grade it on India's National AQI [1], the US EPA AQI [3] and the UK Daily Air Quality Index [4].

| Of 127 cities where PM2.5 is the dominant pollutant | |
|---|---|
| At the UK's worst level (10, "Very High") | **59%** |
| "Very Poor" or "Severe" on India's own scale | **12%** |
| Rated Good / Satisfactory / Moderate in India, but UK level 10 | **37 cities** |
| Above the WHO 24-hour guideline, 15 µg/m³ [6] | **100%** |

**Example: Mumbai** (26 reporting stations) was officially **AQI 158, "Moderate"**. That is about **77.7 µg/m³** of PM2.5: US AQI 167 ("Unhealthy"), **UK level 10** ("Very High"), and 5.2× the WHO guideline.

**Conclusion.** The same official concentrations produce very different maps depending on which scale is applied. That alone is enough to explain colour differences between services, with no difference in the underlying data. Whether any service *also* serves different data by location is not tested here; §6 gives a protocol for doing so.

---

## 1. Background

- **Conflicting numbers.** In Delhi's November 2025 pollution episode, private monitors showed readings near 800 while official readings stayed around 300, prompting claims of manipulation. Experts quoted by Scroll.in pointed instead to different formulas, pollutants, monitor networks, and India's 500 cap on its index [8].
- **Looser standards.** The Associated Press reported that environmentalists and data experts consider India's standards looser than those of the US, so "moderate" readings can hide dangerous pollution [9].
- **The map claim.** On 5 Dec 2026, geographer Simon Kuestenmacher said Google Maps shows better air quality for India from an Indian IP address, attributing it to India's more lenient index. The online comparison he cited had not compared PM2.5 values point by point, and Business Today noted the colour change was not independently verified [11]. Google documents a universal index and dozens of local ones, and says its India model follows the National AQI [5].
- **The research.** A review of the major indices worldwide finds the least demanding breakpoints are those of the US, China and India [12]. A global survey of PM2.5 standards places India's among the least stringent [13]. The WHO has called for indices that better reflect health risk [14], and evaluations of the US AQI show index-based warnings can understate risk in some conditions [15].

**The gap:** no direct measurement of how India's own published city readings would be labelled under other countries' scales.

## 2. Three scales

![Figure 1: one concentration, three scales](assets/fig1-rulers.png)

| | India NAQI [1] | US EPA AQI, 2024 [3] | UK DAQI [4] |
|---|---|---|---|
| Range | 0–500, 6 categories | 0–500+, 6 categories | 1–10, 4 bands |
| Worst level begins at (PM2.5, 24 h) | Severe, > 250 µg/m³ | Hazardous, ≥ 225.5 | **Level 10, ≥ 71** |
| 71–90 µg/m³ is called | Moderate | Unhealthy | Very High (10) |

## 3. Method

1. **Data.** CPCB bulletin, 18 Nov 2025, 4 PM (24-hour averages), 240 cities, exactly as published: [`data/`](data/cpcb_aqi_bulletin_2025-11-18.csv).
2. **Keep PM2.5-led cities (127).** India's AQI is the highest pollutant sub-index, so when PM2.5 is the prominent pollutant, the published AQI *is* the PM2.5 sub-index.
3. **Invert it.** Within each band, the sub-index is linear: `C = C_lo + (AQI − I_lo)(C_hi − C_lo)/(I_hi − I_lo)`. Check: re-grading every recovered value on India's scale reproduces the published category for all 127 cities (enforced by a test).
4. **Re-grade** on the US EPA AQI (May 2024 breakpoints) and UK DAQI, and compare with the WHO guideline.

Nothing else is modelled: no new measurements, no adjustments.

## 4. Results

![Figure 3: share of cities per category, by scale](assets/fig3-shares.png)

The gap is largest in the middle of the distribution. At 71–90 µg/m³, a city is "Moderate" in India, "Unhealthy" in the US, and at the UK's top level.

## 5. What this does and doesn't show

- **It shows** that India's unchanged official numbers produce a mostly "Moderate" map on India's scale and a mostly purple one on the UK's. Colour differences between services are not, by themselves, evidence that the data differ.
- **It doesn't show** that any service presents identical data everywhere; that needs the test in §6.
- **It doesn't assess** CPCB monitoring accuracy or station placement.
- **Neither scale is "the truth."** India's categories are anchored to its 60 µg/m³ 24-hour standard [13]. The UK's are set for a country where urban background PM2.5 averaged 8.0 µg/m³ in 2025 [16]. Each is a choice about when to warn people, but "Moderate" and "Very High" tell people different things about the same air.

**Limitations:** one day of data; PM2.5-led cities only; India's "Severe" band is published as "250+", and we take its top as 380 µg/m³, the commonly used ceiling [8], which affects one city; only PM2.5 is compared.

## 6. Testing the map claim: a protocol

1. At the same minute, look up the same coordinates (e.g. Mumbai, Delhi, Chennai) from an Indian and a non-Indian network.
2. Record the **pollutant concentrations** (µg/m³) shown, not the colour, and which index is named.
3. Repeat over several hours and days.
4. Same concentrations with different labels means a presentation difference. Different concentrations would be evidence that data differ by location.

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

**Official data and standards**
1. Central Pollution Control Board (2014). *National Air Quality Index*. Government of India.
2. Central Pollution Control Board (2025). [*AQI Bulletin, 18 November 2025, 4 PM*](https://cpcb.nic.in/upload/Downloads/AQI_Bulletin_20251118.pdf).
3. US EPA (2024). [*Final Updates to the AQI for Particulate Matter — Fact Sheet*](https://www.epa.gov/system/files/documents/2024-02/pm-naaqs-air-quality-index-fact-sheet.pdf).
4. UK Government (2025). [*Pollutant concentrations for the Daily Air Quality Index (DAQI)*](https://www.gov.uk/government/publications/health-effects-of-air-pollution/pollutant-concentrations-for-the-daily-air-quality-index-daqi).
5. Google. [*Air quality on Google*](https://support.google.com/maps/answer/11270845) (Maps Help); [*Air View+*](https://blog.google/intl/en-in/company-news/using-googles-ai-and-local-ecosystem-to-generate-actionable-air-quality-insights-in-india-with-air-view/) (20 Nov 2024).
6. World Health Organization (2021). *WHO Global Air Quality Guidelines*. Geneva: WHO.
7. COMEAP (2022). [*Response to publication of the WHO Air Quality Guidelines 2021*](https://www.gov.uk/government/publications/comeap-statement-response-to-who-air-quality-guidelines-2021).
16. UK Government (2026). [*Air pollution in the UK 2025: PM2.5 compliance assessment*](https://www.gov.uk/government/publications/air-pollution-in-the-uk-2025/particulate-matter-as-pm25-compliance-assessment-2025).

**News**
8. Rathore, V. (17 Nov 2025). [Why air quality numbers in Delhi vary widely](https://scroll.in/article/1088591/why-air-quality-numbers-in-delhi-vary-widely). *Scroll.in*.
9. Associated Press (18 Dec 2025). [Unreliable data mask just how bad the air quality crisis is in India](https://mb.com.ph/2025/12/18/unreliable-data-mask-just-how-bad-the-air-quality-crisis-is-in-india).
10. Srivastava, S. (9 Nov 2026). [Why Delhi's pollution gets three different AQI scores](https://www.outlookindia.com/national/why-delhis-pollution-gets-three-different-aqi-scores). *Outlook India*.
11. Sharma, S. (6 Dec 2026). [Red in Europe, green in India: German geographer questions India's "forgiving" AQI standards](https://www.businesstoday.in/india/story/a-problem-look-smaller-german-geographer-questions-indias-aqi-standards-571491-2026-12-06). *Business Today*.

**Peer-reviewed research**
12. Monteiro, A., Vieira, M., Gama, C., & Miranda, A. I. (2017). Towards an improved air quality index. *Air Quality, Atmosphere & Health*, 10, 447–455. [doi:10.1007/s11869-016-0435-y](https://doi.org/10.1007/s11869-016-0435-y)
13. Nazarenko, Y., Pal, D., & Ariya, P. A. (2021). Air quality standards for the concentration of particulate matter 2.5, global descriptive analysis. *Bulletin of the World Health Organization*, 99(2), 125–137. [doi:10.2471/BLT.19.245704](https://doi.org/10.2471/BLT.19.245704)
14. WHO Regional Office for Europe (2026). [*Air quality indexes: key considerations and roadmaps for best practices*](https://www.who.int/publications/i/item/9789289062701).
15. Cromar, K. R., Ghazipura, M., Gladson, L. A., & Perlmutt, L. (2020). Evaluating the U.S. Air Quality Index as a risk communication tool. *PLOS ONE*. [doi:10.1371/journal.pone.0242031](https://doi.org/10.1371/journal.pone.0242031)
17. Fino, A., Vichi, F., Leonardi, C., & Mukhopadhyay, K. (2021). An overview of experiences made and tools used to inform the public on ambient air quality. *Atmosphere*, 12(11), 1524. [doi:10.3390/atmos12111524](https://doi.org/10.3390/atmos12111524)

Text CC BY 4.0 · code MIT · Abhirami Ramadas
