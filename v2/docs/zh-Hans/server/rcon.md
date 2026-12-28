# RCON

PalDefender 会将自己的[命令](commands.md)添加到游戏的 RCON 中。任何 RCON 程序都可以使用。

## 启用 {#turn-it-on}

RCON 是 Palworld 自带的功能。在 `PalWorldSettings.ini` 中设置 `RCONEnabled=True`，选定一个 `AdminPassword`，然后重启服务器。端口为 `25575`，除非你更改了 `RCONPort`。

!!! danger "绝不要把 RCON 端口开放到互联网"
    RCON 没有加密，任何知道密码的人都可以执行所有操作。请只在本机、家庭网络或通过 VPN 使用。

## 使用 {#use-it}

- 发送命令时不加斜杠：`kick steam_76561190000000000 "Spamming"`
- `getrconcmds` 会列出所有命令，以及每个命令需要多少个参数。
- 每个命令只会返回一条响应。`version` 和其他一些命令以 JSON 格式返回。
- RCON 可以执行所有操作。身份组只在聊天、窗口和 REST API 中有效。

## 文字出现乱码 {#base64}

有些 RCON 程序会损坏 `ä`、`я` 或 `漢` 这类字符。请用 Base64 发送这样的命令。PalDefender 会自动识别，并同样以 Base64 响应。普通命令仍可同时使用。

`RCONbase64` 几乎用不到：它是为那些用 Base64 发送很短的非命令文本的程序准备的。

## 更好的选择：REST API {#better-the-rest-api}

对于你自己的工具，[REST API](../api/index.md) 是更好的选择。它可以为每个程序提供单独的令牌，有权限控制，响应也便于程序读取。
