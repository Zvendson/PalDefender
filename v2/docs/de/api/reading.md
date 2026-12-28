# Lesen

Diese Adressen lesen nur. Nutze `GET` und schreib die Felder in die Adresse: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` ist eine UserId, eine PlayerUId oder der Name von jemandem, der online ist.

## Spieler {#players}

| Adresse | Felder | Was sie liefert |
| --- | --- | --- |
| `players/list` | | Alle Spieler, die je da waren |
| `players/find` | `Text`, `Key`, `Limit` | Spieler aus dem Verlauf |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Ein Profil, auch offline. `Part` ist `Overview`, `Items`, `Pals`, `Bases` oder `Statistics`. |
| `players/inventory` | `Player` | Die Gegenstände eines Spielers, der online ist |
| `players/pals` | `Player` | Seine Pals |
| `players/technologies` | `Player` | Seine Technologien |
| `players/progression` | `Player` | Level, Punkte und Lifmunk-Statuetten |
| `players/notes` | `Player` | Notizen und Verwarnungen |
| `bans/overview`, `bans/list` | | Banns und gespeicherte Gründe, oder nur die Banns |
| `gifts/list` | | Wartende Geschenke |
| `reports/list` | | Meldungen |

## Welt {#world}

| Adresse | Felder | Was sie liefert |
| --- | --- | --- |
| `map/overview` | `Offline` | Spieler und Lager mit ihren Orten |
| `map/buildings` | `Base`, oder `Near` (`x,y`) und `Radius` | Gebäude |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Wo ein Spieler entlanggegangen ist |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Wo Spieler waren, oder wo etwas passiert ist |
| `zones/list`, `rules/list` | | Zonen und Spielerregeln |
| `oilrigs/list` | | Was auf den Bohrinseln zerstört ist |
| `guilds/list` | | Gilden mit Mitgliedern und Lagern |
| `guilds/details` | `Guild` | Alles über eine Gilde |
| `guilds/storage` | `Guild`, `Container` | Die Behälter einer Gilde, oder was in einem davon liegt. `GuildChest` ist die Gildentruhe. |
| `items/owners` | `Item` | Wer einen Gegenstand hat: Spieler, die online sind, und Behälter |
| `items/offline-owners` | `Item` | Dasselbe für Spieler, die offline sind |
| `bases/inactive` | `Days` | Lager, die so lange niemand benutzt hat |
| `bases/cleanup` | | Wie weit das Entfernen inaktiver Lager ist |
| `bases/stored` | | Die gesicherten Lager |

## Verlauf und Chat {#history}

| Adresse | Felder | Was sie liefert |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Was passiert ist, das Neueste zuerst |
| `history/suspects` | | Wer beim Cheaten erwischt wurde |
| `messages/chat` | `Before`, `Limit` | Der globale Chat |
| `staff-chat/read` | | Der Team-Chat |
| `undo/list` | | Was sich rückgängig machen lässt |

`Kinds` ist eines oder mehrere davon, durch Kommas getrennt: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Zeiten sind in Sekunden seit 1970 angegeben.

## Server {#server}

| Adresse | Felder | Was sie liefert |
| --- | --- | --- |
| `server/status` | | Spieler, Bildrate, Tag und Uhrzeit, Laufzeit, Versionen |
| `server/version` | | Die Version von PalDefender |
| `server/catalog` | | IDs und Namen aller Gegenstände, Pals, NPCs und Lifmunk-Statuetten |
| `creative/list` | | Kits und Beschwörungen |
| `events/list` | | Events, und wann jedes das nächste Mal läuft |
| `admins/list` | | Admins, Rollen und offene Einladungen |
| `settings/list` | | Die Einstellungen. Bei Webhooks steht nur, ob sie gesetzt sind. |
| `whitelist/list` | | Die Whitelist |
