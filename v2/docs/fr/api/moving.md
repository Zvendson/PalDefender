# Passer de la version 1 à la version 2

Les adresses de la version 1 n'existent plus. Ce qui figurait dans l'adresse, comme l'identifiant d'un joueur, est maintenant un champ de la requête.

| Version 1 | Version 2 |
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

## Ce qu'il faut changer {#change}

1. **L'adresse**, d'après le tableau ci-dessus.
2. **Le joueur** : envoyez `Player` comme champ.
3. **Ce que vous donnez** : `Item` au lieu de `ItemID`, `Species` au lieu de `PalID`. Voir les [actions](actions.md).
4. **Les permissions du jeton** : la plupart des adresses en ont une nouvelle, voir les [permissions](index.md#permissions).

Avant, donner un objet se faisait ainsi :

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

Maintenant, cela se fait ainsi :

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "Vérifiez les jetons avec REST.*"
    Ils peuvent aussi utiliser toutes les nouvelles adresses, comme celles des rôles, des paramètres et des bases sauvegardées.
