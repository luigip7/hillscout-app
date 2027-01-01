# Privacy policy

🇬🇧 English · [🇮🇹 Italiano](PRIVACY.it.md)

HillScout, version 1.44.0. Last update: 01/01/2027.

**In short:** the app has no account, no advertising, no usage analytics and no server of its own. The author receives no data. To work, the app asks other people's public services for maps, roads and elevations, and those services see your IP address and the area you are looking at.

## What leaves the phone, and towards whom

| Service | When | What it receives |
|---|---|---|
| GitHub (`github.com` and its download addresses), where the ready-made roads are. **Only in the edition by invitation** | The list of the files at most once a day, when you prepare a search or show the layer "Ready-made roads"; the files during a search, for the areas not already in the cache | For the list, nothing about the area. During a search, which tiles of the file are read, that is the area. Not the exact start |
| Public Overpass servers (OpenStreetMap data): `overpass.private.coffee`, `ovp.dresel.systems` and, if they do not answer, `overpass-api.de`. **Only in the edition by invitation** ("HillScout Atlas") | During a search, for the areas neither in the cache nor in the ready-made files, and when you ask to update the roads | The box of coordinates of each area, and the kind of roads and places wanted. Not the exact start |
| An Overpass server of your choice, if you set one (*Settings › Road data server*) | In place of the public ones above, which are no longer asked | The same data |
| Mapterhorn (`tiles.mapterhorn.com`) or, as an alternative, Terrain Tiles on Amazon Web Services | During a search; Mapterhorn also when the relief is shown | The numbers of the elevation tiles, that is the area |
| OpenFreeMap (`tiles.openfreemap.org`) | When the map is on screen | The numbers of the map tiles, that is the area shown |
| The phone's geocoding service (on many phones, Google's) | When you look for a place by name, and to give the start an address | The text typed, or the **precise coordinates** of the start |
| Nominatim (`nominatim.openstreetmap.org`) | Only if the phone's service finds nothing for a name you typed; the answer is kept on the phone | The text typed |

As with any connection, each service also sees the phone's IP address, the time and the name of the app (to the services asked for roads, elevations and places it also gives the address of the project, the same for everyone). How long they keep them depends on their own policies. The app asks for these data only to show you maps and results.

## Your position

The location permission is optional: without it you choose the start on the map. The app reads the position only when you ask for it, not in the background. The point becomes the start of the search and is treated as in the table above.

## What stays on the phone

- Settings, saved climbs with labels, notes and dates, saved points and criteria, past searches and results.
- A cache of roads and elevations, which can be deleted in the settings.
- After a crash, a technical report. It is not sent to anyone: you can copy or share it yourself.

If Android's backup is on, settings, saved climbs, and saved points and criteria are copied to your backup account; the values of the form, the last starts and the results of the searches are not copied to the cloud.

## What you share yourself

A **GPX file** contains the route, and may begin at your start. The **diagnosis** of a search contains the starting point. Look at them before sending them, above all if you start from home.

The **file made by "Export…"** holds everything you saved: climbs with their starts, labels, notes and dates, points with their name and exact position, criteria and settings, weight included. It is not encrypted. The app writes it only where you choose and sends it to no one; if you choose an online folder, that service receives it.

## Deleting the data

Climbs, starts, criteria and cache can be deleted in the app. Uninstalling it deletes everything on the phone; a copy may remain in Android's backup, which you manage in the phone's settings.

## Changes and questions

If what the app sends or saves changes, this page changes with it; its history is public in the repository. For questions, open an issue in the repository, without writing personal data in it.
