# Sürüm 1'den geçiş

Sürüm 1'in adresleri artık yok. Eskiden adresin içinde yer alan bilgiler, örneğin oyuncunun kimliği, artık isteğin bir alanıdır.

| Sürüm 1 | Sürüm 2 |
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

## Değiştirmeniz gerekenler {#change}

1. **Adres**: yukarıdaki tabloya göre.
2. **Oyuncu**: `Player` değerini alan olarak gönderin.
3. **Verdiğiniz şey**: `ItemID` yerine `Item`, `PalID` yerine `Species`. [Eylemler](actions.md) sayfasına bakın.
4. **Jetonun izinleri**: çoğu adresin izni yenilendi, [izinler](index.md#permissions) bölümüne bakın.

Eskiden eşya vermek şöyleydi:

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

Şimdi ise şöyle:

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "REST.* içeren jetonları gözden geçirin"
    Bu jetonlar roller, ayarlar ve kayıtlı üsler gibi tüm yeni adresleri de kullanabilir.
