# การย้ายจากเวอร์ชัน 1

ที่อยู่ของเวอร์ชัน 1 ไม่มีแล้ว สิ่งที่เคยอยู่ในที่อยู่ เช่น id ของผู้เล่น ตอนนี้เป็นฟิลด์ของคำขอ

| เวอร์ชัน 1 | เวอร์ชัน 2 |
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

## สิ่งที่ต้องเปลี่ยน {#change}

1. **ที่อยู่** ตามตารางด้านบน
2. **ผู้เล่น**: ส่ง `Player` เป็นฟิลด์
3. **สิ่งที่คุณให้**: ใช้ `Item` แทน `ItemID` และใช้ `Species` แทน `PalID` ดู [การกระทำ](actions.md)
4. **สิทธิ์ของโทเค็น**: ที่อยู่ส่วนใหญ่มีสิทธิ์ใหม่ ดู [สิทธิ์](index.md#permissions)

เมื่อก่อน การให้ไอเทมมีหน้าตาแบบนี้:

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

ตอนนี้มีหน้าตาแบบนี้:

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "ตรวจสอบโทเค็นที่มี REST.*"
    โทเค็นเหล่านี้ใช้ที่อยู่ใหม่ได้ทั้งหมดด้วย เช่น ที่อยู่สำหรับบทบาท การตั้งค่า และฐานที่บันทึกไว้
