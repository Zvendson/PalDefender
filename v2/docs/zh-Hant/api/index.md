# REST API

有了 REST API，你自己的程式就能做到視窗能做的一切：顯示誰在線上的網站、可以封鎖玩家的 Discord 機器人、發送道具的商店。

## 啟用 {#start}

1. 開啟 `PalDefender/RESTAPI/RESTConfig.json`，把 `"Enabled"` 設為 `true`。
2. 建立權杖，方法見下文。
3. 重新啟動伺服器。日誌會顯示 `Running PalDefender RESTAPI on port 17993`。

| 欄位 | 預設值 | 執行內容 |
| --- | --- | --- |
| `Enabled` | `false` | 啟用 API。 |
| `Address` | `0.0.0.0` | 可以從哪裡連線。`127.0.0.1` 代表只有這台機器本身。 |
| `Port` | `17993` | 連接埠 |
| `LogConsole` | `false` | 在主控台顯示請求。 |
| `DefaultPermissions` | 無 | 沒有權杖的請求可以做什麼。最好留空。 |
| `Cors` | 全部 | 哪些網站可以從瀏覽器使用 API |

!!! danger "不要把這個連接埠開放到網際網路"
    API 沒有加密。如果你的程式在同一台機器上執行，請把 `Address` 設為 `127.0.0.1`。如果需要從外部使用，請在前面架設支援 HTTPS 的反向代理，例如 Caddy 或 nginx。

## 權杖 {#tokens}

`PalDefender/RESTAPI/Tokens` 裡的每個檔案都是一個權杖，`TokenExample.json` 除外。複製這個檔案，為副本取另一個名稱，然後修改內容：

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

為每個程式各建立一個權杖。權杖的名稱會出現在歷史紀錄中，所以你看得出是哪個程式做了什麼。`/reloadcfg` 會重新讀取權杖。

## 權限 {#permissions}

位址的權限是 `REST.` 加上位址的兩個部分：`players/give-item` 需要 `REST.Players.GiveItem`，`guilds/set-rank` 需要 `REST.Guilds.SetRank`。`REST.Players.*` 允許整個群組，`REST.*` 則允許一切。

以下位址的權限名稱不同：

| 位址 | 權限 |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` 加上類型，例如 `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

若要變更只有擁有者能改的設定，權杖還需要 `REST.OwnerSettings`。若要儲存活動，則需要其中每個步驟的權限。

## 請求 {#request}

所有位址都在 `/v1/pdapi/` 之下。每次請求都要附上權杖：

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **讀取**用 `GET`，欄位放在位址裡：`?Player=steam_76561190000000000&Part=Items`。[所有讀取用的位址](reading.md)
- **執行動作**用 `POST`，欄位以 JSON 傳送。[所有動作用的位址](actions.md)

## 回應 {#answer}

成功時：

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

失敗時：

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

讓你的程式判斷 `Code`。`Message` 是給人看的，使用伺服器的語言。

| 狀態 | 意義 |
| --- | --- |
| `400` | 請求有誤，或無法執行。`Message` 會說明原因。 |
| `401` | 權杖不明。 |
| `403` | 權杖沒有這項權限。`Message` 會指出是哪一項。 |
| `404` | 沒有這個位址。 |

`SERVER_STARTING` 表示世界還沒準備好。`REQUEST_TIMEOUT` 會說明請求是已經放棄，還是仍可能執行。
