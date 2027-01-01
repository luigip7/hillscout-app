# Road files

🇬🇧 English · [🇮🇹 Italiano](README.it.md)

`make_tiles.py` cuts an OpenStreetMap extract into tiles of 0.1° × 0.15°, with what HillScout needs: roads and trails with all their tags, places, turn restrictions, marked trails, water, drinking water and huts. The elements are the same that an Overpass server gives for the same tile.

```bash
sudo apt install osmium-tool && pip install -r requirements.txt
python3 make_tiles.py EXTRACT.osm.pbf AREA.poly NAME OUT_FOLDER
```

It writes two files: `NAME.bin`, with the tiles one after the other, and `NAME.json`, which says where each one begins and how long its parts are (each part is a gzip of its own). A tile is read with one partial request. Only tiles wholly inside the area are written.

The workflow *Road files* does it on GitHub for one area at a time, from the extracts of [Geofabrik](https://download.geofabrik.de/), and publishes the two files as a release.

**Licences.** Program: [GPL-3.0-or-later](LICENSE), © 2026 luigip7. Files: [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

## The list the app reads

`areas.json` names the files in use: for each area its `name` and the `tag` of the release. The app reads it at most once a day and takes its files only from the releases of this repository. Between two files with the same tile, the newer data win. `stop` holds the host names of public Overpass servers the app must no longer ask.

To change edition: run `roads.yml`, check the release, write its tag here. The release before stays for some days, for the searches that began with it. One element to a line, in Overpass's order: the app relies on both.
