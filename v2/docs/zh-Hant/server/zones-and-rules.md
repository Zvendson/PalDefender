# 區域與玩家規則

**區域**是地圖上有自己規則的一塊地方。**玩家規則**禁止玩家做某些事，可以適用於所有地方，或只適用於某些區域。用視窗建立兩者最簡單。檔案則適合喜歡手動編輯的人。

## 區域 {#zones}

![區域及其規則](../../assets/client/zones.png)

| 規則 | 執行內容 |
| --- | --- |
| *任何人都不能建造* | 那裡已有的建築會保留。 |
| *保護他人的建築* | 玩家無法破壞其他公會的建築。 |
| PvP | 與伺服器其他地方相同、在這裡禁止，或只在這裡允許。只有在開啟 PvP 的伺服器上才有意義。 |
| 誰可以進入 | 任何人都不能進入，或只有特定等級的玩家能進入。其他人會先收到警告，然後損失生命值或被傳送出去。 |
| 訊息 | 玩家進入和離開時看到的內容。 |

如何繪製區域，請見[地圖](../client/map.md#zones)頁面。一台伺服器最多可以有 100 個區域。地下城和競技場戰鬥中的玩家不受影響。

一些點子：

- **安全的出生點**：任何人都不能建造，禁止 PvP。
- **競技場**：只有這裡能 PvP。
- **新手專區**：最高只到 20 級。
- **封閉的活動場地**：在你關閉該區域之前都不開放。

??? note "Zones.json 檔案"
    檔案變更後，PalDefender 會在幾秒內重新讀取。座標與遊戲地圖上的相同。多邊形範圍用 `"Corners": [[x, y], [x, y], [x, y]]` 取代 `Center` 和 `Radius`。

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
    - `Penalty` 可以是 `Damage`（每隔 `EverySeconds` 扣除生命值的 `Percent`）、`SendOut`（傳送出去）或 `Warn`。它會在 `GraceSeconds` 之後開始。

## 玩家規則 {#player-rules}

![關於武器的規則](../../assets/client/player-rules.png)

每條規則可以禁止以下其中一項：

| 內容 | 補充說明 |
| --- | --- |
| 建築 | 玩家先前建造的東西會保留。 |
| 學習科技 | 如果你願意，玩家也會失去先前學會的科技。即使規則移除，也不會還給他們。 |
| 使用武器戰鬥 | 武器仍可發射，但不會造成傷害。 |
| 屠宰帕魯 | |
| 變更自己的名字 | |
| 幫帕魯改名 | |

前三項可以從清單中選擇東西，或禁止全部。規則可以只在某些區域有效，但科技和名稱除外。規則也可以排除某些身分組：你可以建立沒有任何權限的身分組，只用來讓部分玩家能做的事比其他人多。

??? note "PlayerRules.json 檔案"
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
    - `Things` 是 id，`*` 代表任意字元。武器的每種品質都有各自的 id。
    - `Zones` 是區域的編號。留空代表所有地方。
    - `"AlsoLearned": true` 也會移除玩家先前學會的科技。這種規則必須指明是哪些科技。

## 規則與管理員 {#bypass}

規則對管理員同樣有效。有 `Zones.Bypass` 或 `Rules.Bypass` 的管理員，可以在聊天中輸入 `/bypass` 讓規則對自己失效，再輸入一次就會恢復。每次加入時，規則都會恢復生效。
