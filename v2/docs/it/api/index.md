# REST API

Con la REST API i tuoi programmi possono fare tutto quello che fa la finestra: un sito che mostra chi è online, un bot di Discord che banna, un negozio che dà oggetti.

## Attivarla {#start}

1. Apri `PalDefender/RESTAPI/RESTConfig.json` e imposta `"Enabled"` su `true`.
2. Crea un token, vedi sotto.
3. Riavvia il server. Il log riporta `Running PalDefender RESTAPI on port 17993`.

| Campo | Predefinito | Cosa fa |
| --- | --- | --- |
| `Enabled` | `false` | Attiva l'API. |
| `Address` | `0.0.0.0` | Da dove è raggiungibile. `127.0.0.1` è solo la macchina stessa. |
| `Port` | `17993` | La porta |
| `LogConsole` | `false` | Mostra le richieste nella console. |
| `DefaultPermissions` | nessuno | Cosa può fare una richiesta senza token. Meglio lasciarlo vuoto. |
| `Cors` | tutti | Quali siti web possono usare l'API da un browser |

!!! danger "Non aprire la porta verso internet"
    L'API non è cifrata. Imposta `Address` su `127.0.0.1` se il tuo programma gira sulla stessa macchina. Se ti serve dall'esterno, mettile davanti un reverse proxy con HTTPS, come Caddy o nginx.

## Token {#tokens}

Ogni file in `PalDefender/RESTAPI/Tokens` è un token, tranne `TokenExample.json`. Copialo, dai alla copia un altro nome e modificala:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Crea un token per ogni programma. Il suo nome compare nella cronologia, così vedi quale programma ha fatto cosa. `/reloadcfg` rilegge i token.

## Permessi {#permissions}

Il permesso di un indirizzo è `REST.` più le sue due parti: `players/give-item` richiede `REST.Players.GiveItem`, e `guilds/set-rank` richiede `REST.Guilds.SetRank`. `REST.Players.*` consente un intero gruppo, e `REST.*` consente tutto.

Questi hanno un altro nome:

| Indirizzo | Permesso |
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
| `messages/send-as` | `REST.Messages.Send.` più il tipo, come `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Per le impostazioni che solo il proprietario può cambiare, un token ha bisogno anche di `REST.OwnerSettings`. Per un evento gli serve il permesso di ogni passaggio.

## Una richiesta {#request}

Tutti gli indirizzi si trovano sotto `/v1/pdapi/`. Invia il token con ogni richiesta:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Leggere** è `GET`, con i campi nell'indirizzo: `?Player=steam_76561190000000000&Part=Items`. [Tutti gli indirizzi per leggere](reading.md)
- **Fare qualcosa** è `POST`, con i campi come JSON. [Tutti gli indirizzi per le azioni](actions.md)

## La risposta {#answer}

Se ha funzionato:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Se non ha funzionato:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Fai controllare al tuo programma `Code`. `Message` è per le persone, ed è nella lingua del server.

| Stato | Cosa significa |
| --- | --- |
| `400` | Qualcosa nella richiesta è sbagliato, oppure non è stato possibile eseguirla. `Message` dice cosa. |
| `401` | Il token è sconosciuto. |
| `403` | Il token non ha il permesso. `Message` ne dice il nome. |
| `404` | Questo indirizzo non esiste. |

`SERVER_STARTING` significa che il mondo non è ancora pronto. `REQUEST_TIMEOUT` dice se la richiesta è stata abbandonata o se può ancora essere eseguita.
