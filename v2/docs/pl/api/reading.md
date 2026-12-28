# Odczyt

Te adresy tylko odczytują dane. Użyj `GET` i umieść pola w adresie: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` to UserId, PlayerUId albo nazwa kogoś, kto jest online.

## Gracze {#players}

| Adres | Pola | Co zwraca |
| --- | --- | --- |
| `players/list` | | Wszystkich graczy, którzy kiedykolwiek tu grali |
| `players/find` | `Text`, `Key`, `Limit` | Graczy z historii |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Profil, także offline. `Part` to `Overview`, `Items`, `Pals`, `Bases` lub `Statistics`. |
| `players/inventory` | `Player` | Przedmioty gracza, który jest online |
| `players/pals` | `Player` | Jego Pale |
| `players/technologies` | `Player` | Jego technologie |
| `players/progression` | `Player` | Poziom, punkty i posążki |
| `players/notes` | `Player` | Notatki i ostrzeżenia |
| `bans/overview`, `bans/list` | | Bany i zapisane powody albo tylko bany |
| `gifts/list` | | Prezenty, które czekają |
| `reports/list` | | Zgłoszenia |

## Świat {#world}

| Adres | Pola | Co zwraca |
| --- | --- | --- |
| `map/overview` | `Offline` | Graczy i bazy wraz z położeniem |
| `map/buildings` | `Base` albo `Near` (`x,y`) i `Radius` | Budowle |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Trasę gracza |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Gdzie byli gracze albo gdzie coś się wydarzyło |
| `zones/list`, `rules/list` | | Strefy i zasady dla graczy |
| `oilrigs/list` | | Co jest zniszczone na platformach wiertniczych |
| `guilds/list` | | Gildie z członkami i bazami |
| `guilds/details` | `Guild` | Wszystko o jednej gildii |
| `guilds/storage` | `Guild`, `Container` | Pojemniki gildii albo zawartość jednego z nich. `GuildChest` to skrzynia gildii. |
| `items/owners` | `Item` | Kto ma dany przedmiot: gracze online i pojemniki |
| `items/offline-owners` | `Item` | To samo dla graczy, którzy są offline |
| `bases/inactive` | `Days` | Bazy, z których nikt nie korzystał od tylu dni |
| `bases/cleanup` | | Jak przebiega usuwanie nieaktywnych baz |
| `bases/stored` | | Zachowane bazy |

## Historia i czat {#history}

| Adres | Pola | Co zwraca |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Co się wydarzyło, od najnowszych |
| `history/suspects` | | Kogo przyłapano na oszukiwaniu |
| `messages/chat` | `Before`, `Limit` | Czat globalny |
| `staff-chat/read` | | Czat ekipy |
| `undo/list` | | Co można cofnąć |

`Kinds` to jeden lub więcej z tych rodzajów, oddzielonych przecinkami: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Czas jest podany w sekundach od 1970 roku.

## Serwer {#server}

| Adres | Pola | Co zwraca |
| --- | --- | --- |
| `server/status` | | Gracze, liczba klatek na sekundę, dzień i godzina, czas działania, wersje |
| `server/version` | | Wersja PalDefender |
| `server/catalog` | | Id i nazwy wszystkich przedmiotów, Pali, NPC i posążków |
| `creative/list` | | Zestawy i przywołania |
| `events/list` | | Wydarzenia i najbliższy termin każdego z nich |
| `admins/list` | | Admini, role i otwarte zaproszenia |
| `settings/list` | | Ustawienia. Przy webhookach widać tylko, czy są ustawione. |
| `whitelist/list` | | Biała lista |
