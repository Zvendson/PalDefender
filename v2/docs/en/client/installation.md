# Install the client

The client is two files for your own game. The server needs PalDefender 2.0.

1. Download `PalDefenderClient.zip` from [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).
2. Close the game.
3. Put `d3d9.dll` and `PalDefenderClient.dll` into the folder of the game:

| Game | Folder |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, next to `Palworld-Win64-Shipping.exe` |
| Xbox app | `Pal/Binaries/WinGDK`, next to `Palworld-WinGDK-Shipping.exe` |

4. Start the game. A window says welcome.

![The welcome window](../../assets/client/welcome.png)

!!! tip "Finding the folder"
    **Steam**: right-click Palworld, then Manage and Browse local files. **Xbox app**: the three dots beside the game, then Manage, Files and Browse.

!!! warning "Two different files with one name"
    The server has a `d3d9.dll` too, but another one. Take the one from `PalDefenderClient.zip` for your game, and the one from `PalDefender_Windows.zip` for the server.

## Your set-up {#setup}

The welcome window asks for the hotkey, the controller, the language and the looks. You can change all of it later under *Settings*.

![Choosing the hotkey, the controller and the looks](../../assets/client/welcome-setup.png)

## In the Xbox app's game {#xbox}

The same two files work there. For a server, your Steam game and your Xbox game are two accounts, so each needs its own invite.

![The window in the game of the Xbox app](../../assets/client/xbox.png)

## After an update of the game {#update}

The client knows certain versions of the game. In a new one it stays off until there is a new client, and `PalDefenderClient.log` next to the game says so. The game itself runs as always. Download the new version and replace both files.

## Remove {#remove}

Delete `d3d9.dll` and `PalDefenderClient.dll`. Your settings are in `PalDefenderClient.json` beside them.
