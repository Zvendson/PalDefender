# REST API

ด้วย REST API โปรแกรมของคุณเองทำได้ทุกอย่างที่หน้าต่างทำได้ เช่น เว็บไซต์ที่แสดงว่าใครออนไลน์ บอต Discord ที่ใช้แบน หรือร้านค้าที่ให้ไอเทม

## เปิดใช้งาน {#start}

1. เปิดไฟล์ `PalDefender/RESTAPI/RESTConfig.json` แล้วตั้ง `"Enabled"` เป็น `true`
2. สร้างโทเค็น ดูด้านล่าง
3. รีสตาร์ตเซิร์ฟเวอร์ ในล็อกจะมีข้อความ `Running PalDefender RESTAPI on port 17993`

| ฟิลด์ | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `Enabled` | `false` | เปิดใช้งาน API |
| `Address` | `0.0.0.0` | เข้าถึง API ได้จากที่ใด `127.0.0.1` คือเฉพาะจากเครื่องนั้นเอง |
| `Port` | `17993` | พอร์ต |
| `LogConsole` | `false` | แสดงคำขอในคอนโซล |
| `DefaultPermissions` | ไม่มี | สิ่งที่คำขอซึ่งไม่มีโทเค็นทำได้ ทางที่ดีควรเว้นว่างไว้ |
| `Cors` | ทั้งหมด | เว็บไซต์ใดใช้ API จากเบราว์เซอร์ได้ |

!!! danger "อย่าเปิดพอร์ตนี้สู่อินเทอร์เน็ต"
    API ไม่ได้เข้ารหัส ถ้าโปรแกรมของคุณทำงานบนเครื่องเดียวกัน ให้ตั้ง `Address` เป็น `127.0.0.1` ถ้าต้องใช้จากภายนอก ให้วาง reverse proxy ที่มี HTTPS ไว้ข้างหน้า เช่น Caddy หรือ nginx

## โทเค็น {#tokens}

ทุกไฟล์ใน `PalDefender/RESTAPI/Tokens` คือโทเค็นหนึ่งตัว ยกเว้น `TokenExample.json` ให้คัดลอกไฟล์นั้น ตั้งชื่อใหม่ให้สำเนา แล้วแก้ไข:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

สร้างโทเค็นแยกให้แต่ละโปรแกรม ชื่อของโทเค็นจะอยู่ในประวัติ คุณจึงเห็นได้ว่าโปรแกรมไหนทำอะไร `/reloadcfg` จะอ่านโทเค็นใหม่

## สิทธิ์ {#permissions}

สิทธิ์ของที่อยู่หนึ่ง ๆ คือ `REST.` ตามด้วยสองส่วนของที่อยู่นั้น เช่น `players/give-item` ต้องมี `REST.Players.GiveItem` และ `guilds/set-rank` ต้องมี `REST.Guilds.SetRank` ส่วน `REST.Players.*` อนุญาตทั้งกลุ่ม และ `REST.*` อนุญาตทุกอย่าง

รายการเหล่านี้ใช้ชื่ออื่น:

| ที่อยู่ | สิทธิ์ |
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
| `messages/send-as` | `REST.Messages.Send.` ตามด้วยชนิด เช่น `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

สำหรับการตั้งค่าที่เฉพาะเจ้าของเปลี่ยนได้ โทเค็นต้องมี `REST.OwnerSettings` ด้วย สำหรับอีเวนต์ โทเค็นต้องมีสิทธิ์ของแต่ละขั้นตอน

## คำขอ {#request}

ที่อยู่ทั้งหมดอยู่ภายใต้ `/v1/pdapi/` ให้ส่งโทเค็นไปกับทุกคำขอ:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **การอ่าน** ใช้ `GET` โดยใส่ฟิลด์ไว้ในที่อยู่: `?Player=steam_76561190000000000&Part=Items` [ที่อยู่ทั้งหมดสำหรับการอ่าน](reading.md)
- **การสั่งให้ทำบางอย่าง** ใช้ `POST` โดยส่งฟิลด์เป็น JSON [ที่อยู่ทั้งหมดสำหรับการกระทำ](actions.md)

## คำตอบ {#answer}

เมื่อสำเร็จ:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

เมื่อไม่สำเร็จ:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

ให้โปรแกรมของคุณดูที่ `Code` ส่วน `Message` มีไว้ให้คนอ่าน และเป็นภาษาของเซิร์ฟเวอร์

| สถานะ | ความหมาย |
| --- | --- |
| `400` | มีบางอย่างในคำขอผิด หรือทำไม่ได้ `Message` จะบอกว่าอะไร |
| `401` | ไม่รู้จักโทเค็นนี้ |
| `403` | โทเค็นไม่มีสิทธิ์นี้ `Message` จะบอกชื่อสิทธิ์ |
| `404` | ไม่มีที่อยู่นี้ |

`SERVER_STARTING` หมายความว่าโลกยังไม่พร้อม `REQUEST_TIMEOUT` จะบอกว่าคำขอถูกยกเลิกแล้ว หรืออาจยังถูกทำต่อ
