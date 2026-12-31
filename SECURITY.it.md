# Sicurezza

[🇬🇧 English](SECURITY.md) · 🇮🇹 Italiano

**Non descrivere in una segnalazione pubblica** una falla che si potrebbe usare per danneggiare gli utenti. Se la scheda *Security* di questo repository mostra *Report a vulnerability*, usa quella: è privata. Altrimenti scrivi a chi ti ha invitato, o apri una segnalazione che dica solo che hai una falla da riferire, senza dettagli.

Indica la versione che usi (*Impostazioni › Informazioni*), che cosa succede e come riprodurlo. Togli il punto di partenza e altri dati personali.

HillScout è mantenuta da una persona sola nel tempo libero: non c'è un tempo di risposta garantito né un compenso. Si corregge solo l'ultima versione.

Che cosa conta di più: dati che escono dal telefono senza essere elencati nell'[informativa](PRIVACY.it.md); file o risposte dei server che fanno eseguire codice all'app, o la fanno leggere o scrivere fuori dal suo spazio; accesso di altre app a salite salvate, partenze o posizione.

## Controllare un APK

Ogni APK ufficiale è firmato con lo stesso certificato. Se l'impronta SHA-256 è diversa da questa, non installarlo (`apksigner verify --print-certs FILE.apk`):

```
142d5a8dd9e6b2bc51df4e5212a4af8af382778ee9e0f1ebef7d4befb1d235bd
```
