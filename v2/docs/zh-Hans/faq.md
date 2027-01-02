# 常见问题

## 常规 {#general}

??? question "我的玩家需要安装什么吗？"
    不需要。PalDefender 在服务器上运行。Steam、Xbox、PlayStation 和 Mac 玩家都照常加入。只有想使用窗口的管理员才需要安装客户端。

??? question "选择版本 1.10.2 还是版本 2？"
    如果你的服务器必须稳定运行，请使用 1.10.2。如果你想要管理员窗口、身份组或活动，并且能接受一些错误，请使用版本 2。

??? question "要花多少钱？"
    完全免费。如果你喜欢它，可以在 [Ko-fi](https://ko-fi.com/T6T014OZZB) 上支持我们。

??? question "支持跨平台联机吗？"
    支持。PalDefender 对所有平台的玩家一视同仁。唯一的区别是：只有 Steam 玩家可以通过账号直接获得身份组。其他玩家使用一次性密码或自己的密码。

??? question "单人游戏或从游戏内开房时能用吗？"
    不能。它需要专用服务器。

??? question "会让服务器变慢吗？"
    你应该感觉不到。历史记录和文件的写入与游戏分开进行，服务器无需等待磁盘。只有 `logAllDamage` 这类详细日志会写入大量内容。

??? question "能与 UE4SS 和其他模组一起使用吗？"
    可以，PalDefender 在 Windows 上能与 UE4SS 同时运行。如果出现问题，请先让服务器只运行 PalDefender，再逐个添加模组。

??? question "PalDefender 会收集数据吗？"
    它会告诉我们有一台服务器正在运行，以及服务器的版本信息和玩家数量。它绝不会发送名字、id、IP 地址或聊天内容。参见[它会发送什么](server/index.md#privacy)。

## 安装 {#installing}

??? question "怎么知道它正在运行？"
    控制台会显示 `PalDefender Anti Cheat v2.0.0 loaded!`，并且服务器程序旁边会有 `PalDefender` 文件夹。

??? question "没有 PalDefender 文件夹。"
    在 Windows 上，请检查 `PalDefender.dll` 和 `d3d9.dll` 这两个文件是否都在 `Pal/Binaries/Win64` 中，以及是否被杀毒软件移走。在 Linux 上，请检查 `LD_PRELOAD` 中的完整路径，以及服务器是否有权写入 `Pal/Binaries/Linux`。

??? question "服务器启动时崩溃。"
    1. 移除所有其他模组，然后重试。
    2. 检查 PalDefender 是否为最新版本，并且与游戏版本匹配。
    3. 在 Windows 上，安装 [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)。
    4. 重命名 `PalDefender` 文件夹，然后再次启动。如果这样就正常了，说明问题出在你的某个文件上。
    5. 在 [Discord](https://discord.gg/bdTxPbwSEW) 上提问，并附上 `PalDefender/Crashes` 中的 `Report.txt`。

??? question "Palworld 更新了，该怎么办？"
    更新服务器之前，请先查看 PalDefender 是否有新版本。旧版本可能无法在新版游戏中启动，默认情况下，服务器会因此停止，而不是在没有保护的状态下运行。客户端也需要新版本。

??? question "我的服务商不让我上传 DLL 文件。"
    请询问他们的客服是否允许使用模组。在我们的[合作伙伴](partnerships.md)那里，你可以访问服务器的所有文件。

## 管理员和身份组 {#admins}

??? question "我弄丢了所有者的初始密码。"
    只要服务器还没有所有者，每次启动都会生成新密码。请查看控制台、日志或 `PalDefender/AdminClientOwnerPassword.txt`。

??? question "别人成了所有者，或者我丢失了密钥。"
    停止服务器，删除 `PalDefender/AdminClient.json` 中 `Admins` 下错误或旧的所有者，然后启动服务器。没有所有者时，服务器会生成新的一次性密码。

??? question "我的管理员命令因白名单而被拒绝。"
    游戏的管理员密码只能从 `adminIPs` 中的地址使用。在 `Config.json` 中加入你的地址，然后通过 RCON 发送 `/reloadcfg`，或重启服务器。你也可以关闭 `useAdminWhitelist`，但这样一来，任何知道密码的人都能成为管理员。更好的办法是给自己一个[身份组](server/roles.md)。

??? question "没有客户端的管理员可以使用命令吗？"
    可以。有身份组的管理员可以在聊天中输入命令。如果身份组要求输入密码，可以用 `/login` 登录。

??? question "为什么命令提示我的身份组不允许？"
    每个命令都需要相应的权限。[命令列表](server/commands.md)中写明了需要哪一项，所有者可以在你的身份组中勾选它。

??? question "应该使用玩家的哪个 id？"
    使用 UserId，例如 `steam_76561190000000000`。`/iwantplayerlist` 会在游戏的玩家列表中显示 id。在窗口中，直接点击名字即可。

## 作弊和封禁 {#cheats}

??? question "我误封了别人。"
    在 *封禁* 页面解除，或输入 `/unban <player>`。如果是 IP 封禁，请输入 `/unbanip <address>`。

??? question "我把自己封禁了。"
    通过 RCON 解除，或停止服务器并删除 `PalDefender/Banlist.json` 中你的条目。

??? question "正常玩家被踢出了。"
    延迟和模组可能看起来像作弊。请查看检测到了什么，然后关闭或放宽相应的检查，参见[误踢](server/moderation.md#false)。也请把情况告诉我们。

??? question "如何只观察而不处罚任何人？"
    关闭 `shouldWarnCheaters`、`shouldKickCheaters`、`shouldBanCheaters` 和 `shouldIPBanCheaters`。PalDefender 仍会阻止作弊并写入日志。

??? question "怎样试一试？"
    输入 `/imcheater`。它会演示你的服务器如何处理作弊者。如果你是管理员，则只会收到提示。

??? question "管理员也会被检测到吗？"
    作弊会被阻止，但检查绝不会踢出或封禁管理员。其他管理员会收到通知。你可以允许某个身份组使用个别作弊，参见[管理员的作弊](server/roles.md#cheats)。

## 世界 {#world}

??? question "据点被摧毁了，能恢复吗？"
    如果是管理员摧毁的：可以，[一键](server/bases.md#put-back)即可恢复。如果是袭击或玩家自己造成的：只有之前有人保存过才行，否则你需要世界的备份。

??? question "可以搬迁据点吗？"
    可以。先保存据点，在新地点放置一个[副本](server/bases.md#copy)，再摧毁旧据点。帕鲁不会随副本一起转移。

??? question "如何禁止某项科技或某种武器？"
    使用[玩家规则](server/zones-and-rules.md#player-rules)。

??? question "我的活动为什么没有执行？"
    查看 *活动* 页面的列表：上面会显示下次执行的时间和上次执行的结果。常见原因是在线玩家太少，或者活动已经结束。你可以用 *立即执行* 试一下。

??? question "我的活动时间不对。"
    在窗口中，你输入的是自己电脑的时间。在 `Events.json` 文件中，每日时间以服务器的时钟为准，通常是 UTC。

??? question "我的模板或召唤不起作用。"
    文件必须是有效的 JSON，放在正确的文件夹中，并且 id 必须完全准确。日志会指出哪里有错。参见[模板](server/pal-templates.md#help)和[召唤](server/summons.md#check)。

## 窗口 {#client}

??? question "快捷键没反应，为什么？"
    只有服务器运行 PalDefender 并启用了其中的管理员客户端功能，而且你是那里的管理员或服务器接受密码登录时，窗口才会打开。在其他情况下，该按键仍由游戏使用。参见[登录](client/sign-in.md#no-window)。

??? question "每次都要输入密码吗？"
    不用。客户端会在本机生成自己的密钥，服务器会记住它。之后加入时自动登录。

??? question "我同时用 Steam 版和 Xbox 应用版游戏。"
    客户端在两者中都能运行。对服务器而言这是两个账号，因此各有自己的密钥，需要各自的邀请。

??? question "玩家能看出我在用它吗？"
    窗口只在你的电脑上绘制。你用它做的操作由服务器执行，PalDefender 会记入历史记录，其他管理员可以查看。

??? question "游戏更新后窗口不见了。"
    客户端只在它支持的游戏版本中启动。请获取最新版本；游戏目录旁的 PalDefenderClient.log 会列出支持的版本。

??? question "可以用手柄操作吗？"
    可以，参见[手柄](client/settings.md#controller)。

??? question "PlayStation 或 Xbox 主机上有这个窗口吗？"
    没有，主机不能运行模组。主机上的管理员可以在聊天中使用命令。

??? question "设置保存在哪里？"
    保存在 PalDefenderClient.json 中，位于 PalDefenderClient.dll 旁边。删除该文件即可重新开始。

## 程序 {#programs}

??? question "REST API 返回 401 或 403。"
    `401`：令牌无效。请检查 `Authorization: Bearer <token>` 这一行，并确认文件名不是 `TokenExample.json`。`403`：令牌没有所需的权限，响应中会指出需要哪一项。

??? question "我的程序在 2.0 版本后无法使用。"
    地址已经更改。参见[从版本 1 迁移](api/moving.md)。

??? question "通过 RCON 发送的文字出现乱码。"
    请用 Base64 发送命令，参见 [RCON](server/rcon.md#base64)，或使用 [REST API](api/index.md)。

??? question "Discord 没有收到任何消息。"
    请检查 Webhook 的地址，以及对应的公告是否已开启。参见 [Discord](server/logs-and-discord.md#discord)。日志会说明 Discord 拒绝消息的原因。

## 帮助 {#help}

??? question "在哪里可以获得帮助？"
    在我们的 [Discord](https://discord.gg/bdTxPbwSEW) 上。请告诉我们 PalDefender 和游戏的版本、你做了什么、发生了什么，并附上 `PalDefender/Logs` 中最新的文件。

??? question "在哪里报告错误或新的作弊手段？"
    在 [GitHub](https://github.com/Ultimeit/PalDefender/issues) 上。如果可能被他人滥用，请改为在 Discord 上私信版主。
