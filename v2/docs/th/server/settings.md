# การตั้งค่า

การตั้งค่าทั้งหมดอยู่ใน `PalDefender/Config.json` PalDefender สร้างไฟล์นี้เมื่อเริ่มครั้งแรก และเพิ่มการตั้งค่าใหม่พร้อมค่าเริ่มต้นหลังอัปเดต แต่ไม่เคยเปลี่ยนค่าที่คุณตั้งไว้

- **ในเกม**: *การตั้งค่าเซิร์ฟเวอร์* ในหน้าต่าง การเปลี่ยนแปลงมีผลทันที
- **ในไฟล์**: บันทึกไฟล์ แล้วพิมพ์ `/reloadcfg` ในแชตหรือส่งผ่าน RCON ไม่ต้องหยุดเซิร์ฟเวอร์

![การตั้งค่าในหน้าต่าง](../../assets/client/server-settings.png)

!!! note "สัญลักษณ์ในตาราง"
    :material-key: ตอนแรกมีเพียงเจ้าของที่เปลี่ยนได้ :material-restart: ต้องรีสตาร์ตเซิร์ฟเวอร์

ถ้า PalDefender อ่านไฟล์ไม่ได้ เช่น เพราะขาดจุลภาค จะแจ้งไว้ในล็อก ใช้การตั้งค่าเดิมต่อไป และไม่แตะต้องไฟล์ ให้แก้ไขแล้วพิมพ์ `/reloadcfg` JSON ใส่คอมเมนต์ไม่ได้ และต้องไม่มีจุลภาคหลังรายการสุดท้าย

## การลงโทษและคำเตือน {#punishments}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | บอกผู้เล่นในแชตว่าถูกจับได้ว่าโกง |
| `shouldWarnCheatersReason` | `false` | บอกพวกเขาด้วยว่าถูกจับได้เพราะอะไร |
| `shouldKickCheaters` | `true` | เตะผู้เล่นที่ถูกจับได้ว่าโกง |
| `shouldBanCheaters` | `false` | แบนผู้เล่นที่ถูกจับได้ว่าโกง |
| `shouldIPBanCheaters` | `false` | แบนที่อยู่ IP ของผู้เล่นที่ถูกจับได้ว่าโกง คนอื่นที่ใช้ที่อยู่เดียวกันจะถูกแบนไปด้วย |
| `allowPlayerReports` | `true` | ให้ผู้เล่นรายงานผู้อื่นต่อแอดมินด้วย /report ในแชต |
| `warningsUntilKick` | `0` | ตั้งแต่ถูกแอดมินเตือนครบจำนวนนี้ การเตือนใหม่แต่ละครั้งจะเตะผู้เล่นด้วย 0 คือไม่เลย |
| `warningsUntilBan` | `0` | ตั้งแต่ถูกแอดมินเตือนครบจำนวนนี้ การเตือนใหม่แต่ละครั้งจะแบนผู้เล่นด้วย 0 คือไม่เลย |
| `warningBanMinutes` | `0` | การแบนเพราะถูกเตือนมากเกินไปนานกี่นาที 0 คือถาวร |

