# HillScout

🇬🇧 English · [🇮🇹 Italiano](README.it.md)

An Android app that finds climbs, hill repeats and routes on roads and trails around a point, for running, hiking and cycling. It is free, without advertising and without an account. The calculations are done on the phone.

**For now the app is by invitation only**, under the name "HillScout Atlas". This repository holds its [privacy policy](PRIVACY.md) and the reports of problems. There is no APK to download and the source code of the app is not here yet: a public edition, with open code, is planned but not certain, and has no date.

## Why by invitation

The app takes the roads from [OpenStreetMap](https://www.openstreetmap.org/) through servers that other people offer for free, and that hold only for a small circle. A public edition will come out only if it can work without loading them.

If you have a copy, please do not pass it on. If you know someone who is interested, tell the person who invited you.

## Reporting a problem

[Open an issue](https://github.com/luigip7/hillscout-app/issues/new/choose), in English or Italian. **Everything written there is public**, and so is your GitHub account. If you prefer, write to the person who invited you.

- Say the version of the app (*Settings › About*), the phone and the version of Android, what you did and what happened.
- **Leave out your starting point.** Diagnoses, crash reports, GPX files and screenshots can show it: repeat the search from another place, or remove the coordinates.
- A trail that is missing or has the wrong difficulty is almost always a matter of the map data: it can be corrected on [OpenStreetMap](https://www.openstreetmap.org/).
- Security flaws are not reported in a public issue: see [Security](SECURITY.md).

## Road files

[`roads/`](roads/README.md) holds a program that prepares the roads of a whole area in advance, so that the app can do without those servers where the files are available. The app reads them from version 1.44.0.

## Before going out

Routes are computed from open data, and nobody has checked them. They may contain mistakes, and difficult, closed or barely visible trails. If a piece of information is missing, it does not mean that the stretch is easy. Times are estimates. Always check, and decide for yourself.

## How it is made

The code is written almost entirely with an AI assistant (Claude), under the direction of the author, who chooses what to do and tries it on the phone.

Data: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL). Map: [OpenFreeMap](https://openfreemap.org/), © [OpenMapTiles](https://openmaptiles.org/). Elevations: © [Mapterhorn](https://mapterhorn.com/attribution). The full list is in the app, in *Settings › About*.

© 2026 luigip7
