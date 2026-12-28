# Leitura

Estes endereços apenas leem. Use `GET` e coloque os campos no endereço: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` é um UserId, um PlayerUId ou o nome de alguém que está online.

## Jogadores {#players}

| Endereço | Campos | O que ele responde |
| --- | --- | --- |
| `players/list` | | Todos os jogadores já vistos |
| `players/find` | `Text`, `Key`, `Limit` | Os jogadores do histórico |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Um perfil, também offline. `Part` é `Overview`, `Items`, `Pals`, `Bases` ou `Statistics`. |
| `players/inventory` | `Player` | Os itens de um jogador que está online |
| `players/pals` | `Player` | Os Pals dele |
| `players/technologies` | `Player` | As tecnologias dele |
| `players/progression` | `Player` | Nível, pontos e efígies |
| `players/notes` | `Player` | Notas e avisos |
| `bans/overview`, `bans/list` | | Banimentos e motivos salvos, ou só os banimentos |
| `gifts/list` | | Presentes à espera |
| `reports/list` | | Denúncias |

## Mundo {#world}

| Endereço | Campos | O que ele responde |
| --- | --- | --- |
| `map/overview` | `Offline` | Jogadores e bases com suas posições |
| `map/buildings` | `Base`, ou `Near` (`x,y`) e `Radius` | Construções |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Por onde um jogador andou |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Onde os jogadores estiveram, ou onde algo aconteceu |
| `zones/list`, `rules/list` | | Zonas e regras para jogadores |
| `oilrigs/list` | | O que está destruído nas plataformas petrolíferas |
| `guilds/list` | | Guildas com membros e bases |
| `guilds/details` | `Guild` | Tudo sobre uma guilda |
| `guilds/storage` | `Guild`, `Container` | Os contêineres de uma guilda, ou o que há em um deles. `GuildChest` é o Baú de Guilda. |
| `items/owners` | `Item` | Quem tem um item: jogadores online e contêineres |
| `items/offline-owners` | `Item` | O mesmo para jogadores que estão offline |
| `bases/inactive` | `Days` | Bases que ninguém usa há esse tempo |
| `bases/cleanup` | | Como está a remoção das bases inativas |
| `bases/stored` | | As bases salvas |

## Histórico e chat {#history}

| Endereço | Campos | O que ele responde |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | O que aconteceu, do mais novo ao mais antigo |
| `history/suspects` | | Quem foi pego trapaceando |
| `messages/chat` | `Before`, `Limit` | O chat global |
| `staff-chat/read` | | O chat da equipe |
| `undo/list` | | O que pode ser desfeito |

`Kinds` é um ou mais destes, separados por vírgulas: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Os horários são dados em segundos desde 1970.

## Servidor {#server}

| Endereço | Campos | O que ele responde |
| --- | --- | --- |
| `server/status` | | Jogadores, taxa de quadros, dia e hora, tempo ligado, versões |
| `server/version` | | A versão do PalDefender |
| `server/catalog` | | Ids e nomes de todos os itens, Pals, NPCs e efígies |
| `creative/list` | | Kits e invocações |
| `events/list` | | Eventos, e quando cada um será executado |
| `admins/list` | | Admins, cargos e convites em aberto |
| `settings/list` | | As configurações. Sobre os webhooks, só se vê se estão definidos. |
| `whitelist/list` | | A whitelist |
