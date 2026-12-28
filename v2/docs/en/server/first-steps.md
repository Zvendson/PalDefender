# First steps

PalDefender protects your server from the first start on. These steps take about ten minutes and give you control over it.

## 1. Become the owner

While the server has no owner, every start shows a one-time password in the console:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

It is also in the file `PalDefender/AdminClientOwnerPassword.txt`.

1. [Install the PalDefender Client](../client/installation.md) in your game.
2. Join your server and press `Insert`.
3. Enter the password. You are the owner now, and from then on you are signed in when you join.

!!! warning "Keep it to yourself"
    Whoever enters this password first becomes the owner. It stops working once it was used, and every start makes a new one until then.

You do not want the window? Log in with the game's own `/AdminPassword` and use the [commands](commands.md) in the chat. Add your IP address to `adminIPs` first, see the next step.

## 2. Look at the settings

Open *Server settings* in the window, or `PalDefender/Config.json` in an editor. Look at these first:

| Setting | Why |
| --- | --- |
| `language` | The language in which PalDefender speaks to your players |
| `MOTD` | What players read when they join |
| `shouldKickCheaters`, `shouldBanCheaters` | What happens to cheaters |
| `useWhitelist` | Whether only players on a list may join |
| `adminIPs`, `useAdminWhitelist` | From which IP addresses the game's admin password works |
| `PalWebhooks` | Where your Discord reads along |

The window saves a change at once. After a change in the file, write `/reloadcfg`.

![The settings of the server in the window](../../assets/client/server-settings.png)

## 3. Bring in your staff

On the *Admins* page, *Invite someone* makes a one-time password for a role. Moderators and viewers get their own roles, and you can change them or make new ones. See [roles](roles.md).

## 4. Shape your world

- Protect the spawn or a market with a [zone](zones-and-rules.md).
- Forbid weapons, buildings or technologies with a [player rule](zones-and-rules.md#player-rules).
- Plan a boss for the weekend with an [event](events.md).
- Let Discord know what happens with [webhooks](logs-and-discord.md#discord).

## 5. Know how to go back

- What admins give and delete can be [undone](../client/moderation.md#undo).
- A base an admin destroys can be [put back](bases.md).
- PalDefender does not replace backups of your world. Keep those of the game or your host.