## การตรวจสอบการโกง {#checks}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | จับผู้เล่นที่สร้างไอเทมขึ้นมาจากความว่างเปล่า |
| `itemDupeDetectionEnabled` | `true` | บล็อกการย้ายหรือซื้อไอเทมจำนวนติดลบ ซึ่งทำให้ไอเทมถูกคัดลอก |
| `inventoryProtectionEnabled` | `true` | ห้ามผู้เล่นหยิบหรือทำลายไอเทมของผู้เล่นอื่น |
| `containerAccessDetectionEnabled` | `true` | จับผู้เล่นที่ล้วงภาชนะที่ไม่ใช่ของตน |
| `fleaMarketDetectionEnabled` | `true` | จับการโกงในตลาดนัด |
| `fishingDetectionEnabled` | `true` | บล็อกการจับปลาโดยไม่ได้ตกปลา และการใช้เหยื่อของคนอื่น |
| `palAccessDetectionEnabled` | `true` | บล็อกการเอา ย้าย ปล่อย หรือขายพาลของผู้เล่นคนอื่น |
| `impersonationDetectionEnabled` | `true` | บล็อกคำขอในชื่อของผู้เล่นคนอื่น และการแต่งตั้งหัวหน้ากิลด์โดยไม่ได้เป็นหัวหน้ากิลด์ |
| `malformedRequestDetectionEnabled` | `true` | บล็อกคำขอที่มีค่าซึ่งอาจทำให้เซิร์ฟเวอร์ล่ม |
| `rewardDetectionEnabled` | `true` | บล็อกการรับรางวัลจากอีโมตที่ไม่มี NPC ตัวใดให้ และการสั่งปลาโดยไม่จ่าย |
| `attackSkillDetectionEnabled` | `true` | บล็อกการให้ทักษะโจมตีที่พาลยังไม่ได้เรียนรู้ หรือมากกว่าที่ใส่ได้ |
| `baseCampDupeDetectionEnabled` | `true` | บล็อกการสร้างที่ขอบสุดของฐาน ซึ่งทำให้ไอเทมถูกคัดลอก |
| `flyDetectionEnabled` | `true` | จับผู้เล่นที่บินโดยไม่มีพาลให้ขี่บิน |
| `interactionDistanceDetectionEnabled` | `true` | จับผู้เล่นที่เก็บหรือใช้ของที่อยู่ไกลเกินไป |
| `lockedRecipeDetectionEnabled` | `true` | บล็อกการคราฟต์สิ่งที่ผู้เล่นยังไม่ได้ปลดล็อก |
| `workbenchRecipeDetectionEnabled` | `true` | บล็อกการใช้สูตรบนโต๊ะงานที่ไม่มีสูตรนั้น |
| `techPointDetectionEnabled` | `true` | บล็อกการปลดล็อกเทคโนโลยีโดยมีแต้มไม่พอ |
| `palSphereDetectionEnabled` | `true` | จับผู้เล่นที่ปาพาลสเฟียร์ ที่ตนไม่มี |
| `illegalSphereDetectionEnabled` | `true` | จับผู้เล่นที่ใช้พาลสเฟียร์ ที่ไม่มีใครหาได้ในเกม |
| `palStatsDetectionEnabled` | `true` | จับผู้เล่นที่เพิ่มค่าสถานะของพาลด้วยวิธีที่เกมไม่อนุญาต |
| `punishIllegalPalStats` | `true` | ลงโทษพวกเขาด้วย ปิดจะแค่บันทึกลงล็อก |
| `surgeryDetectionEnabled` | `true` | บล็อกการผ่าตัดพาลโดยไม่คุยกับหมอ |
| `punishSurgeryExploit` | `true` | ลงโทษผู้เล่นที่พยายามผ่าตัดโดยไม่มีหมอด้วย ปิดจะแค่บันทึกลงล็อก |
| `debugFunctionDetectionEnabled` | `true` | จับผู้เล่นที่ใช้ฟังก์ชันของเกมสำหรับนักพัฒนา |
| `forgedDamageDetectionEnabled` | `true` | จับดาเมจและการฆ่าที่ผู้เล่นอ้างเอาเอง |
| `pvpDetectionEnabled` | `true` | จับดาเมจต่อผู้เล่นอื่นและพาลของเขาขณะที่เซิร์ฟเวอร์ไม่อนุญาต |
| `liftDetectionEnabled` | `true` | ห้ามผู้เล่นอุ้มผู้เล่นคนอื่นและพาลของเขา |
| `dismantleDetectionEnabled` | `true` | ห้ามผู้เล่นรื้อสิ่งก่อสร้างของผู้อื่น |
| `renameDetectionEnabled` | `true` | ห้ามผู้เล่นเปลี่ยนชื่อผู้เล่นคนอื่น |
| `doubleLoginDetectionEnabled` | `true` | ไม่ให้บัญชีที่อยู่บนเซิร์ฟเวอร์อยู่แล้วเข้าร่วมอีก |

## สตามิน่า ดาเมจ และกระสุน {#stamina}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | จับผู้เล่นที่สตามินาไม่เคยลดเลย |
| `staminaCheatDetectionThresholdSeconds` | `5` | ต้องเกิดต่อเนื่องกี่วินาทีจึงนับว่าโกง |
| `damageCheatDetectionEnabled` | `true` | จับผู้เล่นที่ทำดาเมจเกินกว่าที่ทำได้ |
| `damageCheatDetectionTolerancePercent` | `25` | ยังปล่อยผ่านเกินกว่าที่เป็นไปได้อีกกี่เปอร์เซ็นต์ |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | การโจมตีหนึ่งครั้งแรงได้กี่เท่าของพลังอาวุธ |
| `ammoCheatDetectionEnabled` | `true` | จับอาวุธที่มีกระสุนผิดปกติเกินเป็นไปได้ |

