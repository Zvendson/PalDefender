# 從第 1 版升級到 2.0

PalDefender 2.0 會沿用 1.10 版的設定、封鎖、白名單、範本和匯入規則。有兩件事可能需要你動手處理：使用 REST API 的工具，以及使用過作弊的管理員。

## 更新之前 {#before-you-update}

1. 如果你的版本比 1.10 舊，請先啟動一次 1.10.2。只有該版本能沿用最舊的設定。
2. 複製一份 `PalDefender` 資料夾。想要還原時會需要它。
3. 更新你使用 REST API 的工具，請見下文。

## 自動轉換的內容 {#what-moves-by-itself}

第一次啟動時會讀取舊名稱，並以新名稱儲存：

| 舊 | 新 |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled`（意義相反） |
| `dontAnnounceAdminConnections` | `announceAdminConnections`（意義相反） |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [玩家規則](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | [Game admin](roles.md#game-admin) 身分組 |

以 `antiDupe` 開頭的設定，以及 `pvpMaxToPalDamage` 和 `pveMaxToPalBanThreshold`，早已沒有任何作用，現在已移除。

## 管理員 {#admins}

以 `/AdminPassword` 登入的玩家現在屬於 `Game admin` 身分組。PalDefender 會依照你的舊設定填入權限，讓他們能做的事和以前一樣。有自己身分組的人，只能做該身分組允許的事。

## REST API {#rest-api}

舊的位址已經移除。每個位址都有新的對應，請見[從第 1 版轉換](../api/moving.md)。含有 `REST.*` 的權杖現在能做的事可能比以前多很多，所以請檢查你的權杖。

## 還原到舊版 {#going-back}

停止伺服器，放回舊檔案和你備份的 `PalDefender` 資料夾，然後啟動伺服器。[第 1 版的 Wiki](https://ultimeit.github.io/PalDefender/) 仍可在線上閱讀。
