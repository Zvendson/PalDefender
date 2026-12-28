# 安装客户端

客户端由两个文件组成，放在你自己的游戏中。服务器需要 PalDefender 2.0。

1. 从 [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases) 下载 `PalDefenderClient.zip`。
2. 关闭游戏。
3. 将 `d3d9.dll` 和 `PalDefenderClient.dll` 放入游戏文件夹：

| 游戏 | 文件夹 |
| --- | --- |
| Steam | `Pal/Binaries/Win64`，与 `Palworld-Win64-Shipping.exe` 放在一起 |
| Xbox 应用 | `Pal/Binaries/WinGDK`，与 `Palworld-WinGDK-Shipping.exe` 放在一起 |

4. 启动游戏。你会看到欢迎窗口。

![欢迎窗口](../../assets/client/welcome.png)

!!! tip "找到文件夹"
    **Steam**：右键点击 Palworld，依次选择“管理”和“浏览本地文件”。**Xbox 应用**：点击游戏旁的三个点，依次选择“管理”“文件”和“浏览”。

!!! warning "两个同名的不同文件"
    服务器也有一个 `d3d9.dll`，但它是另一个文件。游戏请用 `PalDefenderClient.zip` 中的，服务器请用 `PalDefender_Windows.zip` 中的。

## 初始设置 {#setup}

欢迎窗口会让你选择快捷键、手柄、语言和外观。以后都可以在 *设置* 中更改。

![选择快捷键、手柄和外观](../../assets/client/welcome-setup.png)

## 在 Xbox 应用版游戏中 {#xbox}

同样的两个文件也适用于这个版本。对服务器来说，你的 Steam 版和 Xbox 版是两个账号，因此各需要一个邀请。

![Xbox 应用版游戏中的窗口](../../assets/client/xbox.png)

## 游戏更新后 {#update}

客户端只支持特定的游戏版本。遇到新版本时，它会保持关闭，直到新的客户端发布，游戏旁边的 `PalDefenderClient.log` 会说明这一点。游戏本身照常运行。下载新版本并替换两个文件即可。

## 移除 {#remove}

删除 `d3d9.dll` 和 `PalDefenderClient.dll`。你的设置保存在旁边的 `PalDefenderClient.json` 中。
