# REST API

有了 REST API，窗口能做的事，你自己的程序也都能做：显示在线玩家的网站、执行封禁的 Discord 机器人、发放道具的商店等。

## 启用 {#start}

1. 打开 `PalDefender/RESTAPI/RESTConfig.json`，将 `"Enabled"` 设为 `true`。
2. 创建令牌，方法见下文。
3. 重启服务器。日志中会显示 `Running PalDefender RESTAPI on port 17993`。

| 字段 | 默认值 | 执行内容 |
| --- | --- | --- |
| `Enabled` | `false` | 启用 API。 |
| `Address` | `0.0.0.0` | 可以从哪里访问 API。`127.0.0.1` 表示只能从本机访问。 |
| `Port` | `17993` | 端口 |
| `LogConsole` | `false` | 在控制台中显示请求。 |
| `DefaultPermissions` | 无 | 不带令牌的请求可以做什么。最好留空。 |
| `Cors` | 全部 | 哪些网站可以在浏览器中使用 API |

!!! danger "不要把端口开放到互联网"
    API 没有加密。如果你的程序在同一台机器上运行，请将 `Address` 设为 `127.0.0.1`。如果需要从外部访问，请在前面架设支持 HTTPS 的反向代理，例如 Caddy 或 nginx。

## 令牌 {#tokens}

`PalDefender/RESTAPI/Tokens` 中的每个文件都是一个令牌，`TokenExample.json` 除外。复制这个文件，给副本换个名字，然后修改内容：

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

请为每个程序单独创建令牌。令牌的名字会出现在历史记录中，这样你就能看出是哪个程序做了什么。`/reloadcfg` 会重新读取令牌。

## 权限 {#permissions}

地址对应的权限由 `REST.` 加上地址的两个部分组成：`players/give-item` 需要 `REST.Players.GiveItem`，`guilds/set-rank` 需要 `REST.Guilds.SetRank`。`REST.Players.*` 允许整组操作，`REST.*` 允许所有操作。

以下地址的权限名称不同：

| 地址 | 权限 |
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
| `messages/send-as` | `REST.Messages.Send.` 加上消息类型，例如 `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

要修改只有所有者才能更改的设置，令牌还需要 `REST.OwnerSettings`。要保存活动，令牌需要其中每个步骤的权限。

## 发送请求 {#request}

所有地址都位于 `/v1/pdapi/` 之下。每次请求都要附上令牌：

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **读取**使用 `GET`，字段写在地址中：`?Player=steam_76561190000000000&Part=Items`。[所有读取地址](reading.md)
- **执行操作**使用 `POST`，字段以 JSON 格式发送。[所有操作地址](actions.md)

## 响应 {#answer}

成功时：

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

失败时：

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

让你的程序判断 `Code`。`Message` 是给人看的，使用服务器的语言。

| 状态码 | 含义 |
| --- | --- |
| `400` | 请求有误，或者操作无法完成。具体原因见 `Message`。 |
| `401` | 令牌无效。 |
| `403` | 令牌没有所需的权限。`Message` 会指出是哪一项。 |
| `404` | 没有这个地址。 |

`SERVER_STARTING` 表示世界尚未准备好。`REQUEST_TIMEOUT` 会说明请求是已经放弃，还是仍有可能执行。
