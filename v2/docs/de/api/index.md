# REST API

Mit der REST API können deine eigenen Programme alles, was das Fenster kann: eine Website, die zeigt, wer online ist, ein Discord-Bot, der bannt, ein Shop, der Gegenstände verteilt.

## Einschalten {#start}

1. Öffne `PalDefender/RESTAPI/RESTConfig.json` und setze `"Enabled"` auf `true`.
2. Erstelle ein Token, siehe unten.
3. Starte den Server neu. Im Log steht dann `Running PalDefender RESTAPI on port 17993`.

| Feld | Standard | Was es tut |
| --- | --- | --- |
| `Enabled` | `false` | Schaltet die API ein. |
| `Address` | `0.0.0.0` | Von wo aus sie erreichbar ist. `127.0.0.1` ist nur der Rechner selbst. |
| `Port` | `17993` | Der Port |
| `LogConsole` | `false` | Zeigt Anfragen in der Konsole. |
| `DefaultPermissions` | keine | Was eine Anfrage ohne Token darf. Am besten leer lassen. |
| `Cors` | alle | Welche Websites die API aus einem Browser nutzen dürfen |

!!! danger "Gib den Port nicht für das Internet frei"
    Die API ist nicht verschlüsselt. Setze `Address` auf `127.0.0.1`, wenn dein Programm auf demselben Rechner läuft. Brauchst du sie von außen, dann schalte einen Reverse Proxy mit HTTPS davor, zum Beispiel Caddy oder nginx.

## Token {#tokens}

Jede Datei in `PalDefender/RESTAPI/Tokens` ist ein Token, außer `TokenExample.json`. Kopiere diese Datei, gib der Kopie einen anderen Namen und ändere sie:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Erstelle für jedes Programm ein eigenes Token. Sein Name steht im Verlauf, so siehst du, welches Programm was getan hat. `/reloadcfg` liest die Token neu ein.

## Berechtigungen {#permissions}

Die Berechtigung einer Adresse besteht aus `REST.` und ihren beiden Teilen: `players/give-item` braucht `REST.Players.GiveItem`, und `guilds/set-rank` braucht `REST.Guilds.SetRank`. `REST.Players.*` erlaubt eine ganze Gruppe, und `REST.*` erlaubt alles.

Diese heißen anders:

| Adresse | Berechtigung |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` und die Art, zum Beispiel `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Für Einstellungen, die nur der Besitzer ändern darf, braucht ein Token zusätzlich `REST.OwnerSettings`. Für ein Event braucht es die Berechtigung jedes einzelnen Schritts.

## Eine Anfrage {#request}

Alle Adressen liegen unter `/v1/pdapi/`. Sende das Token bei jeder Anfrage mit:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Lesen** geht mit `GET`, die Felder stehen in der Adresse: `?Player=steam_76561190000000000&Part=Items`. [Alle Adressen zum Lesen](reading.md)
- **Etwas ausführen** geht mit `POST`, die Felder stehen im JSON. [Alle Adressen für Aktionen](actions.md)

## Die Antwort {#answer}

Wenn es geklappt hat:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Wenn nicht:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Dein Programm sollte `Code` auswerten. `Message` ist für Menschen gedacht und in der Sprache des Servers.

| Status | Bedeutung |
| --- | --- |
| `400` | Etwas an der Anfrage stimmt nicht, oder sie ließ sich nicht ausführen. `Message` sagt, was los ist. |
| `401` | Das Token ist unbekannt. |
| `403` | Dem Token fehlt die Berechtigung. `Message` nennt sie. |
| `404` | Diese Adresse gibt es nicht. |

`SERVER_STARTING` bedeutet, dass die Welt noch nicht bereit ist. `REQUEST_TIMEOUT` sagt, ob die Anfrage aufgegeben wurde oder noch ausgeführt werden kann.
