# 玩家與管理

封鎖、警告、檢舉、白名單、名稱和聊天。全部都可以在[視窗](../client/moderation.md)中操作，也可以用[指令](commands.md)或 [REST API](../api/index.md)。

## 封鎖 {#bans}

![誰被封鎖、到什麼時候](../../assets/client/bans.png)

- 封鎖可以是永久的，也可以在你選擇的時間後結束：`/tempban <player> 7d Griefing`
- 玩家嘗試加入時，會看到原因和結束時間。
- IP 封鎖也會擋下使用同一位址的其他人，例如家人。建議優先封鎖帳號。
- 封鎖記錄在 `PalDefender/Banlist.json`。已到期的封鎖會留在裡面，標示為停用。

## 警告與備註 {#warnings}

警告會顯示給玩家，可以是立即顯示，或在下次加入時顯示。備註只給管理員看。兩者都會保留在玩家的個人檔案中。

累積一定次數的警告後，伺服器可以自動採取行動：

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

在這個例子中，第二次警告會踢出，第三次會封鎖一天。`0` 會關閉此功能。撤回的警告不再計算。

## 檢舉 {#reports}

每位玩家都可以在聊天中輸入 `/report <player> <reason>`：每分鐘一次，每人最多三件未結案的檢舉。管理員會在 *管理* 中看到檢舉，並收到通知。`allowPlayerReports` 可以關閉此功能。

![玩家的檢舉](../../assets/client/moderation.png)

## 白名單 {#whitelist}

開啟 `useWhitelist` 後，只有名單上的玩家可以加入。項目可以是 UserId、IP 位址，或 `192.0.2.*` 這樣的範圍。`whitelistMessage` 是其他人會看到的內容：可以把你的 Discord 寫在這裡。

![白名單](../../assets/client/whitelist.png)

!!! tip "別把自己鎖在外面"
    開啟白名單之前，先把自己加進去。

## 名稱 {#names}

| 設定 | 執行內容 |
| --- | --- |
| `bannedNames` | 名稱中含有這類文字的玩家無法加入。 |
| `reservedNames` | 任何人都不能使用的名稱，例如 `Admin` 或 `Moderator`。`Adm1n` 之類的相似名稱也算在內。`*` 代表任意文字。有身分組的管理員可以使用這些名稱。 |
| `uniquePlayerNames` | 不會有兩名玩家使用相同的名稱。第二名玩家的名稱會加上數字。 |

沒有人會因為保留名稱而無法加入：他們會改稱為 `Player` 加上數字。`PalDefender` 和 `SYSTEM` 這兩個名稱永遠保留。

## 聊天 {#chat}

- **私人訊息**：`/w <player> <message>` 和 `/r <message>`。管理員可以在歷史紀錄中看到。`allowWhispers` 可以關閉私人訊息。
- **誰會收到訊息**：Palworld 會把每則訊息傳到每個人的遊戲，只在那裡把它隱藏起來。開啟 `hideChatFromOthers` 後，公會聊天、附近聊天和私人訊息就只會傳給該收到的人。
- **字詞**：含有任何 `bannedChatWords` 的訊息不會送出。
- **PalDefender 的名稱**：`chatSenderName` 是它發言時使用的名稱。
- **視窗中的聊天**：`shareChatHistory` 讓每位有 Client 的玩家都能閱讀過去的全域聊天。

## 無故被踢出？ {#false}

延遲和其他模組看起來可能像作弊。如果玩家沒有作弊，卻一再被抓到：

1. 在 *可疑玩家* 或日誌中查看是哪一項檢查。
2. 在[設定](settings.md#checks)中找到它的開關，將它關閉，或放寬限制。
3. 在 [Discord](https://discord.gg/bdTxPbwSEW) 告訴我們，並附上日誌中的相關內容。
