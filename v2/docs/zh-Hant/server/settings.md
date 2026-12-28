# 設定

所有設定都在 `PalDefender/Config.json`。PalDefender 會在第一次啟動時建立這個檔案，並在更新後以預設值加入新設定。它絕不會變更你設定過的值。

- **在遊戲中**：使用視窗的 *伺服器設定*。變更會立即生效。
- **在檔案中**：儲存檔案，然後在聊天中輸入 `/reloadcfg`，或透過 RCON 執行。伺服器可以繼續執行。

![視窗中的設定](../../assets/client/server-settings.png)

!!! note "表格中的符號"
    :material-key: 一開始只有擁有者可以變更。:material-restart: 需要重新啟動伺服器。

如果 PalDefender 無法讀取檔案，例如少了一個逗號，它會寫在日誌中，沿用先前的設定，而且不會動到檔案。請修正後輸入 `/reloadcfg`。JSON 不允許註解，最後一個項目後面也不能有逗號。

## 懲罰與警告 {#punishments}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | 在聊天中告知玩家，他們已被抓到作弊。 |
| `shouldWarnCheatersReason` | `false` | 也會告訴他們被抓到時使用了什麼。 |
| `shouldKickCheaters` | `true` | 踢出作弊被抓的玩家。 |
| `shouldBanCheaters` | `false` | 封鎖作弊被抓的玩家。 |
| `shouldIPBanCheaters` | `false` | 封鎖作弊被抓玩家的 IP 位址。使用同一位址的其他玩家也會一併被封鎖。 |
| `allowPlayerReports` | `true` | 讓玩家在聊天中用 /report 向管理員檢舉他人。 |
| `warningsUntilKick` | `0` | 管理員給予的警告達到此數量起，每次新警告都會同時踢出該玩家。0 表示永不。 |
| `warningsUntilBan` | `0` | 管理員給予的警告達到此數量起，每次新警告都會同時封鎖該玩家。0 表示永不。 |
| `warningBanMinutes` | `0` | 警告過多的封鎖持續多久（分鐘）。0 表示永久。 |

## 作弊檢查 {#checks}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | 抓出憑空製造道具的玩家。 |
| `itemDupeDetectionEnabled` | `true` | 阻止移動或購買負數數量的道具，這樣做會複製道具。 |
| `inventoryProtectionEnabled` | `true` | 阻止玩家拿走或摧毀其他玩家的道具。 |
| `containerAccessDetectionEnabled` | `true` | 抓出存取不屬於自己的容器的玩家。 |
| `fleaMarketDetectionEnabled` | `true` | 抓出跳蚤市場的作弊行為。 |
| `fishingDetectionEnabled` | `true` | 阻止不釣魚就取得魚，以及消耗他人的魚餌。 |
| `palAccessDetectionEnabled` | `true` | 阻止拿取、移動、放生或出售其他玩家的帕魯。 |
| `impersonationDetectionEnabled` | `true` | 阻止以其他玩家的名義送出請求，以及非公會會長任命公會會長。 |
| `malformedRequestDetectionEnabled` | `true` | 阻止含有可能使伺服器當機的數值的請求。 |
| `rewardDetectionEnabled` | `true` | 阻止領取沒有任何 NPC 會給的表情獎勵，以及不付費就訂購魚。 |
| `attackSkillDetectionEnabled` | `true` | 阻止讓帕魯獲得未學會的攻擊技能，或獲得超出上限的技能。 |
| `baseCampDupeDetectionEnabled` | `true` | 阻止在據點最邊緣建造，這樣做會複製道具。 |
| `flyDetectionEnabled` | `true` | 抓出沒有飛行帕魯卻在飛行的玩家。 |
| `interactionDistanceDetectionEnabled` | `true` | 抓出撿取或使用距離過遠物品的玩家。 |
| `lockedRecipeDetectionEnabled` | `true` | 阻止製作玩家尚未解鎖的東西。 |
| `workbenchRecipeDetectionEnabled` | `true` | 阻止在不含該配方的工作台上使用配方。 |
| `techPointDetectionEnabled` | `true` | 阻止在點數不足時解鎖科技。 |
| `palSphereDetectionEnabled` | `true` | 抓出投擲自己沒有的帕魯球的玩家。 |
| `illegalSphereDetectionEnabled` | `true` | 抓出使用遊戲中無法取得的帕魯球的玩家。 |
| `palStatsDetectionEnabled` | `true` | 抓出以遊戲不允許的方式提升帕魯能力值的玩家。 |
| `punishIllegalPalStats` | `true` | 同時懲罰他們。關閉則只記入紀錄。 |
| `surgeryDetectionEnabled` | `true` | 阻止不與醫生對話就對帕魯進行手術。 |
| `punishSurgeryExploit` | `true` | 同時懲罰不經醫生就嘗試手術的玩家。關閉則只記入紀錄。 |
| `debugFunctionDetectionEnabled` | `true` | 抓出使用遊戲開發者功能的玩家。 |
| `forgedDamageDetectionEnabled` | `true` | 抓出僅由玩家聲稱的傷害和擊殺。 |
| `pvpDetectionEnabled` | `true` | 抓出在伺服器不允許時對其他玩家及其帕魯造成的傷害。 |
| `liftDetectionEnabled` | `true` | 阻止玩家抱起其他玩家及其帕魯。 |
| `dismantleDetectionEnabled` | `true` | 阻止玩家拆除他人的建築。 |
| `renameDetectionEnabled` | `true` | 阻止玩家重新命名其他玩家。 |
| `doubleLoginDetectionEnabled` | `true` | 拒絕已在伺服器上的帳號再次加入。 |

