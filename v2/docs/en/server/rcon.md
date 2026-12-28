# RCON

PalDefender adds its [commands](commands.md) to the RCON of the game. Any RCON program works.

## Turn it on

RCON belongs to Palworld itself. In `PalWorldSettings.ini`, set `RCONEnabled=True`, choose an `AdminPassword`, and restart the server. The port is `25575` unless you change `RCONPort`.

!!! danger "Never open the RCON port to the internet"
    RCON is not encrypted, and whoever knows the password may do everything. Use it on the machine itself, in your home network or through a VPN.

## Use it

- Send commands without the slash: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` lists all commands and how many words each needs.
- Every command sends exactly one answer. `version` and some others answer in JSON.
- RCON may do everything. Roles count only in the chat, the window and the REST API.

## Letters that arrive broken {#base64}

Some RCON programs damage letters such as `ä`, `я` or `漢`. Send such a command as Base64. PalDefender recognizes it by itself and answers in Base64 as well. Plain commands keep working at the same time.

`RCONbase64` is hardly ever needed: it is for programs that send very short texts in Base64 which are no commands.

## Better: the REST API

For your own tools, the [REST API](../api/index.md) is the better choice. It has a token for each program, permissions, and answers that a program can read.
