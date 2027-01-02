# 安装 PalDefender

你需要一台运行在 Windows 或 64 位 Linux 上的 Palworld 专用服务器。如果你还在寻找服务器，可以看看我们的[合作伙伴](../partnerships.md)。

!!! warning "版本 2 处于测试阶段"
    它仍可能存在错误。请先在服务器的副本上试用，并告诉我们哪些地方不能正常工作。稳定版是 1.10.2，它有[自己的 Wiki](https://zvendson.github.io/PalDefender/)。

从 [GitHub Releases](https://github.com/Zvendson/PalDefender/releases) 下载版本 2 的最新测试版。

## Windows {#windows}

1. 停止服务器。
2. 解压 `PalDefender_Windows.zip`。其中包含 `PalDefender.dll` 和 `d3d9.dll`。
3. 将两个文件放入 `Pal/Binaries/Win64`，与 `PalServer-Win64-Shipping.exe` 放在一起。
4. 照常启动服务器。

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

Discord 和心跳功能需要 `libcurl4`（在 Debian 和 Ubuntu 上运行 `sudo apt install libcurl4`）。没有它，其他功能仍可正常使用。不支持 ARM 服务器。

1. 停止服务器。
2. 解压 `PalDefender_Linux.zip`，将 `PalDefender.so` 放入 `Pal/Binaries/Linux`。
3. 确保运行服务器的用户对该文件夹有写入权限。
4. 启动服务器时先加载 PalDefender。必须使用完整路径：

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

使用 systemd 时，请将以下内容加入单元文件的 `[Service]` 部分：

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    如果用 shell 脚本启动服务器，请使用 `exec`。只有这样，`docker stop` 才能通知到服务器，PalDefender 才会在结束前保存世界。

## 在 Linux 上运行 Windows 服务器 {#windows-server-on-linux}

Windows 版本也可以通过 Wine 或 Proton 运行。请按照 Windows 的步骤操作。Wine 或 Proton 需要你自行配置。

## 运行了吗？ {#is-it-running}

服务器启动时，控制台会显示：

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` 通常表示它无法创建自己的文件夹。请检查服务器是否有权在该文件旁边写入。默认情况下，服务器随后会停止，以免在没有保护的状态下运行。

## 更新 {#update}

1. 阅读新版本的说明。如果从版本 1 升级，请阅读[此页面](upgrade.md)。
2. 停止服务器，并备份 `PalDefender` 文件夹。
3. 用新文件替换旧文件，然后启动服务器。

更新绝不会更改你做过的设置。新增的设置会以默认值加入。

## 移除 {#remove}

停止服务器，删除 `PalDefender.dll` 和 `d3d9.dll`，或移除 `LD_PRELOAD`。`PalDefender` 文件夹中有你的设置、封禁和历史记录。只有不再需要它们时才删除。
