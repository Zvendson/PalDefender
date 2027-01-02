# 安裝 Client

Client 是放進你自己遊戲裡的兩個檔案。伺服器需要 PalDefender 2.0。

1. 從 [GitHub Releases](https://github.com/Zvendson/PalDefender/releases) 下載 `PalDefenderClient.zip`。
2. 關閉遊戲。
3. 把 `d3d9.dll` 和 `PalDefenderClient.dll` 放進遊戲的資料夾：

| 遊戲 | 資料夾 |
| --- | --- |
| Steam | `Pal/Binaries/Win64`，與 `Palworld-Win64-Shipping.exe` 放在一起 |
| Xbox 應用程式 | `Pal/Binaries/WinGDK`，與 `Palworld-WinGDK-Shipping.exe` 放在一起 |

4. 啟動遊戲。歡迎視窗會出現。

![歡迎視窗](../../assets/client/welcome.png)

!!! tip "尋找資料夾"
    **Steam**：在 Palworld 上按右鍵，選「管理」，再選「瀏覽本機檔案」。**Xbox 應用程式**：點遊戲旁邊的三個點，選「管理」、「檔案」，再選「瀏覽」。

!!! warning "兩個不同的檔案，名稱相同"
    伺服器也有一個 `d3d9.dll`，但那是另一個檔案。你的遊戲要用 `PalDefenderClient.zip` 裡的那個，伺服器則用 `PalDefender_Windows.zip` 裡的那個。

## 初次設定 {#setup}

歡迎視窗會詢問快速鍵、手把、語言和外觀。這些之後都可以在 *設定* 中變更。

![選擇快速鍵、手把和外觀](../../assets/client/welcome-setup.png)

## 在 Xbox 應用程式版的遊戲中 {#xbox}

同樣的兩個檔案在這裡也能用。對伺服器來說，你的 Steam 版和 Xbox 版遊戲是兩個帳號，所以各需要一份邀請。

![Xbox 應用程式版遊戲中的視窗](../../assets/client/xbox.png)

## 遊戲更新之後 {#update}

Client 只認得特定的遊戲版本。遇到新版本時，它會保持關閉，直到有新的 Client 為止，遊戲旁的 `PalDefenderClient.log` 也會寫明這件事。遊戲本身照常執行。下載新版本，然後替換兩個檔案即可。

## 移除 {#remove}

刪除 `d3d9.dll` 和 `PalDefenderClient.dll`。你的設定在同一個資料夾的 `PalDefenderClient.json` 裡。