## 耐力、傷害與彈藥 {#stamina}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | 抓出耐力從不減少的玩家。 |
| `staminaCheatDetectionThresholdSeconds` | `5` | 該情況需持續多少秒才算作弊。 |
| `damageCheatDetectionEnabled` | `true` | 抓出造成超過可能傷害的玩家。 |
| `damageCheatDetectionTolerancePercent` | `25` | 超出可能範圍多少百分比仍予以放行。 |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | 單次打擊最多可為武器威力的幾倍。 |
| `ammoCheatDetectionEnabled` | `true` | 抓出彈藥數量不可能的武器。 |

## 遠距撿取 {#picking-up}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | 阻止玩家從遠處撿取物品。 |
| `antiVacuumMaxPickupDistance` | `800` | 物品在多遠內可以撿起。100 為一公尺。 |
| `antiVacuumBlockAutoPickup` | `true` | 檢查地上的道具。 |
| `antiVacuumBlockRelicObtain` | `true` | 檢查世界中的翠葉鼠雕像。 |
| `antiVacuumBlockNoteObtain` | `true` | 檢查世界中的手記。 |
| `antiVacuumBlockEggPickup` | `true` | 阻止自動撿取帕魯蛋。 |
| `antiVacuumShowBlockMessage` | `true` | 告訴該玩家距離太遠。 |
| `antiVacuumBlockMessage` | 一段文字 | 距離太遠時他們看到的內容。 |

