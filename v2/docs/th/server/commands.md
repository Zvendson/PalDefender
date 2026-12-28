# คำสั่ง

พิมพ์คำสั่งในแชตของเกม หรือส่งผ่าน [RCON](rcon.md) โดยไม่ต้องมีเครื่องหมายทับ

- `<this>` ต้องใส่ ส่วน `[this]` จะเว้นไว้ก็ได้
- **ผู้เล่น** หมายถึง UserId เช่น `steam_76561190000000000` หรือ `gdk_2535400000000000` หรือ PlayerUId คำสั่ง `/iwantplayerlist` แสดงค่าเหล่านี้ในรายชื่อผู้เล่นของเกม และดูได้จากโปรไฟล์ในหน้าต่างเช่นกัน
- **RCON** บอกว่าใช้คำสั่งผ่าน RCON ได้ด้วยหรือไม่ RCON ไม่มีตัวละครในเกม จึงต้องระบุตำแหน่งหรือผู้เล่นเสมอ
- **สิทธิ์** คือสิ่งที่ [บทบาท](roles.md) ต้องมีเพื่อใช้คำสั่งนั้น

!!! tip "หา id ได้จากที่ไหน"
    [paldeck.cc](https://paldeck.cc/) มีรายการ id ของ [ไอเทม](https://paldeck.cc/items), [พาล](https://paldeck.cc/pals), [เทคโนโลยี](https://paldeck.cc/technology), [สิ่งก่อสร้าง](https://paldeck.cc/buildings), [สกิลติดตัว](https://paldeck.cc/passives) และ [สกิล](https://paldeck.cc/skills) ส่วนในหน้าต่าง คุณเลือกทุกอย่างจากชื่อได้เลย

![คำตอบของ PalDefender ในแชต](../../assets/server/chat.png)

## สำหรับผู้เล่นทุกคน {#players}

| คำสั่ง | สิ่งที่ทำ |
| --- | --- |
| `/w <player> <message>`, `/whisper` | ส่งข้อความถึงผู้เล่นคนเดียวเท่านั้น ที่นี่ใช้ชื่อผู้เล่นได้ด้วย |
| `/r <message>`, `/reply` | ตอบคนล่าสุดที่ส่งข้อความถึงคุณ |
| `/report <player> <reason>` | รายงานผู้เล่นให้แอดมินทราบ |
| `/setlogin <password>` | สำหรับผู้เล่นที่มีบทบาท: ตั้งรหัสผ่าน |
| `/login <password>` | สำหรับผู้เล่นที่มีบทบาท: เข้าสู่ระบบ |
| `/adminlogin <password>` | เข้าสู่ระบบด้วยรหัสผ่านแอดมินของเซิร์ฟเวอร์ เหมือน `/AdminPassword` |

## การดูแลผู้เล่น {#moderation}

| คำสั่ง | สิ่งที่ทำ | RCON | สิทธิ์ |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | เตะผู้เล่น | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | แบนผู้เล่นถาวร | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | แบนตามระยะเวลา เช่น `30m`, `12h`, `7d` หรือ `2w` | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | แบน IP address ของผู้เล่นที่ออนไลน์อยู่ | ✓ | `Players.Ban` |
| `/banip <address>` | แบน IP address | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | ยกเลิกการแบน | ✓ | `Players.Unban` |
| `/unbanip <address>` | ยกเลิกการแบน IP address | ✓ | `Players.Unban` |
| `/getip <player>` | แสดง IP address ของผู้เล่น | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | เพิ่มผู้เล่นลงในไวต์ลิสต์ | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | นำผู้เล่นออกจากไวต์ลิสต์ | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | แสดงไวต์ลิสต์ | ✓ | `Whitelist.View` |
| `/spectate` | เปิดโหมดผู้ชมของเกม | | `Commands.UseOthers` |
| `/imcheater` | ทดลองกับตัวเองว่าจะเกิดอะไรขึ้นกับคนโกง | | `Commands.UseOthers` |

## ผู้เล่น {#characters}

| คำสั่ง | สิ่งที่ทำ | RCON | สิทธิ์ |
| --- | --- | :-: | --- |
| `/tp …` | วาร์ป ดู [ด้านล่าง](#tp) | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | แสดงตำแหน่งของคุณหรือของผู้เล่น | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | ลดพลังชีวิต: เป็นแต้ม เช่น `50` หรือเป็นสัดส่วน เช่น `25%` | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | ฆ่าผู้เล่น | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | ให้ค่าประสบการณ์ | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | ให้แต้มสถานะที่ยังไม่ได้ใช้ ตัวเลขติดลบคือเอาออก | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | ให้แต้มเทคโนโลยี | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | ให้แต้มเทคโนโลยีโบราณ | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | ปลดล็อกเทคโนโลยีหนึ่งอย่าง หรือ `all` เพื่อปลดล็อกทั้งหมด | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | เอาเทคโนโลยีหนึ่งอย่างออก หรือ `all` เพื่อเอาออกทั้งหมด | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | เปลี่ยนชื่อผู้เล่น | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | ตั้งผู้เล่นเป็นหัวหน้าของกิลด์ที่เขาอยู่ | ✓ | `Guilds.SetRank` |

คำสั่งเหล่านี้ทำแบบเดียวกันกับตัวคุณเองและไม่ต้องระบุผู้เล่น: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`

## ไอเทม {#items}

| คำสั่ง | สิ่งที่ทำ | RCON | สิทธิ์ |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | ให้ไอเทม | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | ให้ไอเทมหลายอย่าง เช่น `Wood:50 Stone:20` | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | ให้ไอเทมแก่ตัวเอง | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | ลบไอเทม `all` จะลบไอเทมนั้นทุกชิ้น | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | ลบไอเทมหลายอย่าง | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | ล้าง `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` หรือ `all` | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | ให้หุ่นจำลองตาม [ชนิด](#relics) | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | ให้หุ่นจำลองแก่ตัวเอง | | `Players.SetRelic` |

## พาล {#pals}

| คำสั่ง | สิ่งที่ทำ | RCON | สิทธิ์ |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | ให้พาล | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | ให้พาล แก่ตัวเอง | | `Players.GivePal` |
| `/givepal_j <player> <template>` | ให้พาลจาก [เทมเพลต](pal-templates.md) | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | ให้พาลจากเทมเพลตแก่ตัวเอง | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | ให้ [ไข่](#eggs) ที่มีพาลตัวนั้นอยู่ข้างใน | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | ให้ไข่แบบนั้นแก่ตัวเอง | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | ให้ไข่ที่มีพาลจากเทมเพลต | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | ให้ไข่แบบนั้นแก่ตัวเอง | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | ให้ Jetragon ที่แข็งแกร่งมากแก่ตัวเอง หรือ พาลที่ทำให้ตัวละครของคุณแข็งแกร่งขึ้น | | `Players.GivePal` |
| `/exportpals [player]` | บันทึกพาลทั้งหมดของผู้เล่นเป็นเทมเพลต | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | ลบพาล ดู [ด้านล่าง](#deletepals) | ✓ | `Players.DeletePal` |

## การเสก {#spawning}

| คำสั่ง | สิ่งที่ทำ | RCON | สิทธิ์ |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | เสกพาล ใกล้คุณหรือที่ตำแหน่งหนึ่ง | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | เหมือนกัน และนับว่าใครสร้างความเสียหายเท่าไร | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | เสกพาลจาก [เทมเพลต](pal-templates.md) | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | เหมือนกัน และนับความเสียหาย | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | เสก NPC | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | เริ่ม [การอัญเชิญ](summons.md) พร้อมรางวัล | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | รีเซ็ตแท่นขุดเจาะน้ำมัน ดู [ด้านล่าง](#resetoilrig) | | `Creative.ResetOilrig` |

## ฐาน {#bases}

| คำสั่ง | สิ่งที่ทำ | RCON | สิทธิ์ |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | บอกว่าฐานที่ใกล้ที่สุดเป็นของใคร | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | วาร์ปคุณไปที่ฐานนั้น | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | ทำลายฐานนั้น โดย PalDefender จะบันทึกไว้ก่อน | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [บันทึก](bases.md) ฐานที่ใกล้ที่สุด | ✓ | `Bases.Store` |
| `/storedbases` | แสดงฐานที่บันทึกไว้ล่าสุด 10 รายการ | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | กู้คืนฐานที่บันทึกไว้ | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | วางสำเนาตรงที่คุณยืนอยู่ ให้กิลด์ของคุณ | | `Bases.PlaceCopy` |
| `/findbases …` | ค้นหาฐานที่ไม่มีใครใช้ ดู [ด้านล่าง](#findbases) | ✓ | `Commands.UseOthers` |
| `/exportguilds` | เขียนข้อมูลกิลด์ทั้งหมดลงใน `PalDefender/guildexport.json` | ✓ | `Commands.UseOthers` |

## เซิร์ฟเวอร์ {#server}

| คำสั่ง | สิ่งที่ทำ | RCON | สิทธิ์ |
| --- | --- | :-: | --- |
| `/version` | แสดงเวอร์ชันของเกมและ PalDefender | ✓ | `Server.View` |
| `/reloadcfg` | อ่านการตั้งค่า ไวต์ลิสต์ และรายการแบนใหม่ | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | ส่งข้อความถึงทุกคนในแชต | ✓ | `Messages.Broadcast` |
| `/alert <message>` | แสดงประกาศขนาดใหญ่ให้ทุกคนเห็น | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | ส่งข้อความถึงผู้เล่นคนเดียว: `msg`, `log`, `ilog`, `vilog` หรือ `alert` | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | ตั้งเวลา: `0` ถึง `23`, `day` หรือ `night` | ✓ | `Commands.UseOthers` |
| `/togglepvp` | เปิดหรือปิด PvP จนกว่าเซิร์ฟเวอร์จะรีสตาร์ต | | `Commands.UseOthers` |
| `/setting …` | อ่านและเปลี่ยนการตั้งค่าของเกมที่กำลังทำงานอยู่ ดู [ด้านล่าง](#setting) | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | ตั้งผู้เล่นเป็นแอดมินของเกม หรือถอนสิทธิ์คืน สิทธิ์จะสิ้นสุดเมื่อเขาออกจากเกม | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | เพิ่มที่อยู่ลงใน `adminIPs` | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | แสดง id ของผู้เล่นทุกคนในเมนูของเกม | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | แสดงรายการ id ของเทคโนโลยีหรือสกิน | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | แสดงรายการคำสั่งสำหรับ RCON | เท่านั้น | |

![การแจ้งเตือน](../../assets/server/alert.webp)

## ตัวคุณเอง {#self}

| คำสั่ง | สิ่งที่ทำ | สิทธิ์ |
| --- | --- | --- |
| `/godmode [on or off]` | ไม่มีอะไรทำร้ายคุณได้ และคุณไม่ต้องกินอาหาร | `Cheats.GodMode` |
| `/admingun`, `/agun` | ให้ปืนที่ทำลายทุกอย่างที่ยิงโดน ปืนจะหายไปเมื่อคุณตายหรือออกจากเกม ถ้าย่อตัวขณะยิงหีบ ของในหีบจะถูกลบไปด้วย | `Commands.UseOthers` |
| `/bypass [on or off]` | ปิด [กฎของโซนและกฎสำหรับผู้เล่น](zones-and-rules.md#bypass) สำหรับคุณ | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | ยุติสิทธิ์แอดมินของคุณ | |

## เพิ่มเติมเกี่ยวกับบางคำสั่ง {#more-about-some-commands}

### /tp {#tp}

| คำสั่ง | ใครไปที่ไหน |
| --- | --- |
| `/tp <player>` | คุณ ไปหาผู้เล่น |
| `/tp <player> <player>` | ผู้เล่นคนแรก ไปหาคนที่สอง |
| `/tp <X> <Y> [Z]` | คุณ ไปยังตำแหน่งนั้นบนแผนที่ |
| `/tp <player> <X> <Y> [Z]` | ผู้เล่น ไปยังตำแหน่งนั้น |
| `/tp home` | คุณ ไปยังฐานที่ใกล้ที่สุดของกิลด์คุณ |
| `/tp oilrig`, `/tp oilrig:Lv60` | คุณ ไปยังแท่นขุดเจาะน้ำมัน: `Lv30`, `Lv55` หรือ `Lv60` |

ถ้าไม่ใส่ `Z` PalDefender จะหาพื้นดินให้

### /deletepals {#deletepals}

!!! danger "ถ้าไม่มีตัวกรอง พาลทั้งหมดของผู้เล่นจะถูกลบ"
    ถ้า PalDefender ไม่เข้าใจตัวกรอง จะไม่มีอะไรถูกลบ

| ตัวกรอง | ตัวอย่าง |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` ลบไม่เกินสามตัว |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` คือ `lv30`, `lv55`, `lv60` หรือ `all` ส่วน `[part]` คือ `cannons`, `gastanks`, `enemies` หรือ `helicopter` ถ้าไม่ใส่ ทั้งแท่นจะเริ่มใหม่หมด `/resetoilrig launchers` สร้างเครื่องยิงขีปนาวุธของโลกเปิดที่ถูกทำลายขึ้นใหม่ ซึ่งเกมไม่เคยทำให้

ผู้เล่นที่อยู่ที่แท่นจะเห็นถังแก๊สใหม่หลังจากออกไปไกลแล้วกลับมาเท่านั้น

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` พาคุณไปยังฐานแรกที่พบ `next` ไปยังฐานถัดไป และ `kill` ทำลายฐานที่คุณกำลังดูอยู่ ในหน้าต่างทำแบบเดียวกันได้ด้วยรายการ ดู [ฐานที่ไม่ใช้งาน](bases.md#inactive)

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

คำสั่งนี้เปลี่ยนเฉพาะเกมที่กำลังทำงานอยู่ และค่าจะหายไปหลังรีสตาร์ต เกมของผู้เล่นอาจยังแสดงค่าเดิม ถ้าต้องการเปลี่ยนถาวร ให้ใช้ `PalWorldSettings.ini`

### ไข่ {#eggs}

ชื่อของไข่ประกอบด้วย `PalEgg_` ตามด้วยธาตุ และขนาดตั้งแต่ `01` ถึง `05` เช่น `PalEgg_Dragon_05` ธาตุมี `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` และ `Dragon`

### หุ่นจำลอง {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
