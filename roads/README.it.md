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

## L'elenco letto dall'app

`areas.json` nomina i file in uso: per ogni area il nome (`name`) e il `tag` della release. L'app lo legge al più una volta al giorno e prende i file solo dalle release di questo repository. Fra due file con lo stesso riquadro valgono i dati più recenti. `stop` contiene i nomi dei server Overpass pubblici che l'app non deve più interrogare.

Per cambiare edizione: lanciare `roads.yml`, controllare la release, scriverne qui il tag. La release di prima resta qualche giorno, per le ricerche cominciate con quella. Un elemento per riga, nell'ordine di Overpass: l'app conta su entrambe le cose.
