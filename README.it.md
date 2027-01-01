# HillScout

[🇬🇧 English](README.md) · 🇮🇹 Italiano

Un'app Android che trova salite, ripetute e percorsi su strade e sentieri attorno a un punto, per chi corre, cammina o va in bici. È gratuita, senza pubblicità e senza account. I calcoli si fanno sul telefono.

**Per ora l'app è solo su invito**, con il nome "HillScout Atlas". Questo repository contiene la sua [informativa sulla privacy](PRIVACY.it.md) e le segnalazioni di problemi. Non c'è ancora un APK da scaricare né il codice sorgente dell'app: un'edizione pubblica, con il codice aperto, è prevista ma non certa, e non ha una data.

## Perché su invito

L'app prende le strade da [OpenStreetMap](https://www.openstreetmap.org/) tramite server che altri offrono gratis, e che reggono solo per una cerchia piccola. Un'edizione pubblica uscirà solo se potrà funzionare senza caricarli.

Se hai una copia, per favore non passarla ad altri. Se conosci qualcuno interessato, dillo a chi ti ha invitato.

## Segnalare un problema

[Apri una segnalazione](https://github.com/luigip7/hillscout-app/issues/new/choose), in italiano o in inglese. **Tutto ciò che scrivi lì è pubblico**, e lo è anche il tuo account GitHub. Se preferisci, scrivi a chi ti ha invitato.

- Indica la versione dell'app (*Impostazioni › Informazioni*), il telefono e la versione di Android, che cosa hai fatto e che cosa è successo.
- **Lascia fuori il tuo punto di partenza.** Diagnosi, rapporti di chiusura, file GPX e schermate possono mostrarlo: ripeti la ricerca da un altro posto, o togli le coordinate.
- Un sentiero che manca o con la difficoltà sbagliata dipende quasi sempre dai dati della mappa: si può correggere su [OpenStreetMap](https://www.openstreetmap.org/).
- Le falle di sicurezza non si segnalano in pubblico: vedi [Sicurezza](SECURITY.it.md).

## File delle strade

[`roads/`](roads/README.it.md) contiene un programma che prepara in anticipo le strade di un'area intera, così che l'app possa fare a meno di quei server dove i file ci sono. L'app li legge dalla versione 1.44.0.

## Prima di uscire

I percorsi sono calcolati da dati aperti, e nessuno li ha controllati. Possono contenere errori, e sentieri difficili, chiusi o poco visibili. Se un'informazione manca, non vuol dire che il tratto sia facile. I tempi sono stime. Controlla sempre, e decidi tu.

## Come è fatta

Il codice è scritto quasi tutto con un assistente di IA (Claude), sotto la direzione dell'autore, che sceglie che cosa fare e lo prova sul telefono.

Dati: © [contributori di OpenStreetMap](https://www.openstreetmap.org/copyright) (ODbL). Mappa: [OpenFreeMap](https://openfreemap.org/), © [OpenMapTiles](https://openmaptiles.org/). Quote: © [Mapterhorn](https://mapterhorn.com/attribution). L'elenco completo è nell'app, in *Impostazioni › Informazioni*.

© 2026 luigip7
