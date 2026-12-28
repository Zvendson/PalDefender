# 身分組與權限

身分組決定管理員能做什麼：不論是在視窗中或用聊天指令，都不能超出這個範圍。伺服器會檢查每一個動作。

![伺服器的管理員和身分組](../../assets/client/admins.png)

## 身分組 {#roles}

| 身分組 | 對象 |
| --- | --- |
| `Owner` | 你自己。什麼都能做。它無法變更，而且伺服器永遠會保留一位擁有者。 |
| `Admin` | 你信任的人。幾乎什麼都能做，但不能邀請管理員、編輯身分組和使用作弊。 |
| `Moderator` | 幫手。可以觀戰、警告、踢出、封鎖、傳送和處理檢舉，但不能給予任何東西。 |
| `Viewer` | 只能查看：玩家、地圖、公會和統計。 |
| `Game admin` | 用遊戲的管理員密碼登入，而且沒有其他身分組的人，請見[下文](#game-admin)。 |

*管理員* 頁面的 *新身分組* 可以建立你自己的身分組：一個名稱，加上勾選的動作清單。變更會立即生效，對在線上的管理員也一樣。

![建立身分組](../../assets/client/role-editor.png)

- 沒有人能授予自己沒有的權限，也不能變更權限比自己多的身分組。
- 一開始只有擁有者可以編輯身分組。`Roles.Manage` 可以讓其他身分組也這麼做。
- 還有人使用的身分組無法刪除。

## 授予身分組 {#giving}

有兩種方式。兩種都在 *管理員* 頁面。

**用一次性密碼**（適用於所有有 Client 的人）：按 *邀請他人*，選擇身分組，再把密碼交給對方。對方加入後按 `Insert`，然後輸入密碼。密碼只能使用一次，而且只在你選擇的期限內有效。

**授予帳號**（Steam 玩家，沒有 Client 也可以）：按 *授予帳號身分組*，選擇玩家或輸入 UserId。對方一加入就會擁有該身分組。

!!! warning "以帳號授予的身分組需要帳號驗證"
    PalDefender 只有在遊戲確認帳號之後，才會授予這類身分組。Xbox 應用程式的玩家沒有這項確認，以 `-NoSteam` 或 `bUseAuth=False` 執行的伺服器也沒有，在那裡任何人都可能冒充別人。這時請使用一次性密碼，或對方自己的密碼。這不會妨礙任何人遊玩。

## 自己的密碼 {#passwords}

*要求擁有該身分組的每個人設定自己的密碼* 會讓身分組更安全：該身分組的管理員每次加入都要登入，在登入之前，身分組不允許任何事。

- 有 Client 時，視窗會詢問密碼。
- 沒有 Client 時：第一次用 `/setlogin <password>`，之後用 `/login <password>`。
- 輸錯五次密碼後，玩家必須重新加入。
- 忘記了？使用 *管理員* 頁面的 *重設密碼*。伺服器只保存加鹽的 Argon2id 雜湊值，無法把密碼顯示給任何人。

## 遊戲管理員 {#game-admin}

以 `/AdminPassword` 或 `/adminlogin` 登入，而且沒有自己身分組的人，會得到 `Game admin` 身分組。你可以變更它允許的內容，但不能重新命名或刪除它。它只適用於指令：管理員密碼無法開啟視窗。

有自己身分組的人，即使使用管理員密碼，也只能做該身分組允許的事。`useAdminWhitelist` 和 `adminIPs` 決定密碼可以從哪些位址使用。

## 管理員的作弊 {#cheats}

作弊檢查絕不會踢出或封鎖管理員。作弊仍會被阻止，其他管理員也會收到通知。若要讓身分組真的能使用某項作弊，請在 *PalDefender 允許其使用的作弊* 中勾選它。這樣檢查就不會干涉他們，也不會通知任何人。

有些檢查沒有人能關閉：針對會讓伺服器當機的請求，以及以其他玩家名義送出的請求。

## 絕不允許 {#denied}

身分組編輯器中的 *絕不允許* 優先於身分組授予的一切。如果身分組要有 *玩家* 的全部權限，但絕不能給予道具：勾選 *玩家*，然後禁止 *給予道具*。

## 在檔案中 {#file}

身分組在 `PalDefender/AdminClient.json` 裡。`Players.*` 代表以 `Players.` 開頭的所有權限，`*` 代表全部。

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

這個檔案中的 `"Enabled": false` 會為這台伺服器上的所有人關閉視窗。

## 所有權限 {#permissions}

勾號表示新伺服器上各身分組擁有的權限。擁有者擁有全部。有些權限會包含另一項：能封鎖的人也能解除封鎖，能變更某項內容的人也能查看它。

[REST API](../api/index.md#permissions) 有自己的權限，以 `REST.` 開頭。

### 玩家 {#p-players}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | 查看玩家及其資料 | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | 查看 ID 和 IP 位址 | ✓ | ✓ | |
| `Players.Kick` | 踢出玩家 | ✓ | ✓ | |
| `Players.Ban` | 封鎖玩家 | ✓ | ✓ | |
| `Players.Unban` | 解除封鎖玩家 | ✓ | ✓ | |
| `Players.ViewBans` | 查看誰被封鎖 | ✓ | ✓ | |
| `Players.Warn` | 警告玩家 | ✓ | ✓ | |
| `Players.ViewNotes` | 查看關於玩家的備註和警告 | ✓ | ✓ | |
| `Players.AddNote` | 寫關於玩家的備註 | ✓ | ✓ | |
| `Players.DeleteNote` | 刪除備註和撤回警告 | ✓ | | |
| `Players.SaveReason` | 為所有管理員儲存原因 | ✓ | | |
| `Players.DeleteReason` | 刪除已儲存的原因 | ✓ | | |
| `Players.ViewGifts` | 查看給離線玩家的禮物 | ✓ | | |
| `Players.CancelGift` | 撤回給離線玩家的禮物 | ✓ | | |
| `Players.TeleportTo` | 傳送到玩家 | ✓ | ✓ | |
| `Players.Watch` | 觀戰玩家 | ✓ | ✓ | |
| `Players.Bring` | 將玩家傳送到自己身邊 | ✓ | ✓ | |
| `Players.Hurt` | 傷害玩家 | ✓ | | |
| `Players.Kill` | 擊殺玩家 | ✓ | | |
| `Players.GiveItem` | 給予道具 | ✓ | | |
| `Players.DeleteItem` | 刪除道具 | ✓ | | |
| `Players.GivePal` | 給予帕魯 | ✓ | | |
| `Players.GiveEgg` | 給予帕魯蛋 | ✓ | | |
| `Players.DeletePal` | 刪除帕魯 | ✓ | | |
| `Players.Undo` | 復原管理員給予和刪除的內容 | ✓ | | |
| `Players.GiveExp` | 給予經驗值 | ✓ | | |
| `Players.SetMoney` | 變更金錢 | ✓ | | |
| `Players.SetRelic` | 變更翠葉鼠雕像 | ✓ | | |
| `Players.ChangeStatusPoints` | 變更能力點數 | ✓ | | |
| `Players.ChangeTechnologyPoints` | 變更科技點 | ✓ | | |
| `Players.ChangeAncientPoints` | 變更古代科技點 | ✓ | | |
| `Players.LearnTechnology` | 給予科技 | ✓ | | |
| `Players.ForgetTechnology` | 收回科技 | ✓ | | |

### 即時紀錄 {#p-log}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | 查看誰加入、離開和作弊 | ✓ | ✓ | ✓ |

### 據點 {#p-bases}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | 查看據點和建築 | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | 摧毀整個據點 | ✓ | | |
| `Bases.DestroyInactive` | 摧毀已無人使用的據點 | ✓ | | |
| `Bases.DestroyBuilding` | 摧毀單一建築 | ✓ | | |
| `Bases.ViewStored` | 檢視已儲存的據點 | ✓ | | |
| `Bases.Store` | 儲存據點 | ✓ | | |
| `Bases.PutBack` | 復原已儲存的據點 | ✓ | | |
| `Bases.PlaceCopy` | 建造已儲存據點的副本 | ✓ | | |
| `Bases.DeleteStored` | 刪除已儲存的據點 | ✓ | | |

### 地圖 {#p-map}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | 查看地圖 | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | 傳送到據點 | ✓ | ✓ | |
| `Map.TeleportToPoint` | 傳送到地圖任意位置 | ✓ | ✓ | |
| `Map.GoBack` | 傳送後返回 | ✓ | ✓ | |

### 歷史紀錄 {#p-history}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `History.View` | 查看歷史和聊天 | ✓ | ✓ | |

### 統計 {#p-statistics}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | 查看統計 | ✓ | ✓ | ✓ |

### 創造 {#p-creative}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | 生成帕魯 | ✓ | | |
| `Creative.SpawnNpc` | 生成 NPC | ✓ | | |
| `Creative.Summon` | 執行召喚 | ✓ | | |
| `Creative.GiveKit` | 給予禮包 | ✓ | | |
| `Creative.SaveKit` | 建立和變更禮包 | ✓ | | |
| `Creative.DeleteKit` | 刪除禮包 | ✓ | | |
| `Creative.ResetOilrig` | 重設油田要塞及其上被摧毀的物件 | ✓ | | |
| `Creative.RestoreLaunchers` | 重新架設開放世界中被摧毀的飛彈發射器 | ✓ | | |

### 公會 {#p-guilds}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | 查看公會 | ✓ | ✓ | ✓ |
| `Guilds.Create` | 建立公會 | ✓ | | |
| `Guilds.Rename` | 重新命名公會 | ✓ | | |
| `Guilds.SetRank` | 變更公會階級 | ✓ | | |
| `Guilds.Join` | 將玩家加入公會 | ✓ | | |
| `Guilds.Leave` | 將玩家移出公會 | ✓ | | |
| `Guilds.ViewStorage` | 查看公會箱子和容器 | ✓ | | |
| `Guilds.AddItem` | 向其中放入物品 | ✓ | | |
| `Guilds.DeleteItem` | 刪除其中的道具 | ✓ | | |

### 訊息 {#p-messages}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | 傳訊息給玩家 | ✓ | ✓ | |
| `Messages.Broadcast` | 傳訊息給所有人 | ✓ | ✓ | |
| `Messages.Alert` | 向所有人顯示警報 | ✓ | ✓ | |

### 團隊聊天 {#p-staffchat}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | 閱讀團隊聊天 | ✓ | ✓ | |
| `StaffChat.Write` | 在團隊聊天中發言 | ✓ | ✓ | |

### 檢舉 {#p-reports}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | 查看玩家的檢舉 | ✓ | ✓ | |
| `Reports.Handle` | 接手和結案檢舉 | ✓ | ✓ | |

### 活動 {#p-events}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | 查看活動（伺服器自動執行的內容） | ✓ | | |
| `Events.Manage` | 建立和變更活動，內容限於該身分組的權限 | ✓ | | |

### 區域 {#p-zones}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | 查看地圖上的區域 | ✓ | ✓ | ✓ |
| `Zones.Manage` | 繪製、變更和刪除區域 | ✓ | | |
| `Zones.Bypass` | 用 /bypass 為自己關閉區域規則 | ✓ | ✓ | |

### 玩家規則 {#p-rules}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | 查看關於玩家不能做什麼的規則 | ✓ | ✓ | |
| `Rules.Manage` | 建立、變更和刪除這些規則 | ✓ | | |
| `Rules.Bypass` | 用 /bypass 為自己關閉這些規則 | ✓ | ✓ | |

### 伺服器 {#p-server}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | 查看伺服器狀態 | ✓ | ✓ | ✓ |

### 伺服器設定 {#p-settings}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | 查看 PalDefender 的設定 | ✓ | | |
| `Settings.Change` | 變更 PalDefender 的設定 | ✓ | | |
| `Settings.ChangeBannedNames` | 更改禁止加入的名字 | | | |

### 白名單 {#p-whitelist}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | 查看白名單 | ✓ | | |
| `Whitelist.Add` | 將玩家加入白名單 | ✓ | | |
| `Whitelist.Remove` | 將玩家移出白名單 | ✓ | | |
| `Whitelist.Switch` | 開關白名單 | | | |

### 管理員 {#p-admins}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | 查看管理員 | ✓ | | |
| `Admins.Invite` | 邀請管理員 | | | |
| `Admins.CancelInvite` | 取消邀請 | | | |
| `Admins.Revoke` | 收回管理員的存取權限 | | | |
| `Roles.Manage` | 編輯身分組並將其授予帳號 | | | |
| `Audit.View` | 查看管理員的操作紀錄 | ✓ | | |

### 聊天指令與作弊 {#p-commands}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | 使用沒有單獨權限的管理員指令，例如 /setadmin | | | |
| `Cheats.GodMode` | 為自己開啟上帝模式 | | | |

### PalDefender 允許其使用的作弊 {#p-cheats-bypass}

| 權限 | 允許什麼 | 管理員 | 版主 | 檢視者 |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | 道具作弊 | | | |
| `Cheats.Bypass.Spawn` | 生成帕魯和開發者功能 | | | |
| `Cheats.Bypass.Spheres` | 被禁止或未擁有的帕魯球 | | | |
| `Cheats.Bypass.PalStats` | 不可能的帕魯能力值與攻擊技能 | | | |
| `Cheats.Bypass.ImportPals` | 匯入被禁止的帕魯 | | | |
| `Cheats.Bypass.Damage` | 傷害作弊 | | | |
| `Cheats.Bypass.Ammo` | 彈藥作弊 | | | |
| `Cheats.Bypass.Stamina` | 耐力作弊 | | | |
| `Cheats.Bypass.Fly` | 沒有帕魯也能飛行 | | | |
| `Cheats.Bypass.Distance` | 遠距離拾取和開啟 | | | |
| `Cheats.Bypass.Craft` | 製作未解鎖的道具 | | | |
| `Cheats.Bypass.Technology` | 科技點不足的科技 | | | |
| `Cheats.Bypass.Dupe` | 複製道具 | | | |
| `Cheats.Bypass.Containers` | 其他玩家的容器和物品欄 | | | |
| `Cheats.Bypass.OthersPals` | 舉起和移動其他玩家的帕魯 | | | |
| `Cheats.Bypass.Dismantle` | 拆除其他玩家的建築 | | | |
| `Cheats.Bypass.Rename` | 幫其他玩家改名 | | | |
| `Cheats.Bypass.Surgery` | 沒有醫生的帕魯手術 | | | |
| `Cheats.Bypass.Rewards` | 遊戲未給予的獎勵 | | | |
| `Cheats.Bypass.Fishing` | 釣魚作弊 | | | |
| `Cheats.Bypass.FleaMarket` | 跳蚤市場作弊 | | | |
