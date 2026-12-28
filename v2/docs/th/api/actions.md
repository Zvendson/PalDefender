# การกระทำ

ที่อยู่เหล่านี้ใช้สั่งให้ทำบางอย่าง ใช้ `POST` และส่งฟิลด์เป็น JSON ฟิลด์ในวงเล็บเหลี่ยมจะเว้นไว้ก็ได้

- `Player` คือ UserId, PlayerUId หรือชื่อของคนที่ออนไลน์อยู่
- การกระทำต่อผู้เล่นส่วนใหญ่รับ `Players` แทน `Player` ได้ โดยเป็นรายการไม่เกิน 100 คน หรือ `"Online"` สำหรับทุกคนที่ออนไลน์ คำตอบจะมีหนึ่งบรรทัดต่อหนึ่งคนใน `Results`
- `By` คือผู้เล่นออนไลน์ที่ใช้ตำแหน่งของเขาเป็นจุดที่จะทำ สำหรับการกระทำที่ต้องมีตำแหน่ง
- `"WhenTheyJoin": true` เปลี่ยนสิ่งที่คุณให้เป็นของขวัญสำหรับผู้เล่นที่ออฟไลน์

## การให้และการเอาคืน {#give}

| ที่อยู่ | ฟิลด์ |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (ไข่), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (รายชื่อไฟล์) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (ค่าติดลบคือเอาออก) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount` ตามที่แสดงในโปรไฟล์ |
| `players/delete-items` | `Player`, `Slots`: รายการแบบเดียวกัน ไม่เกิน 200 รายการ |
| `players/delete-pal` | `Player`, `Pal` (id ของมันในโปรไฟล์) |
| `undo/apply` | `Undo` (หมายเลขของรายการ) |
| `gifts/cancel` | `Gift` (หมายเลขของขวัญ) |

`NewPal` ต้องมีแค่ `Species` และยังรับ `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` และ `Nickname` ได้ด้วย

## การดูแลผู้เล่น {#moderation}

| ที่อยู่ | ฟิลด์ |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (ถ้าไม่ใส่คือถาวร) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` สำหรับการเพิ่ม |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` สำหรับการเพิ่ม |
| `bans/lift` | `UserId` หรือ `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (หมายเลขของบันทึก) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (หมายเลขของรายงาน) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: UserId, IP address หรือรูปแบบ |
| `whitelist/switch` | `On` |

`Cause` คือ `Attack`, `Fall`, `Poison`, `Burn`, `Drown` หรือ `Temperature`

## ข้อความ {#messages}

| ที่อยู่ | ฟิลด์ |
| --- | --- |
| `messages/broadcast` | `Text`: ข้อความหนึ่งบรรทัดในแชตถึงทุกคน |
| `messages/alert` | `Text`: ประกาศขนาดใหญ่ถึงทุกคน |
| `messages/send` | `Player`, `Text`, `[AsNotice]` หรือ `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` คือ `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` หรือ `PlayerAlert`

![การแจ้งเตือนในเกม](../../assets/server/alert.webp)

## การวาร์ป {#teleport}

| ที่อยู่ | ฟิลด์ |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` หรือ `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (เฉพาะเมื่อสังเกตการณ์), `By` |

## การเสก {#spawn}

| ที่อยู่ | ฟิลด์ |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn` และ `By` เว้นแต่ `Spawn` มี `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn` และ `By` เว้นแต่ `Spawn` มี `Where` |
| `creative/summon` | `Summon` (ไฟล์) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` รับ `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` และ `BossName`

## กิลด์และฐาน {#guilds}

| ที่อยู่ | ฟิลด์ |
| --- | --- |
| `guilds/create` | `Player` (หัวหน้ากิลด์), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (ระยะรอบฐานเป็นเมตร ไม่เกิน 500) |
| `bases/put-back` | `Stored` (`Id` ของฐาน), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` หรือ `By`, `[Turn]` (องศา), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (ไม่เกิน 200 id), `Days` |
| `bases/stop-cleanup` | |

## เซิร์ฟเวอร์ {#server}

| ที่อยู่ | ฟิลด์ |
| --- | --- |
| `zones/save`, `rules/save` | [โซนหรือกฎ](../server/zones-and-rules.md) ถ้าไม่มีหมายเลขจะเป็นรายการใหม่ |
| `zones/delete`, `zones/switch` | `Zone`, `On` สำหรับเปิดหรือปิด |
| `rules/delete`, `rules/switch` | `Rule`, `On` สำหรับเปิดหรือปิด |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` เมื่อต้องการแก้ไขอีเวนต์เดิม |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: รายการของ `Key`, `Now` และ `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
