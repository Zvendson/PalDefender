# 所有檔案

PalDefender 保存的一切都在 `PalDefender` 資料夾：Windows 上位於 `Pal/Binaries/Win64`，Linux 上位於 `Pal/Binaries/Linux`。

| 檔案或資料夾 | 內容 |
| --- | --- |
| `Config.json` | [設定](settings.md) |
| `AdminClient.json` | [身分組](roles.md)、管理員、邀請和伺服器的金鑰。絕不要分享它。 |
| `AdminClientOwnerPassword.txt` | 第一位擁有者的一次性密碼，使用後就會移除 |
| `Banlist.json` | [封鎖](moderation.md#bans) |
| `WhiteList.json` | [白名單](moderation.md#whitelist) |
| `Moderation.json` | 已儲存的原因、備註和警告 |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | 檢舉、團隊聊天，以及給離線玩家的禮物 |
| `Players.json` | 所有曾經加入的玩家，包含名稱、IP 位址和遊玩時間。關閉 `savePlayerIPs` 後不會記錄位址。 |
| `Zones.json`, `PlayerRules.json` | [區域與玩家規則](zones-and-rules.md) |
| `Events.json` | [活動](events.md) |
| `Kits.json` | [禮包](../client/creative.md#kits) |
| `Undo.json` | 管理員最近給予和刪除的東西 |
| `History.db` | [歷史紀錄](logs-and-discord.md#history) |
| `StoredBases/` | [已儲存的據點](bases.md) |
| `DeletedBases/` | 每個被摧毀的據點裡有什麼，供你查閱 |
| `Pals/Templates/` | [帕魯範本](pal-templates.md) |
| `Pals/Summons/` | [召喚](summons.md) |
| `Pals/ImportRules/` | [匯入規則](import-rules.md) |
| `Pals/Deleted/` | 管理員刪除的每隻帕魯的副本 |
| `RESTAPI/` | [REST API](../api/index.md) 的設定和權杖 |
| `Logs/` | [日誌檔案](logs-and-discord.md#logs) |
| `Crashes/` | 每次[當機](logs-and-discord.md#crashes)的報告 |

## 手動編輯 {#editing}

- 修改 `Config.json`、`WhiteList.json` 或 `Banlist.json` 後，請輸入 `/reloadcfg`。
- `Zones.json`、`PlayerRules.json`、`Events.json` 和 `Moderation.json` 會自動重新讀取。
- 如果檔案有錯，PalDefender 會寫在日誌中，沿用原本的內容，而且不會覆寫你的檔案。

## 備份 {#backups}

偶爾複製整個資料夾，最好在伺服器關閉時進行。它與伺服器的世界是一組的：已儲存的據點、禮物和復原在另一個世界都無法使用，只有[據點的副本](bases.md#copy)例外。
