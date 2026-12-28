# Все файлы

Всё, что хранит PalDefender, лежит в папке `PalDefender`: в Windows — в `Pal/Binaries/Win64`, в Linux — в `Pal/Binaries/Linux`.

| Файл или папка | Что внутри |
| --- | --- |
| `Config.json` | [Настройки](settings.md) |
| `AdminClient.json` | [Роли](roles.md), админы, приглашения и ключ сервера. Никому его не передавайте. |
| `AdminClientOwnerPassword.txt` | Одноразовый пароль для первого владельца, пока он не использован |
| `Banlist.json` | [Баны](moderation.md#bans) |
| `WhiteList.json` | [Белый список](moderation.md#whitelist) |
| `Moderation.json` | Сохранённые причины, заметки и предупреждения |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Жалобы, чат персонала и подарки для игроков не в сети |
| `Players.json` | Все игроки, которые когда-либо заходили, с именами, IP-адресами и временем в игре. Без `savePlayerIPs` адреса не сохраняются. |
| `Zones.json`, `PlayerRules.json` | [Зоны и правила для игроков](zones-and-rules.md) |
| `Events.json` | [События](events.md) |
| `Kits.json` | [Наборы](../client/creative.md#kits) |
| `Undo.json` | Что админы выдали и удалили за последнее время |
| `History.db` | [История](logs-and-discord.md#history) |
| `StoredBases/` | [Сохранённые базы](bases.md) |
| `DeletedBases/` | Что было в каждой уничтоженной базе, для чтения |
| `Pals/Templates/` | [Шаблоны Палов](pal-templates.md) |
| `Pals/Summons/` | [Призывы](summons.md) |
| `Pals/ImportRules/` | [Правила импорта](import-rules.md) |
| `Pals/Deleted/` | Копия каждого Пала, которого удалил админ |
| `RESTAPI/` | Настройки и токены [REST API](../api/index.md) |
| `Logs/` | [Файлы логов](logs-and-discord.md#logs) |
| `Crashes/` | Отчёт о каждом [падении](logs-and-discord.md#crashes) |

## Правка вручную {#editing}

- После изменений в `Config.json`, `WhiteList.json` или `Banlist.json` напишите `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` и `Moderation.json` перечитываются сами.
- Если в файле ошибка, PalDefender пишет об этом в лог, оставляет прежние данные и не перезаписывает ваш файл.

## Резервные копии {#backups}

Время от времени копируйте всю папку, лучше когда сервер выключен. Она относится к миру этого сервера: сохранённые базы, подарки и отмена не работают в другом мире, кроме [копий баз](bases.md#copy).
