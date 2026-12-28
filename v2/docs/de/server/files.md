# Alle Dateien

Alles, was PalDefender speichert, liegt im Ordner `PalDefender`: unter Windows in `Pal/Binaries/Win64`, unter Linux in `Pal/Binaries/Linux`.

| Datei oder Ordner | Was darin ist |
| --- | --- |
| `Config.json` | Die [Einstellungen](settings.md) |
| `AdminClient.json` | [Rollen](roles.md), Admins, Einladungen und der Schlüssel des Servers. Gib sie nie weiter. |
| `AdminClientOwnerPassword.txt` | Das Einmalpasswort für den ersten Besitzer, bis es benutzt wird |
| `Banlist.json` | Die [Banns](moderation.md#bans) |
| `WhiteList.json` | Die [Whitelist](moderation.md#whitelist) |
| `Moderation.json` | Gespeicherte Gründe, Notizen und Verwarnungen |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Meldungen, der Team-Chat und Geschenke für Spieler, die offline sind |
| `Players.json` | Alle Spieler, die je beigetreten sind, mit Namen, IP-Adressen und Spielzeit. Ohne `savePlayerIPs` fehlen die Adressen. |
| `Zones.json`, `PlayerRules.json` | [Zonen und Spielerregeln](zones-and-rules.md) |
| `Events.json` | [Events](events.md) |
| `Kits.json` | [Kits](../client/creative.md#kits) |
| `Undo.json` | Was Admins zuletzt gegeben und gelöscht haben |
| `History.db` | Der [Verlauf](logs-and-discord.md#history) |
| `StoredBases/` | [Gesicherte Lager](bases.md) |
| `DeletedBases/` | Was in jedem zerstörten Lager war, zum Nachlesen |
| `Pals/Templates/` | [Pal-Vorlagen](pal-templates.md) |
| `Pals/Summons/` | [Beschwörungen](summons.md) |
| `Pals/ImportRules/` | [Importregeln](import-rules.md) |
| `Pals/Deleted/` | Eine Kopie jedes Pals, den ein Admin gelöscht hat |
| `RESTAPI/` | Die Einstellungen und Token der [REST API](../api/index.md) |
| `Logs/` | Die [Logdateien](logs-and-discord.md#logs) |
| `Crashes/` | Ein Bericht zu jedem [Absturz](logs-and-discord.md#crashes) |

## Von Hand bearbeiten {#editing}

- Schreib nach einer Änderung in `Config.json`, `WhiteList.json` oder `Banlist.json` den Befehl `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` und `Moderation.json` werden von selbst neu eingelesen.
- Hat eine Datei einen Fehler, meldet PalDefender das im Log, behält den bisherigen Stand und überschreibt deine Datei nicht.

## Backups {#backups}

Kopiere ab und zu den ganzen Ordner, am besten während der Server aus ist. Er gehört zur Welt des Servers: Gesicherte Lager, Geschenke und „Rückgängig“ funktionieren in einer anderen Welt nicht, außer [Kopien von Lagern](bases.md#copy).
