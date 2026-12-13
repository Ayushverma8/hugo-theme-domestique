#!/usr/bin/env python3
"""Build data/rides.json for the Domestique theme from a Strava bulk export.

Get your export from Strava: Settings > My Account > Download or Delete Your Account
> Request your archive. Unzip it and point this script at activities.csv.

Privacy: only the date, distance, climbing and moving time of each ride are read.
No GPS tracks, activity names, locations, heart rate or photos ever leave your machine.

Usage:
    python3 strava_to_rides.py path/to/activities.csv [path/to/site/data/rides.json]

Only the Python standard library is used.
"""
import collections
import csv
import datetime as dt
import json
import sys
from pathlib import Path

RIDE_TYPES = {"Ride", "Virtual Ride", "VirtualRide", "E-Bike Ride", "EBikeRide",
              "Gravel Ride", "GravelRide", "Mountain Bike Ride", "MountainBikeRide"}


def number(value):
    try:
        return float(str(value).replace(",", ""))
    except ValueError:
        return 0.0


def parse_date(value):
    for fmt in ("%b %d, %Y, %I:%M:%S %p", "%Y-%m-%d %H:%M:%S", "%d %b %Y, %H:%M:%S"):
        try:
            return dt.datetime.strptime(value.strip(), fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unrecognised date: {value!r}")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("data/rides.json")

    rides = []
    with src.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        # Strava repeats some headers ("Distance" is first km, later metres),
        # so always use the first column with a given name.
        col = {}
        for i, name in enumerate(header):
            col.setdefault(name.strip(), i)

        def get(row, name, default=""):
            i = col.get(name)
            return row[i] if i is not None and i < len(row) else default

        for row in reader:
            if get(row, "Activity Type").strip() not in RIDE_TYPES:
                continue
            km = number(get(row, "Distance", 0))
            if km <= 0:
                continue
            rides.append({
                "date": parse_date(get(row, "Activity Date")).isoformat(),
                "km": km,
                "climb": number(get(row, "Elevation Gain", 0)),
                "secs": number(get(row, "Moving Time", 0)),
            })

    if not rides:
        sys.exit("No rides found in that file.")
    rides.sort(key=lambda r: r["date"])

    days = collections.defaultdict(float)
    months = [0.0] * 12
    years = collections.defaultdict(list)
    for r in rides:
        days[r["date"]] += r["km"]
        months[int(r["date"][5:7]) - 1] += r["km"]
        years[r["date"][:4]].append(r)

    out = {
        "first": rides[0]["date"],
        "last": rides[-1]["date"],
        "rides": len(rides),
        "km": round(sum(r["km"] for r in rides)),
        "climb": round(sum(r["climb"] for r in rides)),
        "hours": round(sum(r["secs"] for r in rides) / 3600),
        "longest_km": round(max(r["km"] for r in rides), 1),
        "centuries": sum(1 for r in rides if r["km"] >= 100),
        "by_year": [
            {
                "year": y,
                "km": round(sum(r["km"] for r in rs)),
                "rides": len(rs),
                "climb": round(sum(r["climb"] for r in rs)),
                "longest_km": round(max(r["km"] for r in rs), 1),
                "longest_date": max(rs, key=lambda r: r["km"])["date"],
            }
            for y, rs in sorted(years.items())
        ],
        "by_month": [round(k) for k in months],
        "days": {d: round(k, 1) for d, k in sorted(days.items())},
    }
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"{out['rides']} rides, {out['km']} km -> {dst}")


if __name__ == "__main__":
    main()
