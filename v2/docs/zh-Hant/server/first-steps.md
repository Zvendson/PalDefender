# 第一步

從第一次啟動開始，PalDefender 就會保護你的伺服器。以下步驟大約需要十分鐘，能讓你掌控它。

## 1. 成為擁有者 {#1-become-the-owner}

只要伺服器還沒有擁有者，每次啟動都會在主控台顯示一次性密碼：

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

密碼也在 `PalDefender/AdminClientOwnerPassword.txt` 檔案中。

1. 在你的遊戲中[安裝 PalDefender Client](../client/installation.md)。
2. 加入你的伺服器，然後按 `Insert`。
3. 輸入密碼。現在你就是擁有者了，以後每次加入都會自動登入。

!!! warning "不要告訴別人"
    最先輸入這組密碼的人就會成為擁有者。密碼使用過後就會失效；在那之前，每次啟動都會產生新的密碼。

不想用視窗？用遊戲本身的 `/AdminPassword` 登入，然後在聊天中使用[指令](commands.md)。請先把你的 IP 位址加入 `adminIPs`，請見下一個步驟。

## 2. 查看設定 {#2-look-at-the-settings}

在視窗中開啟 *伺服器設定*，或用編輯器開啟 `PalDefender/Config.json`。先看看這些：

| 設定 | 原因 |
| --- | --- |
| `language` | PalDefender 對玩家使用的語言 |
| `MOTD` | 玩家加入時看到的內容 |
| `shouldKickCheaters`, `shouldBanCheaters` | 作弊者會受到什麼處置 |
| `useWhitelist` | 是否只有名單上的玩家可以加入 |
| `adminIPs`, `useAdminWhitelist` | 遊戲的管理員密碼可以從哪些 IP 位址使用 |
| `PalWebhooks` | 把哪些事傳到你的 Discord |

視窗會立即儲存變更。如果改的是檔案，請在修改後輸入 `/reloadcfg`。

![視窗中的伺服器設定](../../assets/client/server-settings.png)

## 3. 加入你的團隊 {#3-bring-in-your-staff}

在 *管理員* 頁面，*邀請他人* 會為某個身分組產生一次性密碼。版主和檢視者各有自己的身分組，你可以修改它們，或建立新的。請見[身分組](roles.md)。

## 4. 打造你的世界 {#4-shape-your-world}

- 用[區域](zones-and-rules.md)保護出生點或市集。
- 用[玩家規則](zones-and-rules.md#player-rules)禁止武器、建築或科技。
- 用[活動](events.md)安排週末的頭目。
- 用 [Webhook](logs-and-discord.md#discord) 讓 Discord 知道發生了什麼事。

## 5. 知道如何還原 {#5-know-how-to-go-back}

- 管理員給予和刪除的東西可以[復原](../client/moderation.md#undo)。
- 管理員摧毀的據點可以[復原](bases.md)。
- PalDefender 不能取代世界的備份。請保留遊戲或主機商的備份。
