# ติดตั้ง PalDefender Client

PalDefender Client มีสองไฟล์สำหรับเกมของคุณเอง ส่วนเซิร์ฟเวอร์ต้องมี PalDefender 2.0

1. ดาวน์โหลด `PalDefenderClient.zip` จาก [GitHub Releases](https://github.com/Zvendson/PalDefender/releases)
2. ปิดเกม
3. วาง `d3d9.dll` และ `PalDefenderClient.dll` ลงในโฟลเดอร์ของเกม:

| เกม | โฟลเดอร์ |
| --- | --- |
| Steam | `Pal/Binaries/Win64` ข้าง ๆ `Palworld-Win64-Shipping.exe` |
| แอป Xbox | `Pal/Binaries/WinGDK` ข้าง ๆ `Palworld-WinGDK-Shipping.exe` |

4. เริ่มเกม แล้วหน้าต่างต้อนรับจะปรากฏขึ้น

![หน้าต่างต้อนรับ](../../assets/client/welcome.png)

!!! tip "การหาโฟลเดอร์"
    **Steam**: คลิกขวาที่ Palworld แล้วเลือก Manage และ Browse local files **แอป Xbox**: กดจุดสามจุดข้างเกม แล้วเลือก Manage, Files และ Browse

!!! warning "สองไฟล์ที่ต่างกันแต่ชื่อเดียวกัน"
    เซิร์ฟเวอร์ก็มี `d3d9.dll` เช่นกัน แต่เป็นคนละไฟล์ ให้ใช้ไฟล์จาก `PalDefenderClient.zip` กับเกมของคุณ และใช้ไฟล์จาก `PalDefender_Windows.zip` กับเซิร์ฟเวอร์

## ตั้งค่าตามใจคุณ {#setup}

หน้าต่างต้อนรับจะถามเรื่องปุ่มลัด คอนโทรลเลอร์ ภาษา และหน้าตา คุณเปลี่ยนทั้งหมดได้ภายหลังที่ *การตั้งค่า*

![การเลือกปุ่มลัด คอนโทรลเลอร์ และหน้าตา](../../assets/client/welcome-setup.png)

## ในเกมของแอป Xbox {#xbox}

ใช้สองไฟล์เดียวกันได้เลย สำหรับเซิร์ฟเวอร์แล้ว เกมบน Steam และเกมบน Xbox ของคุณเป็นคนละบัญชี แต่ละบัญชีจึงต้องมีคำเชิญของตัวเอง

![หน้าต่างในเกมของแอป Xbox](../../assets/client/xbox.png)

## หลังเกมอัปเดต {#update}

PalDefender Client รู้จักเฉพาะบางเวอร์ชันของเกม ในเวอร์ชันใหม่มันจะไม่ทำงานจนกว่าจะมี PalDefender Client ตัวใหม่ และ `PalDefenderClient.log` ข้างเกมจะบอกไว้ ตัวเกมยังเล่นได้ตามปกติ ให้ดาวน์โหลดเวอร์ชันใหม่แล้วแทนที่ทั้งสองไฟล์

## นำออก {#remove}

ลบ `d3d9.dll` และ `PalDefenderClient.dll` การตั้งค่าของคุณอยู่ใน `PalDefenderClient.json` ข้าง ๆ กัน