## การเก็บของจากระยะไกล {#picking-up}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | ห้ามผู้เล่นเก็บของจากระยะไกล |
| `antiVacuumMaxPickupDistance` | `800` | ของอยู่ไกลได้แค่ไหนจึงยังเก็บได้ 100 เท่ากับหนึ่งเมตร |
| `antiVacuumBlockAutoPickup` | `true` | ตรวจสอบไอเทมบนพื้น |
| `antiVacuumBlockRelicObtain` | `true` | ตรวจสอบรูปสลักในโลก |
| `antiVacuumBlockNoteObtain` | `true` | ตรวจสอบโน้ตในโลก |
| `antiVacuumBlockEggPickup` | `true` | บล็อกการเก็บไข่อัตโนมัติ |
| `antiVacuumShowBlockMessage` | `true` | บอกผู้เล่นว่าอยู่ไกลเกินไป |
| `antiVacuumBlockMessage` | ข้อความ | ข้อความที่อ่านเมื่ออยู่ไกลเกินไป |

## ใครเข้าร่วมได้ {#joining}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | ให้เข้าร่วมได้เฉพาะผู้เล่นใน whitelist |
| `whitelistMessage` | ข้อความ | ข้อความที่ผู้เล่นที่ไม่ได้อยู่ในไวต์ลิสต์อ่าน |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | ไม่ให้ผู้เล่นที่ชื่อมีข้อความเหล่านี้เข้าร่วม ตัวพิมพ์เล็กใหญ่มีผล |
| `uniquePlayerNames` | `true` | ไม่ให้ผู้เล่นสองคนมีชื่อเดียวกัน ไม่ว่าตัวพิมพ์ใหญ่หรือเล็ก ใครเข้าร่วมด้วยชื่อที่มีคนใช้แล้วจะได้ตัวเลขต่อท้าย |
| `reservedNames` | [รายการ](moderation.md#names) | ชื่อที่ผู้เล่นใช้ไม่ได้ ไม่ว่าตัวพิมพ์ใหญ่หรือเล็ก โดย * แทนอะไรก็ได้ ใครเข้าร่วมด้วยชื่อเหล่านี้จะชื่อ Player ตามด้วยตัวเลข ไม่มีใครใช้ชื่อของ PalDefender ได้ แม้ไม่มีรายการนี้ |

## แชตและข้อความ {#texts}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `language` | `en` | ภาษาที่ PalDefender ใช้ในแชตและกับผู้เล่น ไฟล์ล็อกยังเป็นภาษาอังกฤษ |
| `chatSenderName` | `PalDefender` | ชื่อที่ PalDefender ใช้เขียนในแชต เกมแสดง SYSTEM เป็นสีฟ้าและชื่ออื่นเป็นสีขาว และข้อความยาวจะมาเป็นหลายส่วนเมื่อใช้ชื่ออื่น |
| `MOTD` | สามบรรทัด | ข้อความที่ผู้เล่นอ่านในแชตเมื่อเข้าร่วม ทีละบรรทัด {PlayerName} และ {ServerName} จะถูกเติมให้ |
| `bannedChatWords` | `mmoexp`, `mm0exp` | กันข้อความแชตที่มีคำเหล่านี้ แอดมินของเกมเขียนได้ |
| `allowWhispers` | `true` | ให้ผู้เล่นเขียนหากันเป็นการส่วนตัวด้วย /w และตอบด้วย /r แอดมินอ่านได้ในประวัติ |
| `hideChatFromOthers` | `true` | ส่งแชตกิลด์ แชตสำหรับผู้เล่นใกล้เคียง และข้อความส่วนตัวถึงเฉพาะผู้เล่นที่อ่านได้ หากปิดไว้ เกมของผู้เล่นทุกคนจะได้รับทั้งหมดและเพียงแค่ซ่อนไว้ |
| `chatBypassWait` | `true` | ให้ผู้เล่นพิมพ์ได้เร็วเท่าที่ต้องการ ปิดจะคงการหน่วงเวลาของเกมไว้ |
| `chatMessageMaxLen` | `128` | ข้อความในแชตหนึ่งบรรทัดยาวได้เท่าใด PalDefender จะตัดข้อความยาวของตัวเองเป็นหลายบรรทัด และไม่รับคำสั่งที่ยาวกว่านี้ |

## ประกาศในแชต {#announcements}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `announceConnections` | `false` | ประกาศในแชตว่าใครเข้าร่วมและออก |
| `announceAdminConnections` | `false` | แจ้งเรื่องของแอดมินด้วย |
| `announcePunishments` | `false` | ประกาศในแชตว่าใครถูกเตะหรือแบนเพราะโกง |
| `announcePlayerDeaths` | `false` | ประกาศในแชตว่าใครตาย และตายอย่างไร |
| `announceOpenOilrigBoxes` | `false` | ประกาศในแชตว่าใครเปิดหีบสุดท้ายของแท่นขุดเจาะน้ำมัน |
| `announceHelicopterKills` | `false` | ประกาศในแชตว่าใครยิงเฮลิคอปเตอร์ของแท่นขุดเจาะน้ำมันตก |
| `announcePlayerSummons` | `false` | ประกาศในแชตว่าผู้เล่นอัญเชิญบอสจู่โจมตัวใด |
| `announceAdminSummons` | `false` | ประกาศในแชตว่าแอดมินเสกพาลอะไรและที่ไหน |
| `announceAdminSummonsKill` | `true` | ประกาศในแชตว่าใครฆ่าพาลที่แอดมินเสก |

## กฎของเกม {#rules}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | ปิดการเกิดใหม่ฉุกเฉินในเมนูของเกม |
| `palStatsMaxRank` | `-1` | ผู้เล่นเพิ่มค่าสถานะของพาลได้สูงแค่ไหน 0 คือเพิ่มไม่ได้เลย -1 คือได้เท่าที่เกมอนุญาต |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | ID ของพาลที่ทำงานที่ฐานไม่ได้ สายพันธุ์ย่อย เช่น อัลฟาพาล ต้องใส่แยกต่างหาก |
| `oilrigChestLockSeconds` | `300` | ระยะเวลาเป็นวินาทีที่เฉพาะกิลด์ที่ยิงเฮลิคอปเตอร์ตกเท่านั้นเปิดหีบสุดท้ายของแท่นขุดเจาะน้ำมันขนาดใหญ่ได้ 0 คือไม่ล็อก |
| `droppedPalPickupRange` | `99999` | พาลที่ถูกทิ้งไว้อยู่ไกลได้แค่ไหนจึงยังเก็บได้ 100 เท่ากับหนึ่งเมตร |
| `treeHitPauseSeconds` | `0.1` | ต้องผ่านไปกี่วินาทีระหว่างการตีต้นไม้สองครั้ง |
| `pvpMaxToBuildingDamage` | `100` | ดาเมจสูงสุดที่การโจมตีทำต่อสิ่งก่อสร้างของผู้อื่น 0 คือไม่มีเลย |

## ประวัติผู้เล่น {#history}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | เก็บสิ่งที่ผู้เล่นและแอดมินทำ |
| `keepHistoryDays` :material-key: :material-restart: | `90` | เก็บไว้กี่วัน ที่เก่ากว่านั้นจะถูกลบ 0 คือถาวร |
| `recordPositions` :material-key: | `true` | เก็บตำแหน่งที่ผู้เล่นอยู่ สำหรับเส้นทางและฮีตแมปบนแผนที่ ต้องเปิดประวัติไว้ |
| `keepPositionsDays` :material-key: :material-restart: | `7` | เก็บตำแหน่งของผู้เล่นไว้กี่วัน แต่ไม่นานกว่าประวัติส่วนอื่น ผู้เล่น 32 คนที่ไม่หยุดพักเลยใช้พื้นที่วันละ 6 MB |
| `shareChatHistory` | `true` | ให้ผู้เล่นทุกคนที่ใช้ PalDefender Client อ่านแชตรวมได้ ไม่ใช่เฉพาะแอดมิน |
| `shareChatSinceFirstJoin` | `true` | อ่านได้เฉพาะสิ่งที่เขียนตั้งแต่เข้าร่วมครั้งแรก |

## ไฟล์ล็อก {#logs}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `logChat` | `true` | บันทึกแชตลงล็อก |
| `logPlayerLogins` | `true` | บันทึกว่าใครเข้าร่วมและออกลงล็อก |
| `logPlayerDeaths` | `true` | บันทึกว่าใครตายและตายอย่างไรลงล็อก |
| `logPlayerBuildings` | `true` | บันทึกสิ่งที่ผู้เล่นสร้างและรื้อถอนลงล็อก |
| `logPlayerSummons` | `true` | บันทึกว่าผู้เล่นอัญเชิญบอสจู่โจมตัวใดลงล็อก |
| `logPlayerCaptures` | `true` | บันทึกว่าผู้เล่นจับพาลอะไรลงล็อก |
| `logCraftings` | `true` | บันทึกสิ่งที่ผู้เล่นคราฟต์ลงล็อก |
| `logTechUnlocks` | `true` | บันทึกว่าผู้เล่นปลดล็อกเทคโนโลยีอะไรลงล็อก |
| `logFleaMarket` | `true` | บันทึกสิ่งที่ซื้อขายในตลาดนัดลงล็อก |
| `logOpenOilrigBoxes` | `true` | บันทึกว่าใครเปิดหีบของแท่นขุดเจาะน้ำมันลงล็อก |
| `logHelicopterKills` | `true` | บันทึกว่าใครยิงเฮลิคอปเตอร์ของแท่นขุดเจาะน้ำมันตกลงล็อก |
| `logPlayerDamage` | `false` | บันทึกดาเมจที่ผู้เล่นทำลงล็อก ข้อมูลมีมาก |
| `logSummonDamage` | `true` | บันทึกการโจมตีทุกครั้งที่พาลที่ถูกเสกทำและได้รับลงไฟล์แยก |
| `logAllDamage` | `false` | บันทึกการโจมตีทุกครั้งที่ใครก็ตามได้รับลงไฟล์แยก บนเซิร์ฟเวอร์ที่คนเยอะจะมีข้อมูลมาก |
| `logPlayerIP` | `true` | บันทึกที่อยู่ IP ของผู้เล่นไว้ข้างชื่อ |
| `logPlayerUID` | `false` | บันทึก PlayerUId ของผู้เล่นไว้ข้างชื่อ |
| `savePlayerIPs` | `true` | เก็บที่อยู่ IP ของผู้เล่นไว้ใน Players.json |
| `logRCON` | `false` | บันทึกคำสั่งที่มาทาง RCON ลงล็อก |
| `logNetworking` | `false` | บันทึกสิ่งที่เกมของผู้เล่นขอจากเซิร์ฟเวอร์ลงไฟล์แยก ข้อมูลมีมาก |
| `logNetworkingToConsole` | `true` | แสดงในคอนโซลของเซิร์ฟเวอร์ด้วย |

## เว็บฮุกของ Discord {#webhooks}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์แชต |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์แชตของกิลด์ |
| `PalWebhooks.webhookURL_Commands` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์คำสั่งที่ถูกใช้ |
| `PalWebhooks.webhookURL_Deaths` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์ว่าใครตาย |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์ว่าใครเข้าร่วมและออก |
| `PalWebhooks.webhookURL_Summons` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์สิ่งที่ถูกอัญเชิญ |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์เหตุการณ์ที่แท่นขุดเจาะน้ำมัน |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | ว่าง | ที่ที่ PalDefender โพสต์ว่าใครถูกจับได้ว่าโกง |

## คำสั่งแอดมิน {#commands}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | รับคำสั่งแอดมินในแชตจาก IP ของแอดมินเท่านั้น |
| `adminIPs` :material-key: | `127.0.0.1` | ที่อยู่ IP ของแอดมิน |
| `adminAutoLogin` :material-key: | `false` | ให้ผู้ที่เข้าร่วมจาก IP ของแอดมินเป็นแอดมินของเกมโดยไม่ต้องใช้รหัสผ่าน |
| `allowGodmodeOnehit` :material-key: | `false` | แอดมินที่อยู่ใน godmode ฆ่าได้ในครั้งเดียว |
| `preventAdminPasswordInChat` :material-key: | `true` | กันข้อความแชตที่มีรหัสผ่านแอดมินของเซิร์ฟเวอร์ |

## เซิร์ฟเวอร์และ RCON {#server}

| การตั้งค่า | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | หยุดเซิร์ฟเวอร์เมื่อ PalDefender เริ่มทำงานไม่ได้ เพื่อไม่ให้ทำงานแบบไร้การป้องกัน |
| `RCONTimeout` | `31` | ปิดการเชื่อมต่อ RCON หลังไม่มีคำสั่งกี่วินาที |
| `RCONbase64` | `false` | ถือว่าทุกอย่างที่เข้ามาทาง RCON และอ่านแบบ Base64 ได้เป็น Base64 โดยปกติ PalDefender รู้จัก Base64 ได้เองอยู่แล้ว จึงแทบไม่จำเป็นต้องใช้ |

## ข้อความประจำวัน {#motd}

`MOTD` คือรายการของบรรทัด PalDefender จะแทนค่าคำเหล่านี้ให้:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## ภาษา {#languages}

`language` ใช้ค่าใดค่าหนึ่งต่อไปนี้: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`

ค่านี้มีผลกับข้อความในแชต คำตอบของคำสั่ง เหตุผลของการเตะและการแบน และ REST API ส่วนไฟล์ล็อกและคอนโซลยังเป็นภาษาอังกฤษ ชื่อไอเทมและ พาล ก็เช่นกัน PalDefender แปลข้อความเริ่มต้นของตัวเอง เช่น `MOTD` ตราบใดที่คุณไม่ได้เปลี่ยน
