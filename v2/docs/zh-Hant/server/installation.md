# 安裝 PalDefender

你需要一台在 Windows 或 64 位元 Linux 上執行的 Palworld 專用伺服器。如果你還在找伺服器，請看看我們的[合作夥伴](../partnerships.md)。

!!! warning "版本 2 處於測試階段"
    它仍可能有錯誤。請先在伺服器的副本上試用，並告訴我們哪裡無法正常運作。穩定版是 1.10.2，它有[自己的 Wiki](https://zvendson.github.io/PalDefender/)。

從 [GitHub Releases](https://github.com/Zvendson/PalDefender/releases) 下載版本 2 的最新測試版。

## Windows {#windows}

1. 停止伺服器。
2. 解壓縮 `PalDefender_Windows.zip`。裡面有 `PalDefender.dll` 和 `d3d9.dll`。
3. 把兩個檔案放進 `Pal/Binaries/Win64`，與 `PalServer-Win64-Shipping.exe` 放在一起。
4. 照常啟動伺服器。

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Discord 和狀態回報需要 `libcurl4`（在 Debian 和 Ubuntu 上執行 `sudo apt install libcurl4`）。沒有它，其他功能仍可正常運作。不支援 ARM 伺服器。

1. 停止伺服器。
2. 解壓縮 `PalDefender_Linux.zip`，把 `PalDefender.so` 放進 `Pal/Binaries/Linux`。
3. 確認執行伺服器的使用者可以寫入該資料夾。
4. 啟動伺服器，並讓 PalDefender 最先載入。路徑必須是完整路徑：

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

使用 systemd 時，請在 unit 的 `[Service]` 區段加入這一行：

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    如果用 shell 指令碼啟動伺服器，請加上 `exec`。這樣 `docker stop` 才能傳達到伺服器，讓 PalDefender 在結束前儲存世界。

## 在 Linux 上執行 Windows 伺服器 {#windows-server-on-linux}

Windows 版也可以透過 Wine 或 Proton 執行。請依照 Windows 的步驟操作。Wine 或 Proton 需要你自行設定。

## 有在執行嗎？ {#is-it-running}

伺服器啟動時，主控台會顯示：

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` 通常表示它無法建立自己的資料夾。請檢查伺服器是否能在該檔案旁寫入。預設情況下，伺服器會因此停止，以免在沒有保護的狀態下執行。

## 更新 {#update}

1. 閱讀新版本的說明。如果是從第 1 版升級，請閱讀[這個頁面](upgrade.md)。
2. 停止伺服器，並複製一份 `PalDefender` 資料夾。
3. 用新檔案替換舊檔案，然後啟動伺服器。

更新絕不會變更你做過的設定。新設定會以預設值加入。

## 移除 {#remove}

停止伺服器，刪除 `PalDefender.dll` 和 `d3d9.dll`，或移除 `LD_PRELOAD`。`PalDefender` 資料夾存放你的設定、封鎖和歷史紀錄。確定不再需要時才刪除它。
