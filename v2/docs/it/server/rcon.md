# RCON

PalDefender aggiunge i suoi [comandi](commands.md) all'RCON del gioco. Va bene qualsiasi programma RCON.

## Attivarla {#turn-it-on}

RCON fa parte di Palworld stesso. In `PalWorldSettings.ini` imposta `RCONEnabled=True`, scegli una `AdminPassword` e riavvia il server. La porta è `25575`, a meno che tu non cambi `RCONPort`.

!!! danger "Non aprire mai la porta RCON verso internet"
    RCON non è cifrato, e chi conosce la password può fare tutto. Usalo sulla macchina stessa, nella tua rete domestica o tramite una VPN.

## Usarlo {#use-it}

- Invia i comandi senza la barra: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` elenca tutti i comandi e quante parole richiede ciascuno.
- Ogni comando invia esattamente una risposta. `version` e alcuni altri rispondono in JSON.
- RCON può fare tutto. I ruoli valgono solo nella chat, nella finestra e nella REST API.

## Lettere che arrivano rovinate {#base64}

Alcuni programmi RCON rovinano lettere come `ä`, `я` o `漢`. Invia un comando del genere come Base64. PalDefender lo riconosce da solo e risponde anche lui in Base64. I comandi normali continuano a funzionare allo stesso tempo.

`RCONbase64` non serve quasi mai: è per i programmi che inviano in Base64 testi molto brevi che non sono comandi.

## Meglio: la REST API {#better-the-rest-api}

Per i tuoi strumenti, la [REST API](../api/index.md) è la scelta migliore. Ha un token per ogni programma, permessi, e risposte che un programma può leggere.
