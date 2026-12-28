# จากเวอร์ชัน 1 สู่ 2.0

PalDefender 2.0 รับช่วงการตั้งค่า การแบน ไวต์ลิสต์ เทมเพลต และกฎการนำเข้าจากเวอร์ชัน 1.10 มีสองเรื่องที่คุณอาจต้องจัดการเอง: เครื่องมือที่ใช้ REST API และแอดมินที่เคยใช้การโกง

## ก่อนอัปเดต {#before-you-update}

1. ถ้าเวอร์ชันของคุณเก่ากว่า 1.10 ให้เปิด 1.10.2 หนึ่งครั้งก่อน มีเพียงเวอร์ชันนั้นที่รับช่วงการตั้งค่าที่เก่าที่สุดได้
2. ทำสำเนาโฟลเดอร์ `PalDefender` ไว้ คุณต้องใช้ถ้าอยากย้อนกลับ
3. อัปเดตเครื่องมือของคุณที่ใช้ REST API ดูด้านล่าง

## สิ่งที่ย้ายให้เอง {#what-moves-by-itself}

การเริ่มครั้งแรกจะอ่านชื่อเดิมแล้วบันทึกเป็นชื่อใหม่:

| เดิม | ปัจจุบัน |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (ความหมายกลับกัน) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (ความหมายกลับกัน) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [กฎสำหรับผู้เล่น](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | บทบาท [Game admin](roles.md#game-admin) |

การตั้งค่าที่ขึ้นต้นด้วย `antiDupe` รวมถึง `pvpMaxToPalDamage` และ `pveMaxToPalBanThreshold` ไม่มีผลอะไรแล้ว จึงถูกนำออก

## แอดมิน {#admins}

ผู้เล่นที่เข้าสู่ระบบด้วย `/AdminPassword` ตอนนี้มีบทบาท `Game admin` PalDefender กำหนดสิทธิ์จากการตั้งค่าเดิมของคุณ เพื่อให้เขาทำสิ่งที่เคยทำได้ต่อไป ใครที่มีบทบาทของตัวเองจะทำได้เฉพาะสิ่งที่บทบาทนั้นอนุญาต

## REST API {#rest-api}

ที่อยู่เดิมไม่มีแล้ว แต่ละที่อยู่มีที่อยู่ใหม่ ดู [การย้ายจากเวอร์ชัน 1](../api/moving.md) โทเค็นที่มี `REST.*` อาจทำได้มากกว่าเดิมมาก จึงควรตรวจสอบโทเค็นของคุณ

## การย้อนกลับ {#going-back}

หยุดเซิร์ฟเวอร์ นำไฟล์เดิมและสำเนาโฟลเดอร์ `PalDefender` กลับมาวาง แล้วเริ่มเซิร์ฟเวอร์ [วิกิของเวอร์ชัน 1](https://ultimeit.github.io/PalDefender/) ยังออนไลน์อยู่
