# Lettura

Questi indirizzi leggono soltanto. Usa `GET` e metti i campi nell'indirizzo: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` è uno UserId, un PlayerUId o il nome di qualcuno online.

## Giocatori {#players}

| Indirizzo | Campi | Cosa risponde |
| --- | --- | --- |
| `players/list` | | Tutti i giocatori mai visti |
| `players/find` | `Text`, `Key`, `Limit` | I giocatori della cronologia |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Un profilo, anche offline. `Part` è `Overview`, `Items`, `Pals`, `Bases` o `Statistics`. |
| `players/inventory` | `Player` | Gli oggetti di un giocatore online |
| `players/pals` | `Player` | I suoi Pal |
| `players/technologies` | `Player` | Le sue tecnologie |
| `players/progression` | `Player` | Livello, punti ed effigi |
| `players/notes` | `Player` | Note e avvertimenti |
| `bans/overview`, `bans/list` | | Ban e motivi salvati, oppure solo i ban |
| `gifts/list` | | I regali in attesa |
| `reports/list` | | Segnalazioni |

## Mondo {#world}

| Indirizzo | Campi | Cosa risponde |
| --- | --- | --- |
| `map/overview` | `Offline` | Giocatori e basi con la loro posizione |
| `map/buildings` | `Base`, oppure `Near` (`x,y`) e `Radius` | Edifici |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Dove è andato un giocatore |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Dove sono stati i giocatori, o dove è successo qualcosa |
| `zones/list`, `rules/list` | | Zone e regole per i giocatori |
| `oilrigs/list` | | Cosa è distrutto sulle piattaforme petrolifere |
| `guilds/list` | | Le gilde con membri e basi |
| `guilds/details` | `Guild` | Tutto su una gilda |
| `guilds/storage` | `Guild`, `Container` | I contenitori di una gilda, o il contenuto di uno. `GuildChest` è il forziere della gilda. |
| `items/owners` | `Item` | Chi ha un oggetto: giocatori online e contenitori |
| `items/offline-owners` | `Item` | Lo stesso per i giocatori offline |
| `bases/inactive` | `Days` | Le basi che nessuno usa da almeno quel tempo |
| `bases/cleanup` | | A che punto è la rimozione delle basi inattive |
| `bases/stored` | | Le basi salvate |

## Cronologia e chat {#history}

| Indirizzo | Campi | Cosa risponde |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Cosa è successo, dal più recente |
| `history/suspects` | | Chi è stato sorpreso a barare |
| `messages/chat` | `Before`, `Limit` | La chat globale |
| `staff-chat/read` | | La chat dello staff |
| `undo/list` | | Cosa si può annullare |

`Kinds` è uno o più di questi, separati da virgole: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Gli orari sono in secondi dal 1970.

## Server {#server}

| Indirizzo | Campi | Cosa risponde |
| --- | --- | --- |
| `server/status` | | Giocatori, frequenza dei fotogrammi, giorno e ora, tempo di attività, versioni |
| `server/version` | | La versione di PalDefender |
| `server/catalog` | | Id e nomi di tutti gli oggetti, i Pal, gli NPC e le effigi |
| `creative/list` | | Kit ed evocazioni |
| `events/list` | | Gli eventi, e quando si svolge la prossima volta ciascuno |
| `admins/list` | | Admin, ruoli e inviti aperti |
| `settings/list` | | Le impostazioni. Dei webhook dice solo se sono impostati. |
| `whitelist/list` | | La whitelist |
