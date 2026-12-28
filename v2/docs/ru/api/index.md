# REST API

С REST API ваши собственные программы могут делать всё, что умеет окно: сайт показывает, кто в сети, бот Discord банит, магазин выдаёт предметы.

## Как включить {#start}

1. Откройте `PalDefender/RESTAPI/RESTConfig.json` и установите `"Enabled"` в `true`.
2. Создайте токен, см. ниже.
3. Перезапустите сервер. В логе появится `Running PalDefender RESTAPI on port 17993`.

| Поле | По умолчанию | Что делает |
| --- | --- | --- |
| `Enabled` | `false` | Включает API. |
| `Address` | `0.0.0.0` | Откуда доступен API. `127.0.0.1` — только с самой машины. |
| `Port` | `17993` | Порт |
| `LogConsole` | `false` | Показывает запросы в консоли. |
| `DefaultPermissions` | нет | Что можно запросу без токена. Лучше оставить пустым. |
| `Cors` | все | Каким сайтам можно обращаться к API из браузера |

!!! danger "Не открывайте порт в интернет"
    API не шифруется. Если ваша программа работает на той же машине, установите `Address` в `127.0.0.1`. Если нужен доступ извне, поставьте перед ним обратный прокси с HTTPS, например Caddy или nginx.

## Токены {#tokens}

Каждый файл в `PalDefender/RESTAPI/Tokens` — это токен, кроме `TokenExample.json`. Скопируйте его, дайте копии другое имя и измените её:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Создайте отдельный токен для каждой программы. Его имя видно в истории, поэтому понятно, какая из них что сделала. `/reloadcfg` перечитывает токены.

## Разрешения {#permissions}

Разрешение для адреса — это `REST.` и две его части: `players/give-item` требует `REST.Players.GiveItem`, а `guilds/set-rank` — `REST.Guilds.SetRank`. `REST.Players.*` разрешает целую группу, а `REST.*` — всё.

У этих адресов разрешение называется иначе:

| Адрес | Разрешение |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` и вид сообщения, например `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Для настроек, которые может менять только владелец, токену нужно ещё и `REST.OwnerSettings`. Для события нужны разрешения каждого его шага.

## Запрос {#request}

Все адреса начинаются с `/v1/pdapi/`. Отправляйте токен с каждым запросом:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Чтение** — это `GET`, поля указываются в адресе: `?Player=steam_76561190000000000&Part=Items`. [Все адреса для чтения](reading.md)
- **Действие** — это `POST`, поля передаются как JSON. [Все адреса для действий](actions.md)

## Ответ {#answer}

Если всё получилось:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Если не получилось:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Пусть ваша программа смотрит на `Code`. `Message` предназначено для людей и написано на языке сервера.

| Статус | Что это значит |
| --- | --- |
| `400` | В запросе ошибка, или его не удалось выполнить. В `Message` сказано, в чём дело. |
| `401` | Токен неизвестен. |
| `403` | У токена нет разрешения. `Message` называет его. |
| `404` | Такого адреса нет. |

`SERVER_STARTING` значит, что мир ещё не готов. `REQUEST_TIMEOUT` сообщает, отменён ли запрос или ещё может быть выполнен.
