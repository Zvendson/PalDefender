# REST API

With the REST API, your own programs can do everything the window can: a website that shows who is online, a Discord bot that bans, a shop that gives items.

## Turn it on {#start}

1. Open `PalDefender/RESTAPI/RESTConfig.json` and set `"Enabled"` to `true`.
2. Make a token, see below.
3. Restart the server. The log says `Running PalDefender RESTAPI on port 17993`.

| Field | Default | What it does |
| --- | --- | --- |
| `Enabled` | `false` | Turns the API on. |
| `Address` | `0.0.0.0` | From where it can be reached. `127.0.0.1` is only the machine itself. |
| `Port` | `17993` | The port |
| `LogConsole` | `false` | Shows requests in the console. |
| `DefaultPermissions` | none | What a request without a token may do. Best leave it empty. |
| `Cors` | all | Which websites may use the API from a browser |

!!! danger "Do not open the port to the internet"
    The API is not encrypted. Set `Address` to `127.0.0.1` if your program runs on the same machine. If you need it from outside, put a reverse proxy with HTTPS in front of it, such as Caddy or nginx.

## Tokens {#tokens}

Every file in `PalDefender/RESTAPI/Tokens` is a token, except for `TokenExample.json`. Copy that one, give the copy another name, and change it:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Make a token for each program. Its name stands in the history, so you can see which one did what. `/reloadcfg` reads the tokens again.

## Permissions {#permissions}

The permission of an address is `REST.` and its two parts: `players/give-item` needs `REST.Players.GiveItem`, and `guilds/set-rank` needs `REST.Guilds.SetRank`. `REST.Players.*` allows a whole group, and `REST.*` allows everything.

These have another name:

| Address | Permission |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` and the kind, such as `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

For settings that only the owner may change, a token also needs `REST.OwnerSettings`. For an event, it needs the permission of each step.

## A request {#request}

All addresses are below `/v1/pdapi/`. Send the token with each request:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Reading** is `GET`, with the fields in the address: `?Player=steam_76561190000000000&Part=Items`. [All addresses for reading](reading.md)
- **Doing something** is `POST`, with the fields as JSON. [All addresses for actions](actions.md)

## The answer {#answer}

When it worked:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

When it did not:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Let your program look at `Code`. `Message` is for people, and in the language of the server.

| Status | What it means |
| --- | --- |
| `400` | Something in the request is wrong, or it could not be done. `Message` says what. |
| `401` | The token is unknown. |
| `403` | The token does not have the permission. `Message` names it. |
| `404` | There is no such address. |

`SERVER_STARTING` means that the world is not ready yet. `REQUEST_TIMEOUT` says whether the request was given up or may still be done.
