# RCON

PalDefender 會把自己的[指令](commands.md)加進遊戲的 RCON。任何 RCON 程式都能使用。

## 啟用 {#turn-it-on}

RCON 是 Palworld 本身的功能。在 `PalWorldSettings.ini` 中設定 `RCONEnabled=True`，選擇一組 `AdminPassword`，然後重新啟動伺服器。連接埠是 `25575`，除非你變更 `RCONPort`。

!!! danger "絕不要把 RCON 連接埠開放到網際網路"
    RCON 沒有加密，知道密碼的人什麼都能做。請只在機器本身、你的家用網路，或透過 VPN 使用。

## 使用方法 {#use-it}

- 傳送指令時不加斜線：`kick steam_76561190000000000 "Spamming"`
- `getrconcmds` 會列出所有指令，以及每個指令需要幾個字詞。
- 每個指令都只會送回一則回應。`version` 和其他幾個指令以 JSON 回應。
- RCON 什麼都能做。身分組只在聊天、視窗和 REST API 中有效。

## 文字變成亂碼 {#base64}

有些 RCON 程式會損壞 `ä`、`я` 或 `漢` 之類的文字。請以 Base64 傳送這類指令。PalDefender 會自動辨識，並同樣以 Base64 回應。一般指令仍可同時使用。

幾乎用不到 `RCONbase64`：它是給某些程式用的，這些程式會以 Base64 傳送不是指令的極短文字。

## 更好的選擇：REST API {#better-the-rest-api}

如果是你自己的工具，[REST API](../api/index.md) 是更好的選擇。它為每個程式提供各自的權杖，也有權限控管，回應也方便程式讀取。
