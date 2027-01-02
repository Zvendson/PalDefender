---
hide:
  - navigation
  - toc
---

# PalDefender

![PalDefender](../assets/LogoWiki.jpg){ .pd-hero }

PalDefender ปกป้องเซิร์ฟเวอร์เฉพาะของ Palworld จากการโกง ช่องโหว่ และการแครช โดยตรวจสอบสิ่งที่ผู้เล่นทำก่อนที่เซิร์ฟเวอร์จะทำตาม ตั้งแต่เวอร์ชัน 2.0 ยังมีหน้าต่างแอดมินภายในเกมด้วย นั่นคือ PalDefender Client

!!! warning "เวอร์ชัน 2 ยังเป็นเบต้า"
    อาจยังมีบั๊กอยู่ ลองใช้กับสำเนาของเซิร์ฟเวอร์ก่อน แล้วบอกเราว่าอะไรไม่ทำงาน เวอร์ชันเสถียรคือ 1.10.2 ซึ่งมี[วิกิของตัวเอง](https://ultimeit.github.io/PalDefender/)

[ติดตั้งบนเซิร์ฟเวอร์](server/installation.md){ .md-button .md-button--primary } [ติดตั้ง PalDefender Client](client/installation.md){ .md-button } [คำถามที่พบบ่อย](faq.md){ .md-button }

[Discord](https://discord.gg/bdTxPbwSEW) · [Nexus Mods](https://www.nexusmods.com/palworld/mods/451) · [GitHub](https://github.com/Ultimeit/PalDefender) · [Ko-fi](https://ko-fi.com/T6T014OZZB) · [PayPal](https://www.paypal.com/donate/?hosted_button_id=6NVHHB52DSUZA)

[![ลด 30% สำหรับเซิร์ฟเวอร์ Palworld ด้วยโค้ด PALDEFENDER](https://billing.physgun.com/index.php?m=InfralyAffiliate&action=b&id=b53ea5bbdc57f0ad)](https://phs.gg/paldefender)

ลิงก์แอฟฟิลิเอต: ลด 30% ในการชำระเงินครั้งแรกด้วยโค้ด `PALDEFENDER` [เพิ่มเติม](partnerships.md)

![แอดมินเสก Anubis แล้วมันปรากฏขึ้นในโลก](../assets/client/spawn-pal.mp4)

## สองส่วน {#two-parts}

| | PalDefender | PalDefender Client |
| --- | --- | --- |
| ทำงานที่ไหน | บนเซิร์ฟเวอร์ Windows หรือ Linux | ในเกมของแอดมิน บน Steam หรือแอป Xbox |
| สิ่งที่ทำ | หยุดการโกง รันคำสั่ง เก็บประวัติ และมี REST API ให้ใช้ | แสดงหน้าต่างที่มีผู้เล่น แผนที่ กิลด์ และการกระทำทั้งหมด |
| ใครต้องใช้ | ทุกเซิร์ฟเวอร์ | เฉพาะแอดมินที่อยากใช้หน้าต่าง |

ผู้เล่นไม่ต้องใช้ทั้งสองส่วน เข้าร่วมได้ตามปกติจากทุกแพลตฟอร์ม

## สิ่งที่คุณจะได้ {#what-you-get}

- **การป้องกัน**: การตรวจสอบมากกว่า 30 แบบ สำหรับไอเทมที่เสกหรือก๊อบปี้ ความเสียหายปลอม การบิน การขโมย และคำขอที่ทำให้เซิร์ฟเวอร์แครช [ดูทั้งหมด](server/index.md)
- **หน้าต่างแอดมิน**: แผนที่สด โปรไฟล์ ช่องเก็บของ การแบน และอีเวนต์ โดยไม่ต้องพิมพ์คำสั่ง [ดูตัวอย่าง](client/index.md)
- **บทบาทสำหรับทีมงาน**: กำหนดได้ว่าแต่ละบทบาททำอะไรได้บ้าง ละเอียดถึงระดับการกระทำเดียว [บทบาท](server/roles.md)
- **กฎสำหรับโลกของคุณ**: เขตปลอดภัย และอาวุธ สิ่งก่อสร้าง และเทคโนโลยีต้องห้าม [โซนและกฎสำหรับผู้เล่น](server/zones-and-rules.md)
- **อีเวนต์**: บอส ของขวัญ และข้อความ ตามเวลาที่คุณเลือก [อีเวนต์](server/events.md)
- **ฐานที่กู้คืนได้**: ฐานที่ถูกทำลายกลับมาพร้อมหีบและ พาล [ฐานที่บันทึกไว้](server/bases.md)
- **REST API**: ทุกอย่างที่หน้าต่างทำได้ สำหรับเครื่องมือของคุณเอง [REST API](api/index.md)
- **17 ภาษา**: ภาษาเดียวกับที่ Palworld มี

![แดชบอร์ดของหน้าต่างแอดมิน](../assets/client/dashboard.png)

## ผู้พัฒนา {#who-makes-it}

- PalDefender 1.X สร้างขึ้นครั้งแรกโดย [Ultimeit](https://github.com/Ultimeit)
- PalDefender 2.X สร้างโดย [Zvendson](https://github.com/Zvendson)

Palworld สร้างโดย [Pocketpair, Inc.](https://www.pocketpair.jp/palworld) ขอบคุณสำหรับเกมที่ยอดเยี่ยมนี้ PalDefender สร้างโดยแฟนเกมและไม่ได้เป็นส่วนหนึ่งของ Pocketpair

พบข้อผิดพลาดในวิกินี้หรือไม่ แจ้งเราได้ที่ [Discord](https://discord.gg/bdTxPbwSEW) หรือ [GitHub](https://github.com/Ultimeit/PalDefender/issues)
