# 常見問題

## 一般 {#general}

??? question "我的玩家需要安裝什麼嗎？"
    不用。PalDefender 在伺服器上執行。不論使用 Steam、Xbox、PlayStation 或 Mac，玩家都照常加入。只有想使用視窗的管理員需要安裝 Client。

??? question "要用版本 1.10.2 還是版本 2？"
    如果你的伺服器必須穩定運作，請使用 1.10.2。如果你想要管理員視窗、身分組或活動，並能接受一些錯誤，請使用版本 2。

??? question "要多少錢？"
    免費。如果你喜歡它，可以在 [Ko-fi](https://ko-fi.com/T6T014OZZB) 支持我們。

??? question "支援跨平台連線嗎？"
    支援。PalDefender 對所有平台的玩家一視同仁。唯一的差別是：只有 Steam 玩家能以帳號獲得身分組。其他人則使用一次性密碼或自己的密碼。

??? question "單人模式，或從遊戲中開房時能用嗎？"
    不能。它需要專用伺服器。

??? question "它會讓伺服器變慢嗎？"
    你應該感覺不到。歷史紀錄和檔案會在遊戲之外另行寫入，所以伺服器不必等待磁碟。只有 `logAllDamage` 之類的詳細日誌會寫入大量資料。

??? question "能和 UE4SS 及其他模組一起使用嗎？"
    可以，在 Windows 上 PalDefender 能和 UE4SS 一起執行。如果出了問題，先讓伺服器只執行 PalDefender，再逐一加入模組。

??? question "PalDefender 會收集資料嗎？"
    它會告訴我們有一台伺服器正在執行，以及版本和玩家人數。它絕不會傳送名稱、id、IP 位址或聊天內容。請見[它會傳送什麼](server/index.md#privacy)。

## 安裝 {#installing}

??? question "我怎麼知道它有在執行？"
    主控台會顯示 `PalDefender Anti Cheat v2.0.0 loaded!`，而且伺服器程式旁會有 `PalDefender` 資料夾。

??? question "沒有出現 PalDefender 資料夾。"
    在 Windows 上，請檢查 `PalDefender.dll` 和 `d3d9.dll` 這兩個檔案是否都在 `Pal/Binaries/Win64`，而且沒有被防毒軟體移走。在 Linux 上，請檢查 `LD_PRELOAD` 中的完整路徑，以及伺服器是否能寫入 `Pal/Binaries/Linux`。

??? question "伺服器一啟動就當機。"
    1. 移除其他所有模組，再試一次。
    2. 檢查 PalDefender 是否為最新版本，並且與遊戲版本相符。
    3. 在 Windows 上，請安裝 [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)。
    4. 重新命名 `PalDefender` 資料夾，然後再次啟動。如果這樣就正常了，原因就是你的某個檔案。
    5. 到 [Discord](https://discord.gg/bdTxPbwSEW) 詢問，並附上 `PalDefender/Crashes` 裡的 `Report.txt`。

??? question "Palworld 更新了，該怎麼辦？"
    更新伺服器之前，先看看 PalDefender 有沒有新版本。舊版本可能無法在新版遊戲中啟動，而在預設情況下，伺服器會因此停止，不會在沒有保護的狀態下執行。Client 也需要新版本。

??? question "我的主機商不讓我上傳 DLL 檔案。"
    請詢問他們的客服是否允許模組。在我們的[合作夥伴](partnerships.md)那裡，你可以存取伺服器的所有檔案。

## 管理員與身分組 {#admins}

??? question "我弄丟了擁有者的第一組密碼。"
    只要伺服器還沒有擁有者，每次啟動都會產生新密碼。請查看主控台、日誌或 `PalDefender/AdminClientOwnerPassword.txt`。

??? question "別人成了擁有者，或我弄丟了金鑰。"
    停止伺服器，在 `PalDefender/AdminClient.json` 的 `Admins` 之下刪除錯誤或舊的擁有者，然後啟動伺服器。沒有擁有者時，伺服器會產生新的一次性密碼。

??? question "我的管理員指令因為白名單而被拒絕。"
    遊戲的管理員密碼只能從 `adminIPs` 裡的位址使用。在 `Config.json` 中加入你的位址，然後透過 RCON 執行 `/reloadcfg`，或重新啟動。你也可以關閉 `useAdminWhitelist`，但這樣一來，任何知道密碼的人都會成為管理員。更好的做法是給自己一個[身分組](server/roles.md)。

??? question "沒有 Client 的管理員能使用指令嗎？"
    可以。有了身分組，就能在聊天中輸入指令。如果身分組要求密碼，就用 `/login` 登入。

??? question "為什麼指令說我的身分組不允許？"
    每個指令都需要一項權限。[指令清單](server/commands.md)有寫是哪一項，擁有者可以在你的身分組中勾選它。

??? question "玩家的 id 要用哪一個？"
    用 UserId，例如 `steam_76561190000000000`。`/iwantplayerlist` 會在遊戲的玩家清單中顯示 id。在視窗裡，只要點一下名稱就好。

## 作弊與封鎖 {#cheats}

??? question "我不小心封鎖了某個人。"
    在 *封鎖* 頁面解除，或輸入 `/unban <player>`。如果是 IP 封鎖，請輸入 `/unbanip <address>`。

??? question "我封鎖了自己。"
    透過 RCON 解除，或停止伺服器，然後刪除 `PalDefender/Banlist.json` 中你的項目。

??? question "沒有作弊的玩家被踢出了。"
    延遲和模組看起來可能像作弊。先看看偵測到了什麼，再關閉或放寬該項檢查，請見[無故被踢出](server/moderation.md#false)。也請告訴我們這件事。

??? question "如何只觀察，不懲罰任何人？"
    關閉 `shouldWarnCheaters`、`shouldKickCheaters`、`shouldBanCheaters` 和 `shouldIPBanCheaters`。PalDefender 仍會阻擋作弊，並寫入日誌。

??? question "要怎麼試試看效果？"
    輸入 `/imcheater`。它會示範你的伺服器如何處理作弊者。如果你是管理員，就只會收到通知。

??? question "管理員也會被抓嗎？"
    作弊會被阻止，但檢查絕不會踢出或封鎖管理員。其他管理員會收到通知。身分組可以允許個別的作弊，請見[管理員的作弊](server/roles.md#cheats)。

## 世界 {#world}

??? question "據點被摧毀了，可以救回來嗎？"
    如果是管理員摧毀的：可以，[按一下](server/bases.md#put-back)就好。如果是襲擊或玩家自己造成的：只有先前有人儲存過才行。否則你需要世界的備份。

??? question "我可以搬移據點嗎？"
    可以。先儲存據點，在新地點建立[副本](server/bases.md#copy)，再摧毀舊的。帕魯不會跟著副本過去。

??? question "如何禁止某項科技或武器？"
    使用[玩家規則](server/zones-and-rules.md#player-rules)。

??? question "為什麼我的活動沒有執行？"
    看看 *活動* 頁面的清單：上面會寫下次執行的時間，以及上次執行的結果。常見的原因是線上玩家太少，或活動已經結束。*立即執行* 可以試跑一次。

??? question "我的活動時間不對。"
    在視窗中，你輸入的是自己電腦的時間。在 `Events.json` 檔案中，每日時間則依照伺服器的時鐘，通常是 UTC。

??? question "我的範本或召喚沒有作用。"
    檔案必須是有效的 JSON，放在正確的資料夾裡，而且 id 必須完全正確。日誌會說明哪裡有錯。請見[範本](server/pal-templates.md#help)和[召喚](server/summons.md#check)。

## 視窗 {#client}

??? question "按快速鍵沒反應。為什麼？"
    視窗只會在執行 PalDefender 且啟用管理用 Client 的伺服器上開啟，而且你必須是那裡的管理員，或伺服器接受密碼。在其他地方，按鍵仍歸遊戲使用。請見[登入](client/sign-in.md#no-window)。

??? question "每次都要輸入密碼嗎？"
    不用。用戶端會在此電腦上自行產生金鑰，伺服器會記住它。之後加入時就會自動登入。

??? question "我同時使用 Steam 版和 Xbox 應用程式版。"
    用戶端在兩者都能執行。對伺服器而言這是兩個帳號，因此各有自己的金鑰，需要各自的邀請。

??? question "玩家看得出我在使用嗎？"
    視窗只繪製在你的電腦上。你用它做的事由伺服器執行，PalDefender 會寫入歷史紀錄，其他管理員可以查看。

??? question "遊戲更新後視窗不見了。"
    用戶端只會在它認得的遊戲版本啟動。請取得最新版本；遊戲旁的 PalDefenderClient.log 會列出它認得的版本。

??? question "可以用手把操作嗎？"
    可以，請見[手把](client/settings.md#controller)。

??? question "PlayStation 或 Xbox 主機上有視窗嗎？"
    沒有，主機無法執行模組。主機上的管理員請在聊天中使用指令。

??? question "我的設定存在哪裡？"
    在 PalDefenderClient.json 裡，與 PalDefenderClient.dll 放在一起。刪除該檔案就能重新開始。

## 程式 {#programs}

??? question "REST API 回應 401 或 403。"
    `401`：權杖不明。請檢查 `Authorization: Bearer <token>` 這一行，並確認檔案名稱不是 `TokenExample.json`。`403`：權杖沒有權限，回應會指出需要哪一項。

??? question "我的程式在 2.0 版之後就不能用了。"
    位址已經改變。請見[從第 1 版轉換](api/moving.md)。

??? question "透過 RCON 傳送的文字變成亂碼。"
    以 Base64 傳送指令，請見 [RCON](server/rcon.md#base64)，或使用 [REST API](api/index.md)。

??? question "Discord 收不到任何訊息。"
    請檢查 Webhook 的位址，以及它需要的公告是否已開啟。請見 [Discord](server/logs-and-discord.md#discord)。日誌會說明 Discord 為什麼拒絕訊息。

## 協助 {#help}

??? question "我可以去哪裡尋求協助？"
    到我們的 [Discord](https://discord.gg/bdTxPbwSEW)。請告訴我們 PalDefender 和遊戲的版本、你做了什麼、發生了什麼，並附上 `PalDefender/Logs` 中最新的檔案。

??? question "我可以在哪裡回報錯誤或新的作弊手法？"
    在 [GitHub](https://github.com/Ultimeit/PalDefender/issues)。如果別人可能濫用它，請改為在 Discord 私下寫給版主。
