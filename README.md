# Domestique

A fast, privacy-first [Hugo](https://gohugo.io) theme for cyclists. Show your riding as a calendar,
a season, a set of goals and a garage of bikes, and write up the rides worth remembering.

> *Domestique*: the rider who works for the team. This theme stays out of the way and carries the numbers.

**[Live demo](https://ayushverma8.github.io/hugo-theme-domestique/)** (a fictional rider, generated data)

![Domestique home page in dark mode](https://raw.githubusercontent.com/Ayushverma8/hugo-theme-domestique/main/images/screenshot.png)

## Features

- **Ride stats dashboard:** total distance, rides, time in the saddle, climbing and your longest ride.
- **Riding calendar:** a heatmap with every ride on every day of the year.
- **Season chart:** distance by month, with off-season months shown in grey.
- **Goals:** progress bars against any distance or climbing target you set (Paris to Istanbul, ten Everests…).
- **Ride reports:** blog posts with distance, climbing, moving time, average speed and bike, from front matter.
- **Garage:** your bikes, their components and the kit that comes along, from a data file.
- **Metric or imperial:** one setting switches every number to miles, feet and mph.
- **Light and dark mode:** follows the system setting, with a toggle.
- **Private and fast:** no trackers, no cookies, no web fonts, no external requests. One 1 KB script for the dark-mode toggle.
- **Strava import:** a small script turns a Strava bulk export into the stats file, keeping only dates and distances. No routes, maps or locations are published.

![Stats page in light mode](https://raw.githubusercontent.com/Ayushverma8/hugo-theme-domestique/main/images/stats-light.png)

## Quick start

Requires Hugo **0.158.0** or newer (the standard edition is enough).

```bash
hugo new site my-rides && cd my-rides
git init
git submodule add https://github.com/Ayushverma8/hugo-theme-domestique.git themes/hugo-theme-domestique
echo 'theme = "hugo-theme-domestique"' >> hugo.toml
hugo server
```

The fastest way to start is to copy the example site:

```bash
cp -r themes/hugo-theme-domestique/exampleSite/* .
```

## Your ride data

The stats page, home dashboard, calendar and goals read `data/rides.json`. Build it from a Strava export:

1. In Strava, go to **Settings → My Account → Download or Delete Your Account → Request your archive**.
2. Unzip the archive you receive by email.
3. Run:

```bash
python3 themes/hugo-theme-domestique/tools/strava_to_rides.py path/to/activities.csv data/rides.json
```

The script uses only the Python standard library and reads only the date, distance, climbing and
moving time of each ride. Re-run it whenever you want to refresh your numbers.

Not on Strava? Write `data/rides.json` yourself or from any tool. The format is in
[`exampleSite/data/rides.json`](https://github.com/Ayushverma8/hugo-theme-domestique/blob/main/exampleSite/data/rides.json).

## Pages

| Page | How to create it |
|---|---|
| Home | `content/_index.md`. Optional `tagline` and `buttons` in front matter. |
| Stats | Any page with `layout: "stats"`, e.g. `content/stats.md`. |
| Ride reports | Pages in `content/rides/`. Use `hugo new rides/my-ride.md`. |
| Garage | Any page with `layout: "gear"`, plus `data/gear.yaml`. |
| Anything else | Normal Markdown pages, e.g. `content/about.md`. |

### Ride report front matter

```yaml
---
title: "The first century"
date: 2026-06-20
description: "A hundred kilometres and one very long last hour."
distance: 104.2        # kilometres
elevation: 980         # metres
moving_time: "4h21m"   # average speed is calculated for you
bike: "Gravel bike"
route: "https://…"     # optional link to the route
tags: ["century"]
---
```

Distances and climbing are always written in kilometres and metres. Set `units = "imperial"` to
*display* them in miles and feet.

### Garage data

```yaml
# data/gear.yaml
bikes:
  - name: "Gravel bike"
    type: "gravel"
    year: 2024
    km: 3120
    weight: "9.4 kg"
    description: "Does everything."
    parts:
      - { part: "groupset", model: "1×12 mechanical" }
kit:
  - "Mini pump"
  - "Rear light, always on"
```

## Configuration

```toml
title = "Your Name"
theme = "hugo-theme-domestique"

[params]
  description = "Rides, routes and numbers."
  tagline = "Weekend miles, early starts, long climbs."
  author = "Your Name"          # shown in the footer
  units = "metric"              # or "imperial"
  accent = "#e8590c"            # any CSS colour
  offSeason = [1, 2, 11, 12]    # months drawn in grey
  ridesSection = "rides"        # where ride reports live
  statsURL = "/stats/"
  gearURL = "/gear/"
  goalsTitle = "How far, really?"
  footerNote = "No cookies, no tracking."
  image = "/og.png"             # optional default social image
  hideCredit = false            # hide "Built with Domestique"

  [[params.goals]]
    label = "Paris to Istanbul"
    target = 2900               # km for distance goals, m for climbing goals
    kind = "distance"           # or "climb"
    note = "the old Orient Express route"

[[menus.main]]
  name = "Rides"
  url = "/rides/"
  weight = 10
```

See [`exampleSite/hugo.toml`](https://github.com/Ayushverma8/hugo-theme-domestique/blob/main/exampleSite/hugo.toml) for a complete example.

![A ride report in light mode](https://raw.githubusercontent.com/Ayushverma8/hugo-theme-domestique/main/images/ride-light.png)

## Running the example site

```bash
git clone https://github.com/Ayushverma8/hugo-theme-domestique.git
cd hugo-theme-domestique/exampleSite
hugo server
```

The rider, rides and bikes in the example site are fictional.

## Contributing

Issues and pull requests are welcome. Please keep the theme dependency-free: no JavaScript frameworks,
no web fonts and no external requests.

## License

[MIT](https://github.com/Ayushverma8/hugo-theme-domestique/blob/main/LICENSE)
