# FAQ

## General {#general}

??? question "Do my players have to install anything?"
    No. PalDefender runs on the server. Players join as always, on Steam, Xbox, PlayStation and Mac. Only admins who want the window install the client.

??? question "Version 1.10.2 or version 2?"
    Take 1.10.2 if your server must simply run. Take version 2 if you want the admin window, roles or events and can live with bugs.

??? question "What does it cost?"
    Nothing. If you like it, you can support us on [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "Does it work with crossplay?"
    Yes. PalDefender treats players of all platforms alike. The only difference: a role can be given to an account only for Steam players. Everyone else uses a one-time password or a password of their own.

??? question "Does it work in single player, or when I host from the game?"
    No. It needs a dedicated server.

??? question "Does it make the server slower?"
    You should not notice it. The history and the files are written beside the game, so the server does not wait for the disk. Only the detailed logs, such as `logAllDamage`, write a lot.

??? question "Does it work with UE4SS and other mods?"
    Yes, PalDefender works beside UE4SS on Windows. If something breaks, run the server with PalDefender alone first, then add the mods one by one.

??? question "Does PalDefender collect data?"
    It tells us that a server is running, with its versions and the number of players. It never sends names, ids, IP addresses or chat. See [what it sends](server/index.md#privacy).

## Installing {#installing}

??? question "How do I know that it runs?"
    The console shows `PalDefender Anti Cheat v2.0.0 loaded!`, and there is a folder `PalDefender` next to the server's program.

??? question "The folder PalDefender is not there."
    On Windows, check that both files, `PalDefender.dll` and `d3d9.dll`, are in `Pal/Binaries/Win64` and that no antivirus moved them away. On Linux, check the full path in `LD_PRELOAD` and that the server may write to `Pal/Binaries/Linux`.

??? question "The server crashes at the start."
    1. Take out all other mods and try again.
    2. Check that PalDefender is the newest version and fits the version of the game.
    3. On Windows, install the [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Rename the folder `PalDefender` and start again. If it works now, one of your files was the reason.
    5. Ask on [Discord](https://discord.gg/bdTxPbwSEW), with `Report.txt` from `PalDefender/Crashes`.

??? question "Palworld was updated. What now?"
    Look for a new version of PalDefender before you update the server. An old version may not start with a new game, and by default the server then stops instead of running without protection. The client also needs a new version.

??? question "My host does not let me upload DLL files."
    Ask their support whether they allow mods. At our [partner](partnerships.md) you can reach all files of your server.

## Admins and roles {#admins}

??? question "I lost the first password of the owner."
    While the server has no owner, every start makes a new one. Look into the console, the log or `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Somebody else became the owner, or I lost my key."
    Stop the server, delete the wrong or old owner under `Admins` in `PalDefender/AdminClient.json`, and start it. Without an owner, the server makes a new one-time password.

??? question "My admin commands are refused because of a whitelist."
    The game's admin password works only from the addresses in `adminIPs`. Add yours in `Config.json` and write `/reloadcfg` over RCON, or restart. You can also turn `useAdminWhitelist` off, but then anyone who learns the password is an admin. Better give yourself a [role](server/roles.md).

??? question "Can an admin who has no client use commands?"
    Yes. With a role, they write commands in the chat. If the role asks for a password, they log in with `/login`.

??? question "Why does a command say that my role does not allow it?"
    Each command needs a permission. The [list of commands](server/commands.md) says which, and the owner can tick it in your role.

??? question "Which id do I use for a player?"
    The UserId, such as `steam_76561190000000000`. `/iwantplayerlist` shows the ids in the player list of the game. In the window you just click the name.

## Cheats and bans {#cheats}

??? question "I banned somebody by mistake."
    Lift it on the page *Bans*, or write `/unban <player>`. For an IP ban, write `/unbanip <address>`.

??? question "I banned myself."
    Lift it over RCON, or stop the server and delete your entry in `PalDefender/Banlist.json`.

??? question "An honest player was kicked."
    Lag and mods can look like cheating. Look at what was noticed, and turn that check off or loosen it, see [kicked for nothing](server/moderation.md#false). Please tell us about it.

??? question "How do I only watch, without punishing anybody?"
    Turn `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` and `shouldIPBanCheaters` off. PalDefender still blocks the cheats and writes them to the log.

??? question "How do I try it out?"
    Write `/imcheater`. It shows what your server does with a cheater. As an admin you are only told about it.

??? question "Do admins get caught too?"
    The cheat is stopped, but admins are never kicked or banned by the checks. Other admins are told. A role can be allowed single cheats, see [cheats of admins](server/roles.md#cheats).

## The world {#world}

??? question "A base was destroyed. Can I get it back?"
    If an admin destroyed it: yes, with [one click](server/bases.md#put-back). If a raid or the players themselves did it: only when somebody had stored it before. Otherwise you need a backup of the world.

??? question "Can I move a base?"
    Yes. Store it, put up a [copy](server/bases.md#copy) at the new place, and destroy the old one. Pals do not come along with a copy.

??? question "How do I forbid a technology or a weapon?"
    With a [player rule](server/zones-and-rules.md#player-rules).

??? question "Why does my event not run?"
    Look at the list on the page *Events*: it says when it runs next and what came of the last run. Often there were too few players online, or the event has ended. *Run now* tries it out.

??? question "The time of my event is wrong."
    In the window you type the time of your own PC. In the file `Events.json`, a daily time is by the clock of the server, which is often UTC.

??? question "My template or summon does not work."
    The file must be valid JSON, in the right folder, and the ids must be exact. The log says what is wrong. See [templates](server/pal-templates.md#help) and [summons](server/summons.md#check).

## The window {#client}

??? question "The hotkey does nothing. Why?"
    The window opens on servers that run PalDefender with its admin client switched on, and only when you are an admin there or the server takes a password. Anywhere else the key stays the game's. See [sign in](client/sign-in.md#no-window).

??? question "Do I enter a password every time?"
    No. The client makes a key of its own on this PC, and the server remembers it. After that you are signed in when you join.

??? question "I use the Steam game and the Xbox app's."
    The client runs in both. They are two accounts to a server, so each has its own key and needs its own invite.

??? question "Can players see that I use it?"
    The window is drawn on your PC only. What you do with it is done by the server, and PalDefender writes it to its history, where other admins can read it.

??? question "The game was updated and the window is gone."
    The client only starts in game versions it knows. Get the newest version of it; PalDefenderClient.log next to the game says which ones it knows.

??? question "Can I use it with a controller?"
    Yes, see [controller](client/settings.md#controller).

??? question "Is there a window for PlayStation or Xbox consoles?"
    No, consoles run no mods. Admins there use the commands in the chat.

??? question "Where are my settings?"
    In PalDefenderClient.json, next to PalDefenderClient.dll. Delete that file to start over.

## Programs {#programs}

??? question "The REST API answers 401 or 403."
    `401`: the token is unknown. Check the line `Authorization: Bearer <token>`, and that the file is not called `TokenExample.json`. `403`: the token does not have the permission, and the answer names the one it needs.

??? question "My program stopped working with version 2.0."
    The addresses have changed. See [moving from version 1](api/moving.md).

??? question "Letters arrive broken over RCON."
    Send the command as Base64, see [RCON](server/rcon.md#base64), or use the [REST API](api/index.md).

??? question "Nothing arrives in Discord."
    Check the address of the webhook, and whether the announcement it needs is on. See [Discord](server/logs-and-discord.md#discord). The log says why Discord refused a message.

## Help {#help}

??? question "Where do I get help?"
    On our [Discord](https://discord.gg/bdTxPbwSEW). Tell us the versions of PalDefender and the game, what you did and what happened, and add the newest file from `PalDefender/Logs`.

??? question "Where do I report a mistake or a new cheat?"
    On [GitHub](https://github.com/Ultimeit/PalDefender/issues). If others could abuse it, write to a moderator on Discord in private instead.
