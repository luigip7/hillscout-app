# File delle strade

[🇬🇧 English](README.md) · 🇮🇹 Italiano

`make_tiles.py` taglia un estratto di OpenStreetMap in riquadri di 0,1° × 0,15°, con ciò che serve a HillScout: strade e sentieri con tutte le loro etichette, luoghi, divieti di svolta, sentieri segnati, acque, acqua potabile e rifugi. Gli elementi sono gli stessi che un server Overpass dà per lo stesso riquadro.

```bash
sudo apt install osmium-tool && pip install -r requirements.txt
python3 make_tiles.py ESTRATTO.osm.pbf AREA.poly NOME CARTELLA
```

Scrive due file: `NOME.bin`, con i riquadri uno dopo l'altro, e `NOME.json`, che dice dove comincia ciascuno e quanto sono lunghe le sue parti (ogni parte è un gzip a sé). Un riquadro si legge con una sola richiesta parziale. Si scrivono solo i riquadri tutti dentro l'area.

La procedura *Road files* lo fa su GitHub per un'area alla volta, dagli estratti di [Geofabrik](https://download.geofabrik.de/), e pubblica i due file come release.

**Licenze.** Programma: [GPL-3.0-or-later](LICENSE), © 2026 luigip7. File: [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), © [contributori di OpenStreetMap](https://www.openstreetmap.org/copyright).
