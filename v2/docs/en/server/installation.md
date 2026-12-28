# Install PalDefender

You need a dedicated Palworld server on Windows or 64-bit Linux. If you still look for one, see our [partner](../partnerships.md).

!!! warning "Version 2 is in beta"
    It can still have bugs. Try it on a copy of your server first, and tell us what does not work. The stable version is 1.10.2, and it has [its own wiki](https://ultimeit.github.io/PalDefender/).

Download the newest beta of version 2 from [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).

## Windows

1. Stop the server.
2. Unpack `PalDefender_Windows.zip`. It holds `PalDefender.dll` and `d3d9.dll`.
3. Put both files into `Pal/Binaries/Win64`, next to `PalServer-Win64-Shipping.exe`.
4. Start the server as always.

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

## Linux

You need `libcurl4` for Discord and the heartbeat (`sudo apt install libcurl4` on Debian and Ubuntu). Without it, everything else still works. ARM servers are not supported.

1. Stop the server.
2. Unpack `PalDefender_Linux.zip` and put `PalDefender.so` into `Pal/Binaries/Linux`.
3. Make sure that the user who runs the server may write to that folder.
4. Start the server with PalDefender loaded first. The path must be a full one:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

With systemd, add this to the `[Service]` part of the unit:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Start the server with `exec` when a shell script does it. Only then `docker stop` reaches the server, and PalDefender saves the world before it ends.

## Windows server on Linux

The Windows version also runs through Wine or Proton. Follow the steps for Windows. Setting up Wine or Proton is up to you.

## Is it running?

The console says so when the server starts:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` means most often that it could not make its folder. Check whether the server may write next to the file. By default the server then stops, so that it never runs without protection.

## Update

1. Read the notes of the new version. For a step from version 1, read [this page](upgrade.md).
2. Stop the server and make a copy of the `PalDefender` folder.
3. Replace the files with the new ones and start the server.

An update never changes the settings you made. New settings are added with their default.

## Remove

Stop the server and delete `PalDefender.dll` and `d3d9.dll`, or take `LD_PRELOAD` out again. The folder `PalDefender` holds your settings, bans and history. Delete it only if you do not need them any more.
