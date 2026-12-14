# BaZi four pillars and true solar time: a practical guide

BaZi (八字, "eight characters") is a traditional Chinese birth-chart framework. A chart is built from the year, month, day, and hour of birth. Each of the four pairs ("pillars") is one Heavenly Stem and one Earthly Branch, which gives eight characters in total. It is a framework for structured self-reflection, not a forecasting tool.

This repo explains how a chart is put together, why clock time has to be corrected to *true solar time* first, and includes a small, dependency-free Python script that shows the correction.

If you just want the chart, the free calculator at [bazibrief.com](https://bazibrief.com/) computes the four pillars from birth date, time, and city, with no account. Its [methodology page](https://bazibrief.com/methodology) documents every correction it applies, and the [sample brief](https://bazibrief.com/sample-brief) shows a complete worked chart.

## The four pillars

| Pillar | Built from | Notes |
|---|---|---|
| Year | Solar year, starting at Li Chun (Sun at 315° ecliptic longitude) | A January birth usually falls in the *previous* BaZi year |
| Month | Solar term, not calendar month | Twelve months, each opening at a 30° step of solar longitude |
| Day | Day count in the 60-day cycle | Tradition differs on when the day turns; one common rule changes it at 23:00 |
| Hour | Two-hour branch (子 covers 23:00–00:59) | Read against corrected solar time |

The **day master** is the Heavenly Stem of the day pillar. It is the reference point; the other seven characters are described relative to it (the "ten gods"), and the Earthly Branches carry hidden stems.

## Why true solar time

Clock time is political: a time zone is a wide band that shares one offset. Solar time is local. Two things separate them:

1. **Longitude correction.** The Earth turns one degree of longitude in four minutes, so the correction is `longitude × 4` minutes (east of Greenwich adds, west subtracts).
2. **Equation of time.** The Sun runs fast and slow through the year, about a quarter of an hour either way, because Earth's orbit is elliptical and its axis is tilted. A standard Fourier approximation is accurate to about half a minute.

Daylight saving matters as well. A 1978 Berlin birth uses the offset Berlin actually used that winter, so historic rules come from the IANA time zone database rather than from today's rules.

A birth a few minutes either side of a solar term or the 23:00 boundary can land in a different month, day, or hour pillar, which is why the correction is worth printing as a receipt that a reader can check by hand.

## Try it

```bash
python3 true_solar_time.py 2000-01-07T12:00 Europe/London -0.1278
# true solar time: 2000-01-07 11:53
# utc_offset_min: 0.0
# longitude_correction_min: -0.5
# equation_of_time_min: -5.5
# total_correction_min: -6.0

python3 true_solar_time.py 1978-01-15T08:30 Europe/Berlin 13.405
# true solar time: 1978-01-15 08:15   (about 15 minutes earlier than the wall clock)
```

The script is about 60 lines, uses only the standard library (Python 3.9+), and takes a local clock time, an IANA zone name, and a longitude in degrees (east positive).

The London example is the same record used in the [sample brief](https://bazibrief.com/sample-brief): 7 January 2000, 12:00, London. There the site reports a total correction of -6.2 minutes and a true solar time of 11:54; this script gives -6.0 and 11:53 because it uses a slightly different Fourier form of the equation of time. Both agree to within the stated half-minute accuracy.

## Limits worth knowing

- The equation of time here is an approximation, not a full ephemeris.
- City-level coordinates are not a birth address.
- Solar terms in a full chart should be computed from apparent solar longitude (the site uses [astronomy-engine](https://github.com/cosinekitty/astronomy)), which this script does not do.
- BaZi is a traditional system of correspondence. Nothing here forecasts events or advises on money, health, or law.

## Further reading

- [Free BaZi calculator](https://bazibrief.com/)
- [True solar time methodology](https://bazibrief.com/methodology)
- [Sample BaZi brief](https://bazibrief.com/sample-brief)
- [2027 Fire Goat (Ding Wei) yearly map](https://bazibrief.com/2027-fire-goat)

City data used by the calculator: © GeoNames, CC BY 4.0.

License: MIT
