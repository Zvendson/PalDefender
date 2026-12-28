# Chuyển từ phiên bản 1

Các địa chỉ của phiên bản 1 không còn nữa. Những gì từng nằm trong địa chỉ, như id của người chơi, giờ là một trường của yêu cầu.

| Phiên bản 1 | Phiên bản 2 |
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

## Cần thay đổi những gì {#change}

1. **Địa chỉ**, theo bảng ở trên.
2. **Người chơi**: gửi `Player` dưới dạng một trường.
3. **Thứ bạn tặng**: `Item` thay cho `ItemID`, `Species` thay cho `PalID`. Xem [hành động](actions.md).
4. **Quyền của token**: hầu hết địa chỉ có quyền mới, xem [quyền](index.md#permissions).

Trước đây, tặng một vật phẩm trông như thế này:

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

Bây giờ trông như thế này:

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "Kiểm tra các token có REST.*"
    Chúng cũng được dùng mọi địa chỉ mới, chẳng hạn các địa chỉ cho vai trò, cài đặt và căn cứ đã lưu.
