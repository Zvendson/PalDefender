# Lecture

Ces adresses ne font que lire. Utilisez `GET` et mettez les champs dans l'adresse : `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` est un UserId, un PlayerUId ou le nom d'une personne en ligne.

## Joueurs {#players}

| Adresse | Champs | Ce qu'elle renvoie |
| --- | --- | --- |
| `players/list` | | Tous les joueurs déjà venus |
| `players/find` | `Text`, `Key`, `Limit` | Les joueurs de l'historique |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Un profil, même hors ligne. `Part` vaut `Overview`, `Items`, `Pals`, `Bases` ou `Statistics`. |
| `players/inventory` | `Player` | Les objets d'un joueur en ligne |
| `players/pals` | `Player` | Ses Pals |
| `players/technologies` | `Player` | Ses technologies |
| `players/progression` | `Player` | Niveau, points et statues de Lifmunk |
| `players/notes` | `Player` | Notes et avertissements |
| `bans/overview`, `bans/list` | | Bannissements et motifs enregistrés, ou seulement les bannissements |
| `gifts/list` | | Les cadeaux en attente |
| `reports/list` | | Signalements |

## Monde {#world}

| Adresse | Champs | Ce qu'elle renvoie |
| --- | --- | --- |
| `map/overview` | `Offline` | Les joueurs et les bases avec leur emplacement |
| `map/buildings` | `Base`, ou `Near` (`x,y`) et `Radius` | Constructions |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Où un joueur est allé |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Où se trouvaient les joueurs, ou bien où quelque chose s'est passé |
| `zones/list`, `rules/list` | | Les zones et les règles pour les joueurs |
| `oilrigs/list` | | Ce qui est détruit sur les plates-formes pétrolières |
| `guilds/list` | | Les guildes avec leurs membres et leurs bases |
| `guilds/details` | `Guild` | Tout sur une guilde |
| `guilds/storage` | `Guild`, `Container` | Les conteneurs d'une guilde, ou le contenu de l'un d'eux. `GuildChest` est le coffre de guilde. |
| `items/owners` | `Item` | Qui possède un objet : joueurs en ligne et conteneurs |
| `items/offline-owners` | `Item` | La même chose pour les joueurs hors ligne |
| `bases/inactive` | `Days` | Les bases que personne n'a utilisées depuis cette durée |
| `bases/cleanup` | | Où en est la suppression des bases inactives |
| `bases/stored` | | Les bases sauvegardées |

## Historique et tchat {#history}

| Adresse | Champs | Ce qu'elle renvoie |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Ce qui s'est passé, le plus récent d'abord |
| `history/suspects` | | Qui s'est fait prendre à tricher |
| `messages/chat` | `Before`, `Limit` | Le tchat global |
| `staff-chat/read` | | Le tchat du staff |
| `undo/list` | | Ce qui peut être annulé |

`Kinds` contient une ou plusieurs de ces valeurs, séparées par des virgules : `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Les heures sont en secondes depuis 1970.

## Serveur {#server}

| Adresse | Champs | Ce qu'elle renvoie |
| --- | --- | --- |
| `server/status` | | Joueurs, images par seconde, jour et heure, durée de fonctionnement, versions |
| `server/version` | | La version de PalDefender |
| `server/catalog` | | Identifiants et noms de tous les objets, Pals, PNJ et statues de Lifmunk |
| `creative/list` | | Kits et invocations |
| `events/list` | | Les événements, et quand chacun aura lieu la prochaine fois |
| `admins/list` | | Admins, rôles et invitations en attente |
| `settings/list` | | Les paramètres. Pour les webhooks, la réponse dit seulement s'ils sont définis. |
| `whitelist/list` | | La liste blanche |
