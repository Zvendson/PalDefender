# 区域和玩家规则

**区域**是地图上有自己规则的一块范围。**玩家规则**禁止玩家做某些事情，可以在所有地方生效，也可以只在部分区域生效。用窗口创建两者最简单。文件则适合喜欢手动编辑的人。

## 区域 {#zones}

![区域及其规则](../../assets/client/zones.png)

| 规则 | 执行内容 |
| --- | --- |
| *任何人都不能建造* | 那里已有的建筑会保留。 |
| *保护他人的建筑* | 玩家无法破坏其他公会的建筑。 |
| PvP | 与服务器其他地方相同、在此禁止，或只允许在此进行。仅在开启 PvP 的服务器上有意义。 |
| 谁可以进入 | 任何人都不能进入，或只允许特定等级的玩家进入。其他人会先收到警告，然后损失生命值或被传送出去。 |
| 消息 | 玩家进入和离开时看到的内容。 |

绘制方法见[地图](../client/map.md#zones)页面。每台服务器最多可以有 100 个区域。地下城和竞技场战斗中的玩家不受影响。

一些创意：

- **安全的出生点**：任何人都不能建造，禁止 PvP。
- **竞技场**：只允许在此进行 PvP。
- **新手区域**：仅限 20 级及以下。
- **封闭的活动区域**：在你停用该区域之前，任何人都不能进入。

??? note "文件 Zones.json"
    文件更改后，PalDefender 会在几秒内重新读取。坐标与游戏地图中的一致。多边形区域使用 `"Corners": [[x, y], [x, y], [x, y]]`，而不是 `Center` 和 `Radius`。

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` 可以是 `AsServer`、`Forbidden` 或 `OnlyHere`。
    - `Penalty` 可以是 `Damage`（每隔 `EverySeconds` 扣除 `Percent` 的生命值）、`SendOut`（将玩家传送出去）或 `Warn`。它在 `GraceSeconds` 之后开始生效。

## 玩家规则 {#player-rules}

![一条关于武器的规则](../../assets/client/player-rules.png)

一条规则可以禁止以下一项：

| 内容 | 注意事项 |
| --- | --- |
| 建筑 | 玩家之前建造的内容会保留。 |
| 学习科技 | 如果你愿意，也可以让玩家失去之前学会的科技。规则移除后，这些科技不会归还。 |
| 使用武器战斗 | 武器仍可射击，但不会造成伤害。 |
| 屠宰帕鲁 | |
| 更改自己的名字 | |
| 给帕鲁改名 | |

对于前三项，你可以从列表中选择具体内容，也可以全部禁止。规则可以只在部分区域生效，但科技和名字除外。它也可以排除某些身份组：创建一个没有任何权限的身份组，就能让部分玩家比其他人多一些自由。

??? note "文件 PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` 可以是 `Build`、`Learn`、`Attack`、`Butcher`、`Rename` 或 `RenamePals`。
    - `Things` 是 id 列表，`*` 代表任意字符。武器的每种品质都有各自的 id。
    - `Zones` 是区域的编号。留空表示所有地方。
    - `"AlsoLearned": true` 还会移除玩家之前学会的科技。这样的规则必须写明具体科技。

## 规则与管理员 {#bypass}

规则对管理员同样有效。拥有 `Zones.Bypass` 或 `Rules.Bypass` 权限的管理员，可以在聊天中输入 `/bypass`，让规则对自己失效，再次输入则恢复。每次加入时，绕过状态都会重新关闭。
