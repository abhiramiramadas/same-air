from analysis.scales import india_aqi_to_pm25, india_category, uk_daqi, us_aqi


def test_india_inversion_hits_band_edges():
    assert india_aqi_to_pm25(50) == 30
    assert india_aqi_to_pm25(100) == 60
    assert india_aqi_to_pm25(200) == 90
    assert india_aqi_to_pm25(400) == 250


def test_mumbai_example():
    c = india_aqi_to_pm25(158)
    assert abs(c - 77.7) < 0.1
    assert india_category(c) == "Moderate"
    assert uk_daqi(c) == (10, "Very High")
    assert us_aqi(c)[1] == "Unhealthy"


def test_uk_daqi_boundaries():
    assert uk_daqi(11)[0] == 1 and uk_daqi(12)[0] == 2
    assert uk_daqi(70)[0] == 9 and uk_daqi(71)[0] == 10


def test_us_2024_breakpoints():
    assert us_aqi(9.0) == (50, "Good")
    assert us_aqi(35.4)[1] == "Moderate"
    assert us_aqi(55.5)[1] == "Unhealthy"
    assert us_aqi(125.5)[1] == "Very Unhealthy"


def test_inversion_reproduces_published_categories():
    import csv
    from pathlib import Path
    rows = csv.DictReader((Path(__file__).parent.parent / "data" / "cpcb_aqi_bulletin_2025-11-18.csv").open())
    for r in rows:
        if "PM2.5" in r["prominent_pollutant"].split(";"):
            assert india_category(india_aqi_to_pm25(int(r["aqi"]))) == r["category"], r["city"]
