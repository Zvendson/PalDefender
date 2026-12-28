# Log, cronologia e Discord

## File di log {#logs}

PalDefender scrive in `PalDefender/Logs`. Le [impostazioni](settings.md#logs) che iniziano con `log` stabiliscono cosa. I colpi ai Pal evocati finiscono in `Logs/SummonDamage`.

## La cronologia {#history}

La cronologia conserva ciò che hanno fatto i giocatori: ingressi, chat, comandi, catture, fabbricazione, costruzione, morti, scambi e ciò che hanno fatto gli admin. Leggila nella pagina *Cronologia* della finestra. Si trova in `PalDefender/History.db`, un database SQLite.

![La cronologia di un giocatore](../../assets/client/history.png)

| Impostazione | Cosa fa |
| --- | --- |
| `keepHistory` | Conserva la cronologia. |
| `keepHistoryDays` | Per quanti giorni. `0` è per sempre. |
| `recordPositions` | Conserva anche dove sono stati i giocatori, per i percorsi e la mappa di calore. |
| `keepPositionsDays` | Per quanti giorni conservarlo. 32 giocatori in movimento tutto il giorno occupano circa 6 MB al giorno. |

Le password vengono tolte dai comandi prima che siano scritti.

## Discord {#discord}

PalDefender può scrivere nei canali del tuo Discord.

1. In Discord, apri le impostazioni del canale, poi *Integrations* («Integrazioni») e *Webhooks* («Webhook»), e creane uno nuovo.
2. Copia il suo indirizzo.
3. Inseriscilo in `PalWebhooks` in `Config.json`, oppure in *Impostazioni del server > Webhook di Discord* nella finestra.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Cosa gli serve |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` o `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

Agli [altri](settings.md#webhooks) non serve altro. Non arriva nulla? Il log dice perché Discord ha rifiutato un messaggio.

!!! warning "Tratta l'indirizzo come una password"
    Chi lo possiede può scrivere nel tuo canale. La finestra non lo mostra mai, dice solo se è impostato.

## Quando il server va in crash {#crashes}

PalDefender crea in `PalDefender/Crashes` una cartella con un `Report.txt`: cosa è andato in crash, le versioni, le mod caricate e le ultime righe del log. Id dei giocatori, indirizzi IP e password vengono omessi.

Per ricevere aiuto, invia `Report.txt` su [Discord](https://discord.gg/bdTxPbwSEW) o [GitHub](https://github.com/Ultimeit/PalDefender/issues). `Dump.dmp` è una parte della memoria del server. Invialo solo a persone di cui ti fidi.
