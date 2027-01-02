# ติดตั้ง PalDefender

คุณต้องมีเซิร์ฟเวอร์เฉพาะของ Palworld บน Windows หรือ Linux แบบ 64 บิต ถ้ายังหาเซิร์ฟเวอร์อยู่ ดู [พาร์ตเนอร์](../partnerships.md) ของเรา

!!! warning "เวอร์ชัน 2 ยังเป็นเบต้า"
    อาจยังมีบั๊กอยู่ ลองใช้กับสำเนาของเซิร์ฟเวอร์ก่อน แล้วบอกเราว่าอะไรไม่ทำงาน เวอร์ชันเสถียรคือ 1.10.2 ซึ่งมี[วิกิของตัวเอง](https://ultimeit.github.io/PalDefender/)

ดาวน์โหลดเบต้าล่าสุดของเวอร์ชัน 2 จาก [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases)

## Windows {#windows}

1. หยุดเซิร์ฟเวอร์
2. แตกไฟล์ `PalDefender_Windows.zip` ข้างในมี `PalDefender.dll` และ `d3d9.dll`
3. วางทั้งสองไฟล์ลงใน `Pal/Binaries/Win64` ข้าง ๆ `PalServer-Win64-Shipping.exe`
4. เริ่มเซิร์ฟเวอร์ตามปกติ

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

คุณต้องมี `libcurl4` สำหรับ Discord และการส่งสัญญาณสถานะ (`sudo apt install libcurl4` บน Debian และ Ubuntu) ถ้าไม่มี ส่วนอื่นทั้งหมดยังใช้ได้ ไม่รองรับเซิร์ฟเวอร์ ARM

1. หยุดเซิร์ฟเวอร์
2. แตกไฟล์ `PalDefender_Linux.zip` แล้ววาง `PalDefender.so` ลงใน `Pal/Binaries/Linux`
3. ตรวจสอบว่าผู้ใช้ที่รันเซิร์ฟเวอร์มีสิทธิ์เขียนในโฟลเดอร์นั้น
4. เริ่มเซิร์ฟเวอร์โดยโหลด PalDefender ก่อน เส้นทางต้องเป็นแบบเต็ม:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

ถ้าใช้ systemd ให้เพิ่มบรรทัดนี้ในส่วน `[Service]` ของ unit:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    ถ้าใช้ shell script เริ่มเซิร์ฟเวอร์ ให้เริ่มด้วย `exec` มีเพียงวิธีนี้ที่ทำให้ `docker stop` ไปถึงเซิร์ฟเวอร์ และ PalDefender จะบันทึกโลกก่อนปิด

## เซิร์ฟเวอร์ Windows บน Linux {#windows-server-on-linux}

เวอร์ชัน Windows ทำงานผ่าน Wine หรือ Proton ได้ด้วย ให้ทำตามขั้นตอนของ Windows ส่วนการติดตั้ง Wine หรือ Proton คุณต้องจัดการเอง

## ทำงานอยู่หรือไม่ {#is-it-running}

คอนโซลจะแสดงเมื่อเซิร์ฟเวอร์เริ่ม:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` ส่วนใหญ่หมายความว่าสร้างโฟลเดอร์ไม่ได้ ให้ตรวจสอบว่าเซิร์ฟเวอร์มีสิทธิ์เขียนในที่เดียวกับไฟล์หรือไม่ ตามค่าเริ่มต้น เซิร์ฟเวอร์จะหยุดในกรณีนี้ เพื่อไม่ให้ทำงานโดยไม่มีการป้องกัน

## การอัปเดต {#update}

1. อ่านบันทึกการเปลี่ยนแปลงของเวอร์ชันใหม่ ถ้าอัปเดตจากเวอร์ชัน 1 ให้อ่าน [หน้านี้](upgrade.md)
2. หยุดเซิร์ฟเวอร์แล้วทำสำเนาโฟลเดอร์ `PalDefender`
3. แทนที่ไฟล์ด้วยไฟล์ใหม่ แล้วเริ่มเซิร์ฟเวอร์

การอัปเดตไม่เคยเปลี่ยนการตั้งค่าที่คุณทำไว้ การตั้งค่าใหม่จะถูกเพิ่มด้วยค่าเริ่มต้น

## นำออก {#remove}

หยุดเซิร์ฟเวอร์แล้วลบ `PalDefender.dll` และ `d3d9.dll` หรือเอา `LD_PRELOAD` ออก โฟลเดอร์ `PalDefender` เก็บการตั้งค่า การแบน และประวัติของคุณ ให้ลบเฉพาะเมื่อไม่ต้องการข้อมูลเหล่านั้นแล้ว
