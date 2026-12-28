# Wszystkie pliki

Wszystko, co przechowuje PalDefender, jest w folderze `PalDefender`: w `Pal/Binaries/Win64` w systemie Windows, w `Pal/Binaries/Linux` w systemie Linux.

| Plik lub folder | Co zawiera |
| --- | --- |
| `Config.json` | [Ustawienia](settings.md) |
| `AdminClient.json` | [Role](roles.md), admini, zaproszenia i klucz serwera. Nigdy go nie udostępniaj. |
| `AdminClientOwnerPassword.txt` | Hasło jednorazowe dla pierwszego właściciela, dopóki nie zostanie użyte |
| `Banlist.json` | [Bany](moderation.md#bans) |
| `WhiteList.json` | [Biała lista](moderation.md#whitelist) |
| `Moderation.json` | Zapisane powody, notatki i ostrzeżenia |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Zgłoszenia, czat ekipy i prezenty dla graczy, którzy są offline |
| `Players.json` | Wszyscy gracze, którzy kiedykolwiek dołączyli, z nazwami, adresami IP i czasem gry. Bez `savePlayerIPs` adresy nie są zapisywane. |
| `Zones.json`, `PlayerRules.json` | [Strefy i zasady dla graczy](zones-and-rules.md) |
| `Events.json` | [Wydarzenia](events.md) |
| `Kits.json` | [Zestawy](../client/creative.md#kits) |
| `Undo.json` | Co admini ostatnio dali i usunęli |
| `History.db` | [Historia](logs-and-discord.md#history) |
| `StoredBases/` | [Zachowane bazy](bases.md) |
| `DeletedBases/` | Co było w każdej zniszczonej bazie, do wglądu |
| `Pals/Templates/` | [Szablony Pali](pal-templates.md) |
| `Pals/Summons/` | [Przywołania](summons.md) |
| `Pals/ImportRules/` | [Zasady importu](import-rules.md) |
| `Pals/Deleted/` | Kopia każdego Pala usuniętego przez admina |
| `RESTAPI/` | Ustawienia i tokeny [REST API](../api/index.md) |
| `Logs/` | [Pliki logów](logs-and-discord.md#logs) |
| `Crashes/` | Raport z każdej [awarii](logs-and-discord.md#crashes) |

## Edycja ręczna {#editing}

- Po zmianie w `Config.json`, `WhiteList.json` lub `Banlist.json` wpisz `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` i `Moderation.json` są wczytywane ponownie automatycznie.
- Jeśli w pliku jest błąd, PalDefender informuje o tym w logu, zachowuje to, co miał, i nie nadpisuje twojego pliku.

## Kopie zapasowe {#backups}

Co jakiś czas kopiuj cały folder, najlepiej gdy serwer jest wyłączony. Pasuje on do świata danego serwera: zachowane bazy, prezenty i cofanie nie działają w innym świecie, z wyjątkiem [kopii baz](bases.md#copy).
