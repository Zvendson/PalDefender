# Passare dalla versione 1

Gli indirizzi della versione 1 non esistono più. Ciò che stava nell'indirizzo, come l'id di un giocatore, ora è un campo della richiesta.

| Versione 1 | Versione 2 |
| --- | --- |
| `players` | `players/list` |
| `player/<id>` | `players/profile` |
| `pals/<id>` | `players/pals` |
| `items/<id>` | `players/inventory` |
| `techs/<id>` | `players/technologies` |
| `progression/<id>` | `players/progression` |
| `version` | `server/version` |
| `guilds` | `guilds/list` |
| `guild/<id>` | `guilds/details` |
| `banlist` | `bans/list` |
| `give/items/<id>` | `players/give-items` |
| `give/pals/<id>` | `players/give-pal` |
| `give/paltemplate/<id>` | `players/give-pal-templates` |
| `give/paleggs/<id>` | `players/give-egg` |
| `give/progression/<id>` | `players/give-exp` |
| `summon/pal` | `creative/spawn-pal` |
| `summon/npc` | `creative/spawn-npc` |
| `learntech/<id>` | `players/learn-technology` |
| `forgettech/<id>` | `players/forget-technology` |
| `deletebase/<id>` | `map/destroy-base` |
| `ban/<id>` | `bans/add` |
| `unban/<id>` | `bans/remove` |
| `banip/<id>` | `bans/add-ip` |
| `unbanip/<id>` | `bans/remove-ip` |
| `kick/<id>` | `players/kick` |
| `SendPlayerMessage` | `messages/send-as` |
| `Broadcast` | `messages/broadcast` |
| `Alert` | `messages/alert` |
| `ReloadConfig` | `server/reload-config` |

## Cosa cambiare {#change}

1. **L'indirizzo**, secondo la tabella qui sopra.
2. **Il giocatore**: invia `Player` come campo.
3. **Ciò che dai**: `Item` invece di `ItemID`, `Species` invece di `PalID`. Vedi [azioni](actions.md).
4. **I permessi del token**: la maggior parte degli indirizzi ne ha uno nuovo, vedi [permessi](index.md#permissions).

Prima, dare un oggetto si faceva così:

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

Ora si fa così:

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "Controlla i token con REST.*"
    Possono usare anche tutti gli indirizzi nuovi, come quelli per i ruoli, le impostazioni e le basi salvate.
