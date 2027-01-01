# Informativa sulla privacy

[🇬🇧 English](PRIVACY.md) · 🇮🇹 Italiano

HillScout, versione 1.44.0. Ultimo aggiornamento: 01/01/2027.

**In breve:** l'app non ha account, pubblicità, analisi d'uso né server propri. L'autore non riceve nessun dato. Per funzionare, l'app chiede mappe, strade e quote a servizi pubblici di altri, che vedono il tuo indirizzo IP e la zona che stai guardando.

## Che cosa esce dal telefono, e verso chi

| Servizio | Quando | Che cosa riceve |
|---|---|---|
| GitHub (`github.com` e i suoi indirizzi di download), dove stanno le strade già pronte. **Solo nell'edizione su invito** | L'elenco dei file al più una volta al giorno, quando prepari una ricerca o mostri il livello "Strade già pronte"; i file durante una ricerca, per le zone non ancora in cache | Per l'elenco, niente sulla zona. Durante una ricerca, quali riquadri del file si leggono, cioè la zona. Non la partenza esatta |
| Server Overpass pubblici (dati OpenStreetMap): `overpass.private.coffee`, `ovp.dresel.systems` e, se non rispondono, `overpass-api.de`. **Solo nell'edizione su invito** ("HillScout Atlas") | Durante una ricerca, per le zone che non sono né in cache né nei file già pronti, e quando chiedi di aggiornare le strade | Il riquadro di coordinate di ogni zona e il tipo di strade e luoghi richiesti. Non la partenza esatta |
| Un server Overpass scelto da te, se ne indichi uno (*Impostazioni › Server dei dati stradali*) | Al posto di quelli pubblici qui sopra, che non vengono più interrogati | Gli stessi dati |
| Mapterhorn (`tiles.mapterhorn.com`) oppure, in alternativa, Terrain Tiles su Amazon Web Services | Durante una ricerca; Mapterhorn anche quando si mostra il rilievo | I numeri delle tessere di quota, cioè la zona |
| OpenFreeMap (`tiles.openfreemap.org`) | Quando la mappa è a schermo | I numeri delle tessere della mappa, cioè la zona mostrata |
| Il servizio di geocodifica del telefono (su molti telefoni, quello di Google) | Quando cerchi un luogo per nome, e per dare un indirizzo alla partenza | Il testo scritto, oppure le **coordinate precise** della partenza |
| Nominatim (`nominatim.openstreetmap.org`) | Solo se il servizio del telefono non trova nulla per un nome che hai scritto; la risposta resta sul telefono | Il testo scritto |

Come per ogni connessione, ogni servizio vede anche l'indirizzo IP del telefono, l'ora e il nome dell'app (ai servizi a cui chiede strade, quote e luoghi dà anche l'indirizzo del progetto, uguale per tutti). Per quanto tempo li conservi dipende dalle sue regole. L'app chiede questi dati solo per mostrarti mappe e risultati.

## La tua posizione

Il permesso di posizione è facoltativo: senza, scegli la partenza sulla mappa. L'app legge la posizione solo quando lo chiedi, non in secondo piano. Il punto diventa la partenza della ricerca ed è trattato come nella tabella qui sopra.

## Che cosa resta sul telefono

- Impostazioni, salite salvate con etichette, note e date, punti e criteri salvati, ricerche precedenti e risultati.
- Una cache di strade e quote, che si può cancellare nelle impostazioni.
- Dopo una chiusura anomala, un rapporto tecnico. Non viene inviato a nessuno: puoi copiarlo o condividerlo tu.

Se il backup di Android è attivo, impostazioni, salite salvate, punti e criteri salvati vengono copiati nel tuo account di backup; i valori del modulo, le ultime partenze e i risultati delle ricerche non vengono copiati nel cloud.

## Che cosa condividi tu

Un **file GPX** contiene il percorso, e può cominciare dalla tua partenza. La **diagnosi** di una ricerca contiene il punto di partenza. Guardali prima di mandarli, soprattutto se parti da casa.

Il **file di "Esporta…"** contiene tutto ciò che hai salvato: salite con le loro partenze, etichette, note e date, punti con nome e posizione esatta, criteri e impostazioni, compreso il peso. Non è cifrato. L'app lo scrive solo dove scegli tu e non lo manda a nessuno; se scegli una cartella in rete, lo riceve quel servizio.

## Cancellare i dati

Salite, partenze, criteri e cache si cancellano nell'app. Disinstallandola si cancella tutto ciò che è sul telefono; una copia può restare nel backup di Android, che gestisci dalle impostazioni del telefono.

## Modifiche e domande

Se cambia ciò che l'app invia o salva, cambia anche questa pagina; la sua storia è pubblica nel repository. Per domande, apri una segnalazione nel repository, senza scriverci dati personali.
