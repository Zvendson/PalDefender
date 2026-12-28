# 从版本 1 升级到 2.0

PalDefender 2.0 会沿用你在 1.10 版本中的设置、封禁、白名单、模板和导入规则。有两件事可能需要你手动处理：使用 REST API 的工具，以及使用过作弊的管理员。

## 更新之前 {#before-you-update}

1. 如果你的版本早于 1.10，请先启动一次 1.10.2。只有这个版本会转换最旧的设置。
2. 备份 `PalDefender` 文件夹。如果你想退回旧版本，就会需要它。
3. 更新使用 REST API 的工具，见下文。

## 自动迁移的内容 {#what-moves-by-itself}

首次启动时会读取旧名称，并保存新名称：

| 旧名称 | 新名称 |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled`（含义相反） |
| `dontAnnounceAdminConnections` | `announceAdminConnections`（含义相反） |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [玩家规则](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | [Game admin](roles.md#game-admin) 身份组 |

以 `antiDupe` 开头的设置，以及 `pvpMaxToPalDamage` 和 `pveMaxToPalBanThreshold` 早已不起作用，现在已经移除。

## 管理员 {#admins}

用 `/AdminPassword` 登录的玩家现在拥有 `Game admin` 身份组。PalDefender 会根据你的旧设置为它配置权限，让这些玩家仍能做以前可以做的事。有自己的身份组的人，只能做该身份组允许的事。

## REST API {#rest-api}

旧地址已经移除。每个旧地址都有对应的新地址，参见[从版本 1 迁移](../api/moving.md)。带有 `REST.*` 的令牌现在能做的事可能比以前多得多，所以请检查你的令牌。

## 退回旧版本 {#going-back}

停止服务器，放回旧文件和你备份的 `PalDefender` 文件夹，然后启动服务器。[版本 1 的 Wiki](https://ultimeit.github.io/PalDefender/) 仍可在线阅读。
