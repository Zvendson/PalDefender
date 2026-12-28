# Lectura

Estas direcciones solo leen. Usa `GET` y pon los campos en la dirección: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` es un UserId, un PlayerUId o el nombre de alguien que está en línea.

## Jugadores {#players}

| Dirección | Campos | Qué responde |
| --- | --- | --- |
| `players/list` | | Todos los jugadores vistos alguna vez |
| `players/find` | `Text`, `Key`, `Limit` | Jugadores del historial |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Un perfil, también de alguien desconectado. `Part` es `Overview`, `Items`, `Pals`, `Bases` o `Statistics`. |
| `players/inventory` | `Player` | Los objetos de un jugador en línea |
| `players/pals` | `Player` | Sus Pals |
| `players/technologies` | `Player` | Sus tecnologías |
| `players/progression` | `Player` | Nivel, puntos y efigies |
| `players/notes` | `Player` | Notas y advertencias |
| `bans/overview`, `bans/list` | | Baneos y motivos guardados, o solo los baneos |
| `gifts/list` | | Regalos pendientes |
| `reports/list` | | Reportes |

## Mundo {#world}

| Dirección | Campos | Qué responde |
| --- | --- | --- |
| `map/overview` | `Offline` | Jugadores y bases con sus lugares |
| `map/buildings` | `Base`, o `Near` (`x,y`) y `Radius` | Construcciones |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Por dónde anduvo un jugador |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Dónde estuvieron los jugadores, o dónde ocurrió algo |
| `zones/list`, `rules/list` | | Zonas y reglas para jugadores |
| `oilrigs/list` | | Qué está destruido en las plataformas petrolíferas |
| `guilds/list` | | Gremios con sus miembros y bases |
| `guilds/details` | `Guild` | Todo sobre un gremio |
| `guilds/storage` | `Guild`, `Container` | Los contenedores de un gremio, o lo que hay en uno. `GuildChest` es el cofre de gremio. |
| `items/owners` | `Item` | Quién tiene un objeto: jugadores en línea y contenedores |
| `items/offline-owners` | `Item` | Lo mismo para los jugadores desconectados |
| `bases/inactive` | `Days` | Bases que nadie usó durante ese tiempo |
| `bases/cleanup` | | Cómo va la eliminación de bases inactivas |
| `bases/stored` | | Las bases guardadas |

## Historial y chat {#history}

| Dirección | Campos | Qué responde |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Lo que pasó, primero lo más reciente |
| `history/suspects` | | A quién se descubrió haciendo trampa |
| `messages/chat` | `Before`, `Limit` | El chat global |
| `staff-chat/read` | | El chat del equipo |
| `undo/list` | | Lo que se puede deshacer |

`Kinds` es uno o más de estos, separados por comas: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Las horas están en segundos desde 1970.

## Servidor {#server}

| Dirección | Campos | Qué responde |
| --- | --- | --- |
| `server/status` | | Jugadores, cuadros por segundo, día y hora, tiempo en funcionamiento, versiones |
| `server/version` | | La versión de PalDefender |
| `server/catalog` | | ID y nombres de todos los objetos, Pals, NPC y efigies |
| `creative/list` | | Kits e invocaciones |
| `events/list` | | Eventos, y cuándo se ejecuta cada uno la próxima vez |
| `admins/list` | | Admins, roles e invitaciones abiertas |
| `settings/list` | | Los ajustes. De los webhooks solo se dice si están configurados. |
| `whitelist/list` | | La lista blanca |
