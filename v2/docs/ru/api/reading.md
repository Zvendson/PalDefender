# Чтение

Эти адреса только читают. Используйте `GET` и указывайте поля в адресе: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` — это UserId, PlayerUId или имя игрока, который сейчас в сети.

## Игроки {#players}

| Адрес | Поля | Что в ответе |
| --- | --- | --- |
| `players/list` | | Все игроки, которые когда-либо заходили |
| `players/find` | `Text`, `Key`, `Limit` | Игроки из истории |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Профиль, в том числе игрока не в сети. `Part` — это `Overview`, `Items`, `Pals`, `Bases` или `Statistics`. |
| `players/inventory` | `Player` | Предметы игрока, который в сети |
| `players/pals` | `Player` | Палы игрока |
| `players/technologies` | `Player` | Технологии игрока |
| `players/progression` | `Player` | Уровень, очки и статуи Лифманка |
| `players/notes` | `Player` | Заметки и предупреждения |
| `bans/overview`, `bans/list` | | Баны и сохранённые причины или только баны |
| `gifts/list` | | Подарки, которые ждут игроков |
| `reports/list` | | Жалобы |

## Мир {#world}

| Адрес | Поля | Что в ответе |
| --- | --- | --- |
| `map/overview` | `Offline` | Игроки и базы с их координатами |
| `map/buildings` | `Base` или `Near` (`x,y`) и `Radius` | Постройки |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Где ходил игрок |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Где были игроки или где что-то произошло |
| `zones/list`, `rules/list` | | Зоны и правила для игроков |
| `oilrigs/list` | | Что уничтожено на нефтяных платформах |
| `guilds/list` | | Гильдии с участниками и базами |
| `guilds/details` | `Guild` | Всё об одной гильдии |
| `guilds/storage` | `Guild`, `Container` | Контейнеры гильдии или содержимое одного из них. `GuildChest` — это сундук гильдии. |
| `items/owners` | `Item` | У кого есть предмет: игроки в сети и контейнеры |
| `items/offline-owners` | `Item` | То же для игроков не в сети |
| `bases/inactive` | `Days` | Базы, которыми никто не пользовался столько дней |
| `bases/cleanup` | | Как идёт удаление неактивных баз |
| `bases/stored` | | Сохранённые базы |

## История и чат {#history}

| Адрес | Поля | Что в ответе |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Что произошло, сначала новое |
| `history/suspects` | | Кто попался на читах |
| `messages/chat` | `Before`, `Limit` | Глобальный чат |
| `staff-chat/read` | | Чат персонала |
| `undo/list` | | Что можно отменить |

`Kinds` — одно или несколько значений через запятую: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Время указано в секундах с 1970 года.

## Сервер {#server}

| Адрес | Поля | Что в ответе |
| --- | --- | --- |
| `server/status` | | Игроки, частота кадров, день и время, время работы, версии |
| `server/version` | | Версия PalDefender |
| `server/catalog` | | Id и названия всех предметов, Палов, NPC и статуй Лифманка |
| `creative/list` | | Наборы и призывы |
| `events/list` | | События и время следующего запуска каждого |
| `admins/list` | | Админы, роли и открытые приглашения |
| `settings/list` | | Настройки. Для вебхуков видно только, заданы ли они. |
| `whitelist/list` | | Белый список |
