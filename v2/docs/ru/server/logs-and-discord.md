# Логи, история и Discord

## Файлы логов {#logs}

PalDefender пишет в `PalDefender/Logs`. Что именно, определяют [настройки](settings.md#logs), которые начинаются с `log`. Удары по призванным Палам записываются в `Logs/SummonDamage`.

## История {#history}

История хранит действия игроков: входы, чат, команды, поимки, создание предметов, строительство, смерти, сделки, а также действия админов. Читайте её на странице *История* в окне. Она лежит в `PalDefender/History.db`, это база данных SQLite.

![История одного игрока](../../assets/client/history.png)

| Настройка | Что делает |
| --- | --- |
| `keepHistory` | Ведёт историю. |
| `keepHistoryDays` | Сколько дней хранить. `0` — всегда. |
| `recordPositions` | Сохраняет ещё и то, где были игроки, для следов и тепловой карты. |
| `keepPositionsDays` | Сколько дней хранить эти данные. 32 игрока, которые весь день в движении, занимают около 6 МБ в день. |

Пароли вырезаются из команд перед записью.

## Discord {#discord}

PalDefender может писать в каналы вашего Discord.

1. В Discord откройте настройки канала, затем *Integrations* («Интеграции») и *Webhooks* («Вебхуки») и создайте новый вебхук.
2. Скопируйте его адрес.
3. Вставьте его в `PalWebhooks` в `Config.json` или в окне в разделе *Настройки сервера > Вебхуки Discord*.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Вебхук | Что ему нужно |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` или `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[Остальным](settings.md#webhooks) больше ничего не нужно. Ничего не приходит? Почему Discord отклонил сообщение, сказано в логе.

!!! warning "Берегите адрес как пароль"
    Любой, у кого он есть, может писать в ваш канал. Окно никогда не показывает адрес, только задан ли он.

## Когда сервер падает {#crashes}

PalDefender создаёт в `PalDefender/Crashes` папку с файлом `Report.txt`: что упало, версии, загруженные моды и последние строки лога. Id игроков, IP-адреса и пароли туда не попадают.

Чтобы получить помощь, отправьте `Report.txt` в [Discord](https://discord.gg/bdTxPbwSEW) или на [GitHub](https://github.com/Zvendson/PalDefender/issues). `Dump.dmp` — это часть памяти сервера. Отправляйте его только тем, кому доверяете.
