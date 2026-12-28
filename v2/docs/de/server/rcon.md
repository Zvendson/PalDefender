# RCON

PalDefender erweitert das RCON des Spiels um seine [Befehle](commands.md). Jedes RCON-Programm funktioniert.

## Einschalten {#turn-it-on}

RCON gehört zu Palworld selbst. Setze in `PalWorldSettings.ini` `RCONEnabled=True`, wähle ein `AdminPassword` und starte den Server neu. Der Port ist `25575`, solange du `RCONPort` nicht änderst.

!!! danger "Gib den RCON-Port nie für das Internet frei"
    RCON ist nicht verschlüsselt, und wer das Passwort kennt, darf alles. Nutze es auf dem Rechner selbst, in deinem Heimnetz oder über ein VPN.

## So benutzt du es {#use-it}

- Sende Befehle ohne den Schrägstrich: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` listet alle Befehle auf und wie viele Wörter jeder braucht.
- Jeder Befehl sendet genau eine Antwort. `version` und einige andere antworten in JSON.
- RCON darf alles. Rollen gelten nur im Chat, im Fenster und in der REST API.

## Buchstaben, die kaputt ankommen {#base64}

Manche RCON-Programme beschädigen Buchstaben wie `ä`, `я` oder `漢`. Sende einen solchen Befehl als Base64. PalDefender erkennt das von selbst und antwortet ebenfalls in Base64. Normale Befehle funktionieren gleichzeitig weiter.

`RCONbase64` brauchst du fast nie: Es ist für Programme, die sehr kurze Texte in Base64 senden, die keine Befehle sind.

## Besser: die REST API {#better-the-rest-api}

Für deine eigenen Werkzeuge ist die [REST API](../api/index.md) die bessere Wahl. Sie hat ein Token für jedes Programm, Berechtigungen und Antworten, die ein Programm lesen kann.