## 誰可以加入 {#joining}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | 只讓白名單上的玩家加入。 |
| `whitelistMessage` | 一段文字 | 不在白名單上的玩家看到的內容。 |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | 拒絕名稱含有這些文字之一的玩家加入。區分大小寫。 |
| `uniquePlayerNames` | `true` | 防止兩名玩家同名，不區分大小寫。用已被使用的名字加入的人，名字後面會加上數字。 |
| `reservedNames` | [清單](moderation.md#names) | 任何玩家都不能使用的名稱，不分大小寫；* 代表任意內容。用這些名稱加入的人會被命名為 Player 加數字。即使沒有此清單，也沒有人能使用 PalDefender 自己的名稱。 |

## 聊天與文字 {#texts}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `language` | `en` | PalDefender 在聊天中及對玩家使用的語言。紀錄檔保持英文。 |
| `chatSenderName` | `PalDefender` | PalDefender 在聊天中使用的名稱。遊戲把 SYSTEM 顯示為藍色，其他名稱顯示為白色；使用其他名稱時，長訊息會分成幾則。 |
| `MOTD` | 三行 | 玩家加入時在聊天中看到的內容，逐行顯示。{PlayerName} 和 {ServerName} 會自動填入。 |
| `bannedChatWords` | `mmoexp`, `mm0exp` | 攔下含有這些詞之一的聊天訊息。遊戲的管理員可以傳送。 |
| `allowWhispers` | `true` | 允許玩家用 /w 互相私訊，用 /r 回覆。管理員可以在歷史記錄中查看。 |
| `hideChatFromOthers` | `true` | 公會聊天、附近玩家聊天和私訊只傳送給可以閱讀的玩家。關閉後，每位玩家的遊戲都會收到全部內容，只是不顯示。 |
| `chatBypassWait` | `true` | 讓玩家想打多快就打多快。關閉則保留遊戲的發言間隔。 |
| `chatMessageMaxLen` | `128` | 聊天中一行的最大長度。PalDefender 會將自己較長的訊息分成數行，且不接受更長的指令。 |

## 聊天中的公告 {#announcements}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `announceConnections` | `false` | 在聊天中公布誰加入和離開。 |
| `announceAdminConnections` | `false` | 管理員加入和離開時也會提示。 |
| `announcePunishments` | `false` | 在聊天中公布誰因作弊被踢出或封鎖。 |
| `announcePlayerDeaths` | `false` | 在聊天中公布誰死亡，以及死亡原因。 |
| `announceOpenOilrigBoxes` | `false` | 在聊天中公布誰開啟了油田要塞的最後一個寶箱。 |
| `announceHelicopterKills` | `false` | 在聊天中公布誰擊落了油田要塞的直升機。 |
| `announcePlayerSummons` | `false` | 在聊天中公布玩家召喚了哪些襲擊頭目。 |
| `announceAdminSummons` | `false` | 在聊天中公布管理員生成了哪些帕魯及其地點。 |
| `announceAdminSummonsKill` | `true` | 在聊天中公布誰擊殺了管理員生成的帕魯。 |

## 遊戲規則 {#rules}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | 停用遊戲選單中的緊急重生。 |
| `palStatsMaxRank` | `-1` | 玩家可將帕魯能力值提升到多高。0 表示完全不行，-1 表示遊戲允許的上限。 |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | 無法在據點工作的帕魯 ID。變種（例如頭目帕魯）需要各自列出。 |
| `oilrigChestLockSeconds` | `300` | 擊落直升機的公會獨享開啟大型鑽油平台最後寶箱的秒數。0 表示不鎖定。 |
| `droppedPalPickupRange` | `99999` | 被丟下的帕魯在多遠內可以撿起。100 為一公尺。 |
| `treeHitPauseSeconds` | `0.1` | 兩次打擊樹木之間需間隔的秒數。 |
| `pvpMaxToBuildingDamage` | `100` | 一次打擊對他人建築造成的最高傷害。0 表示無傷害。 |

## 玩家歷史紀錄 {#history}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | 記錄玩家和管理員的操作。 |
| `keepHistoryDays` :material-key: :material-restart: | `90` | 保留多少天；更舊的會被刪除。0 表示永久保留。 |
| `recordPositions` :material-key: | `true` | 記錄玩家所在的位置，用於地圖上的軌跡和熱度圖。需要開啟歷史紀錄。 |
| `keepPositionsDays` :material-key: :material-restart: | `7` | 玩家位置保留多少天，但不會超過其餘歷史紀錄的保留時間。32 名從不休息的玩家每天約占用 6 MB。 |
| `shareChatHistory` | `true` | 讓每位使用 PalDefender Client 的玩家都能閱讀全域聊天，而不只限管理員。 |
| `shareChatSinceFirstJoin` | `true` | 他們只能閱讀自首次加入以來寫下的內容。 |

## 紀錄檔 {#logs}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `logChat` | `true` | 將聊天記入紀錄。 |
| `logPlayerLogins` | `true` | 將誰加入和離開記入紀錄。 |
| `logPlayerDeaths` | `true` | 將誰死亡以及如何死亡記入紀錄。 |
| `logPlayerBuildings` | `true` | 將玩家建造和拆除的東西記入紀錄。 |
| `logPlayerSummons` | `true` | 將玩家召喚的襲擊頭目記入紀錄。 |
| `logPlayerCaptures` | `true` | 將玩家捕獲的帕魯記入紀錄。 |
| `logCraftings` | `true` | 將玩家製作的東西記入紀錄。 |
| `logTechUnlocks` | `true` | 將玩家解鎖的科技記入紀錄。 |
| `logFleaMarket` | `true` | 將跳蚤市場的買賣記入紀錄。 |
| `logOpenOilrigBoxes` | `true` | 將誰開啟了油田要塞的寶箱記入紀錄。 |
| `logHelicopterKills` | `true` | 將誰擊落了油田要塞的直升機記入紀錄。 |
| `logPlayerDamage` | `false` | 將玩家造成的傷害記入紀錄。資料量很大。 |
| `logSummonDamage` | `true` | 將生成的帕魯造成或承受的每次攻擊寫入單獨的檔案。 |
| `logAllDamage` | `false` | 將任何人受到的每次攻擊寫入單獨的檔案。繁忙的伺服器上資料量很大。 |
| `logPlayerIP` | `true` | 在玩家名稱旁記錄其 IP 位址。 |
| `logPlayerUID` | `false` | 在玩家名稱旁記錄其 PlayerUId。 |
| `savePlayerIPs` | `true` | 將玩家的 IP 位址保存在 Players.json 中。 |
| `logRCON` | `false` | 將經由 RCON 傳來的指令記入紀錄。 |
| `logNetworking` | `false` | 將玩家遊戲向伺服器發出的請求寫入單獨的檔案。資料量很大。 |
| `logNetworkingToConsole` | `true` | 也顯示在伺服器主控台中。 |

## Discord Webhook {#webhooks}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | 空白 | PalDefender 發佈聊天的位置。 |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | 空白 | PalDefender 發佈公會聊天的位置。 |
| `PalWebhooks.webhookURL_Commands` :material-key: | 空白 | PalDefender 發佈指令使用情況的位置。 |
| `PalWebhooks.webhookURL_Deaths` :material-key: | 空白 | PalDefender 發佈死亡訊息的位置。 |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | 空白 | PalDefender 發佈玩家加入和離開的位置。 |
| `PalWebhooks.webhookURL_Summons` :material-key: | 空白 | PalDefender 發佈召喚事件的位置。 |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | 空白 | PalDefender 發佈油田要塞事件的位置。 |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | 空白 | PalDefender 發佈作弊被抓訊息的位置。 |

## 管理員指令 {#commands}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | 只接受來自管理員 IP 位址的聊天管理員指令。 |
| `adminIPs` :material-key: | `127.0.0.1` | 管理員 IP 位址。 |
| `adminAutoLogin` :material-key: | `false` | 讓從管理員 IP 位址加入的人無需密碼即成為遊戲管理員。 |
| `allowGodmodeOnehit` :material-key: | `false` | 處於無敵模式的管理員可一擊斃命。 |
| `preventAdminPasswordInChat` :material-key: | `true` | 攔下含有伺服器管理員密碼的聊天訊息。 |

## 伺服器與 RCON {#server}

| 設定 | 預設值 | 執行內容 |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | PalDefender 無法啟動時停止伺服器，使其絕不在無防護下運作。 |
| `RCONTimeout` | `31` | RCON 連線在多少秒沒有指令後關閉。 |
| `RCONbase64` | `false` | 將透過 RCON 收到、能以 Base64 讀取的內容全部視為 Base64。不開啟時 PalDefender 也能辨識 Base64，因此幾乎不需要。 |

## 每日訊息 {#motd}

`MOTD` 是由多行文字組成的清單。PalDefender 會替換以下字詞：

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## 語言 {#languages}

`language` 可以是以下其中之一：`de`、`en`、`es`、`es-MX`、`fr`、`id`、`it`、`ja`、`ko`、`pl`、`pt-BR`、`ru`、`th`、`tr`、`vi`、`zh-Hans`、`zh-Hant`。

它適用於聊天訊息、指令的回應、踢出和封鎖的原因，以及 REST API。日誌檔案和主控台維持英文，道具和帕魯的名稱也一樣。只要你沒有修改過，PalDefender 就會翻譯自己的預設文字，例如 `MOTD`。
