# การอ่าน

ที่อยู่เหล่านี้ใช้อ่านอย่างเดียว ใช้ `GET` และใส่ฟิลด์ไว้ในที่อยู่: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` คือ UserId, PlayerUId หรือชื่อของคนที่ออนไลน์อยู่

## ผู้เล่น {#players}

| ที่อยู่ | ฟิลด์ | สิ่งที่ตอบกลับ |
| --- | --- | --- |
| `players/list` | | ผู้เล่นทุกคนที่เคยพบ |
| `players/find` | `Text`, `Key`, `Limit` | ผู้เล่นในประวัติ |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | โปรไฟล์ แม้ผู้เล่นออฟไลน์ `Part` คือ `Overview`, `Items`, `Pals`, `Bases` หรือ `Statistics` |
| `players/inventory` | `Player` | ไอเทมของผู้เล่นที่ออนไลน์ |
| `players/pals` | `Player` | พาลของผู้เล่น |
| `players/technologies` | `Player` | เทคโนโลยีของผู้เล่น |
| `players/progression` | `Player` | เลเวล แต้ม และหุ่นจำลอง |
| `players/notes` | `Player` | บันทึกและคำเตือน |
| `bans/overview`, `bans/list` | | การแบนและเหตุผลที่บันทึกไว้ หรือเฉพาะการแบน |
| `gifts/list` | | ของขวัญที่รออยู่ |
| `reports/list` | | รายงาน |

## โลก {#world}

| ที่อยู่ | ฟิลด์ | สิ่งที่ตอบกลับ |
| --- | --- | --- |
| `map/overview` | `Offline` | ผู้เล่นและฐานพร้อมตำแหน่ง |
| `map/buildings` | `Base` หรือ `Near` (`x,y`) กับ `Radius` | สิ่งก่อสร้าง |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | ผู้เล่นไปที่ไหนมาบ้าง |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | ผู้เล่นเคยอยู่ที่ไหน หรือมีบางอย่างเกิดขึ้นที่ไหน |
| `zones/list`, `rules/list` | | โซนและกฎสำหรับผู้เล่น |
| `oilrigs/list` | | สิ่งที่ถูกทำลายบนแท่นขุดเจาะน้ำมัน |
| `guilds/list` | | กิลด์พร้อมสมาชิกและฐาน |
| `guilds/details` | `Guild` | ทุกอย่างเกี่ยวกับกิลด์หนึ่ง |
| `guilds/storage` | `Guild`, `Container` | ที่เก็บของของกิลด์ หรือสิ่งที่อยู่ในที่เก็บของหนึ่ง `GuildChest` คือหีบกิลด์ |
| `items/owners` | `Item` | ใครมีไอเทมหนึ่ง ๆ: ผู้เล่นที่ออนไลน์และที่เก็บของ |
| `items/offline-owners` | `Item` | แบบเดียวกันสำหรับผู้เล่นที่ออฟไลน์ |
| `bases/inactive` | `Days` | ฐานที่ไม่มีใครใช้มานานเท่านั้น |
| `bases/cleanup` | | ความคืบหน้าของการลบฐานที่ไม่ใช้งาน |
| `bases/stored` | | ฐานที่บันทึกไว้ |

## ประวัติและแชต {#history}

| ที่อยู่ | ฟิลด์ | สิ่งที่ตอบกลับ |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | สิ่งที่เกิดขึ้น ใหม่สุดอยู่ก่อน |
| `history/suspects` | | ใครถูกจับได้ว่าโกง |
| `messages/chat` | `Before`, `Limit` | แชตรวม |
| `staff-chat/read` | | แชตทีมงาน |
| `undo/list` | | สิ่งที่เลิกทำได้ |

`Kinds` คือค่าเหล่านี้หนึ่งค่าหรือมากกว่า คั่นด้วยจุลภาค: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`

เวลาเป็นวินาทีนับจากปี 1970

## เซิร์ฟเวอร์ {#server}

| ที่อยู่ | ฟิลด์ | สิ่งที่ตอบกลับ |
| --- | --- | --- |
| `server/status` | | ผู้เล่น อัตราเฟรม วันและเวลา ระยะเวลาที่เปิดมา และเวอร์ชัน |
| `server/version` | | เวอร์ชันของ PalDefender |
| `server/catalog` | | id และชื่อของไอเทม, พาล, NPC และหุ่นจำลองทั้งหมด |
| `creative/list` | | ชุดของและการอัญเชิญ |
| `events/list` | | อีเวนต์ และเวลาที่แต่ละรายการจะเริ่มครั้งถัดไป |
| `admins/list` | | แอดมิน บทบาท และคำเชิญที่ยังเปิดอยู่ |
| `settings/list` | | การตั้งค่า สำหรับเว็บฮุกจะบอกเพียงว่าตั้งไว้หรือไม่ |
| `whitelist/list` | | ไวต์ลิสต์ |
