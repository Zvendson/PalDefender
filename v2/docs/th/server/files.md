# ไฟล์ทั้งหมด

ทุกอย่างที่ PalDefender เก็บไว้อยู่ในโฟลเดอร์ `PalDefender`: บน Windows อยู่ใน `Pal/Binaries/Win64` บน Linux อยู่ใน `Pal/Binaries/Linux`

| ไฟล์หรือโฟลเดอร์ | สิ่งที่อยู่ข้างใน |
| --- | --- |
| `Config.json` | [การตั้งค่า](settings.md) |
| `AdminClient.json` | [บทบาท](roles.md) แอดมิน คำเชิญ และกุญแจของเซิร์ฟเวอร์ ห้ามแชร์เด็ดขาด |
| `AdminClientOwnerPassword.txt` | รหัสผ่านใช้ครั้งเดียวสำหรับเจ้าของคนแรก จนกว่าจะถูกใช้ |
| `Banlist.json` | [การแบน](moderation.md#bans) |
| `WhiteList.json` | [ไวต์ลิสต์](moderation.md#whitelist) |
| `Moderation.json` | เหตุผลที่บันทึกไว้ บันทึก และคำเตือน |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | รายงาน แชตทีมงาน และของขวัญสำหรับผู้เล่นที่ออฟไลน์ |
| `Players.json` | ผู้เล่นทุกคนที่เคยเข้าร่วม พร้อมชื่อ, IP address และเวลาเล่น ถ้าปิด `savePlayerIPs` จะไม่เก็บ IP address |
| `Zones.json`, `PlayerRules.json` | [โซนและกฎสำหรับผู้เล่น](zones-and-rules.md) |
| `Events.json` | [อีเวนต์](events.md) |
| `Kits.json` | [ชุดของ](../client/creative.md#kits) |
| `Undo.json` | สิ่งที่แอดมินให้และลบไปเมื่อไม่นานนี้ |
| `History.db` | [ประวัติ](logs-and-discord.md#history) |
| `StoredBases/` | [ฐานที่บันทึกไว้](bases.md) |
| `DeletedBases/` | สิ่งที่เคยอยู่ในฐานแต่ละแห่งที่ถูกทำลาย เก็บไว้ให้อ่าน |
| `Pals/Templates/` | [เทมเพลตพาล](pal-templates.md) |
| `Pals/Summons/` | [การอัญเชิญ](summons.md) |
| `Pals/ImportRules/` | [กฎการนำเข้า](import-rules.md) |
| `Pals/Deleted/` | สำเนาของพาล ทุกตัวที่แอดมินลบ |
| `RESTAPI/` | การตั้งค่าและโทเค็นของ [REST API](../api/index.md) |
| `Logs/` | [ไฟล์ล็อก](logs-and-discord.md#logs) |
| `Crashes/` | รายงานสำหรับการ [แครช](logs-and-discord.md#crashes) แต่ละครั้ง |

## การแก้ไขด้วยมือ {#editing}

- หลังแก้ไข `Config.json`, `WhiteList.json` หรือ `Banlist.json` ให้พิมพ์ `/reloadcfg`
- `Zones.json`, `PlayerRules.json`, `Events.json` และ `Moderation.json` จะถูกอ่านใหม่เองโดยอัตโนมัติ
- ถ้าไฟล์มีข้อผิดพลาด PalDefender จะแจ้งในล็อก ใช้ค่าเดิมที่มีอยู่ต่อไป และไม่เขียนทับไฟล์ของคุณ

## การสำรองข้อมูล {#backups}

คัดลอกทั้งโฟลเดอร์เก็บไว้เป็นระยะ ทางที่ดีควรทำตอนเซิร์ฟเวอร์ปิดอยู่ โฟลเดอร์นี้ผูกกับโลกของเซิร์ฟเวอร์: ฐานที่บันทึกไว้ ของขวัญ และการเลิกทำใช้กับโลกอื่นไม่ได้ ยกเว้น [สำเนาของฐาน](bases.md#copy)
