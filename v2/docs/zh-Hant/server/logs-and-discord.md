# 日誌、歷史紀錄與 Discord

## 紀錄檔 {#logs}

PalDefender 會寫入 `PalDefender/Logs`。以 `log` 開頭的[設定](settings.md#logs)決定要寫入什麼。對召喚出來的帕魯造成的傷害會寫入 `Logs/SummonDamage`。

## 歷史紀錄 {#history}

歷史紀錄會保存玩家做過的事：加入、聊天、指令、捕獲、製作、建造、死亡、交易，以及管理員做過的事。你可以在視窗的 *歷史紀錄* 頁面查看。資料存放在 `PalDefender/History.db`，這是一個 SQLite 資料庫。

![一名玩家的歷史紀錄](../../assets/client/history.png)

| 設定 | 執行內容 |
| --- | --- |
| `keepHistory` | 保存歷史紀錄。 |
| `keepHistoryDays` | 保存幾天。`0` 代表永久。 |
| `recordPositions` | 同時保存玩家去過的地方，供軌跡和熱度圖使用。 |
| `keepPositionsDays` | 這些位置保存幾天。32 名玩家整天移動，每天大約佔 6 MB。 |

寫入指令之前，會先去除其中的密碼。

## Discord {#discord}

PalDefender 可以在你 Discord 的頻道中發送訊息。

1. 在 Discord 中開啟頻道的設定，依序選擇 *Integrations*（整合）和 *Webhooks*（Webhook），然後建立一個新的 Webhook。
2. 複製它的位址。
3. 把它填入 `Config.json` 的 `PalWebhooks`，或視窗中的 *伺服器設定 > Discord Webhook*。

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | 需要什麼 |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` 或 `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[其他的](settings.md#webhooks)不需要額外設定。收不到任何訊息嗎？日誌會說明 Discord 為什麼拒絕訊息。

!!! warning "把這個位址當成密碼看待"
    任何人只要有它，就能在你的頻道發送訊息。視窗絕不會顯示它，只會顯示是否已設定。

## 伺服器當機時 {#crashes}

PalDefender 會在 `PalDefender/Crashes` 建立一個資料夾，裡面有 `Report.txt`：什麼地方當機、版本、已載入的模組，以及日誌的最後幾行。玩家的 id、IP 位址和密碼不會寫入。

需要協助時，請把 `Report.txt` 傳到 [Discord](https://discord.gg/bdTxPbwSEW) 或 [GitHub](https://github.com/Ultimeit/PalDefender/issues)。`Dump.dmp` 是伺服器記憶體的一部分。只能傳給你信任的人。
