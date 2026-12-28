# ล็อก ประวัติ และ Discord

## ไฟล์ล็อก {#logs}

PalDefender เขียนลงใน `PalDefender/Logs` [การตั้งค่า](settings.md#logs) ที่ขึ้นต้นด้วย `log` กำหนดว่าจะเขียนอะไร การโจมตีพาลที่อัญเชิญมาจะอยู่ใน `Logs/SummonDamage`

## ประวัติ {#history}

ประวัติเก็บสิ่งที่ผู้เล่นทำ: การเข้าร่วม แชต คำสั่ง การจับ การคราฟต์ การก่อสร้าง การตาย การซื้อขาย และสิ่งที่แอดมินทำ อ่านได้ที่หน้า *ประวัติ* ในหน้าต่าง ข้อมูลอยู่ใน `PalDefender/History.db` ซึ่งเป็นฐานข้อมูล SQLite

![ประวัติของผู้เล่นคนหนึ่ง](../../assets/client/history.png)

| การตั้งค่า | สิ่งที่ทำ |
| --- | --- |
| `keepHistory` | เก็บประวัติ |
| `keepHistoryDays` | เก็บกี่วัน `0` คือเก็บตลอดไป |
| `recordPositions` | เก็บด้วยว่าผู้เล่นเคยอยู่ที่ไหน สำหรับเส้นทางและฮีตแมป |
| `keepPositionsDays` | เก็บข้อมูลตำแหน่งกี่วัน ผู้เล่น 32 คนที่เคลื่อนที่ทั้งวันใช้ประมาณ 6 MB ต่อวัน |

รหัสผ่านจะถูกตัดออกจากคำสั่งก่อนเขียนลงประวัติ

## Discord {#discord}

PalDefender เขียนข้อความลงในช่อง Discord ของคุณได้

1. ใน Discord ให้เปิดการตั้งค่าของช่อง แล้วไปที่ *Integrations* และ *Webhooks* จากนั้นสร้างเว็บฮุกใหม่
2. คัดลอกที่อยู่ของเว็บฮุก
3. ใส่ที่อยู่ลงใน `PalWebhooks` ใน `Config.json` หรือที่ *การตั้งค่าเซิร์ฟเวอร์ > เว็บฮุกของ Discord* ในหน้าต่าง

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| เว็บฮุก | สิ่งที่ต้องใช้ |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` หรือ `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[เว็บฮุกอื่น](settings.md#webhooks) ไม่ต้องใช้อะไรเพิ่ม ถ้าไม่มีอะไรไปถึง ล็อกจะบอกว่าทำไม Discord ปฏิเสธข้อความ

!!! warning "ดูแลที่อยู่นี้เหมือนรหัสผ่าน"
    ใครมีที่อยู่นี้ก็เขียนลงในช่องของคุณได้ หน้าต่างไม่แสดงที่อยู่เลย แสดงเพียงว่าตั้งไว้หรือไม่

## เมื่อเซิร์ฟเวอร์แครช {#crashes}

PalDefender สร้างโฟลเดอร์ใน `PalDefender/Crashes` พร้อมไฟล์ `Report.txt` ซึ่งบอกว่าอะไรแครช เวอร์ชันต่าง ๆ ม็อดที่โหลดอยู่ และบรรทัดสุดท้ายของล็อก โดยตัด id ของผู้เล่น, IP address และรหัสผ่านออก

ถ้าต้องการความช่วยเหลือ ให้ส่ง `Report.txt` ทาง [Discord](https://discord.gg/bdTxPbwSEW) หรือ [GitHub](https://github.com/Ultimeit/PalDefender/issues) ส่วน `Dump.dmp` คือส่วนหนึ่งของหน่วยความจำของเซิร์ฟเวอร์ ให้ส่งเฉพาะคนที่คุณไว้ใจ
