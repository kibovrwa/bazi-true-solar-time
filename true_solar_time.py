#!/usr/bin/env python3
"""True solar time for a birth record (stdlib only, Python 3.9+).

true solar time = clock time converted to UTC
                  + longitude * 4 minutes
                  + equation of time

The equation of time uses the standard Fourier approximation (accurate to
roughly half a minute). Four-pillar BaZi charts read the month and day
boundaries against this corrected instant rather than against wall-clock time.
"""
import math
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo


def equation_of_time_minutes(utc: datetime) -> float:
    """Approximate equation of time in minutes (Fourier series, NOAA form)."""
    doy = utc.timetuple().tm_yday
    g = 2 * math.pi / 365 * (doy - 1 + (utc.hour - 12) / 24)
    return 229.18 * (
        0.000075
        + 0.001868 * math.cos(g)
        - 0.032077 * math.sin(g)
        - 0.014615 * math.cos(2 * g)
        - 0.040849 * math.sin(2 * g)
    )


def true_solar_time(local_dt: datetime, tz_name: str, longitude_deg: float):
    """Return (true_solar_datetime, receipt) for a naive local clock time."""
    zone = ZoneInfo(tz_name)  # historic DST rules come from the IANA database
    aware = local_dt.replace(tzinfo=zone)
    utc = aware.astimezone(timezone.utc)
    offset_min = aware.utcoffset().total_seconds() / 60
    # Converting to UTC first means the longitude term is simply longitude * 4 min
    # (east positive) measured from Greenwich.
    lon_corr = longitude_deg * 4.0
    eot = equation_of_time_minutes(utc)
    tst = utc.replace(tzinfo=None) + timedelta(minutes=lon_corr + eot)
    receipt = {
        "utc_offset_min": offset_min,
        "longitude_correction_min": round(lon_corr, 1),
        "equation_of_time_min": round(eot, 1),
        "total_correction_min": round((tst - local_dt).total_seconds() / 60, 1),
    }
    return tst, receipt


if __name__ == "__main__":
    # usage: true_solar_time.py 2000-01-07T12:00 Europe/London -0.1278
    when = datetime.fromisoformat(sys.argv[1])
    tst, r = true_solar_time(when, sys.argv[2], float(sys.argv[3]))
    print("true solar time:", tst.strftime("%Y-%m-%d %H:%M"))
    for k, v in r.items():
        print(f"{k}: {v}")
