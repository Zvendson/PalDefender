# REST API

Avec la REST API, vos propres programmes peuvent faire tout ce que fait la fenêtre : un site web qui montre qui est en ligne, un bot Discord qui bannit, une boutique qui donne des objets.

## L'activer {#start}

1. Ouvrez `PalDefender/RESTAPI/RESTConfig.json` et mettez `"Enabled"` sur `true`.
2. Créez un jeton, voir ci-dessous.
3. Redémarrez le serveur. Le journal affiche `Running PalDefender RESTAPI on port 17993`.

| Champ | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `Enabled` | `false` | Active l'API. |
| `Address` | `0.0.0.0` | D'où l'API est accessible. `127.0.0.1` désigne uniquement la machine elle-même. |
| `Port` | `17993` | Le port |
| `LogConsole` | `false` | Affiche les requêtes dans la console. |
| `DefaultPermissions` | aucun | Ce que peut faire une requête sans jeton. Le mieux est de laisser ce champ vide. |
| `Cors` | tous | Les sites web qui peuvent utiliser l'API depuis un navigateur |

!!! danger "N'ouvrez pas le port sur Internet"
    L'API n'est pas chiffrée. Mettez `Address` sur `127.0.0.1` si votre programme tourne sur la même machine. Si vous en avez besoin depuis l'extérieur, placez devant elle un proxy inverse avec HTTPS, comme Caddy ou nginx.

## Jetons {#tokens}

Chaque fichier de `PalDefender/RESTAPI/Tokens` est un jeton, sauf `TokenExample.json`. Copiez ce fichier, donnez un autre nom à la copie et modifiez-la :

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Créez un jeton pour chaque programme. Son nom figure dans l'historique : vous voyez ainsi lequel a fait quoi. `/reloadcfg` relit les jetons.

## Permissions {#permissions}

La permission d'une adresse se compose de `REST.` et de ses deux parties : `players/give-item` demande `REST.Players.GiveItem`, et `guilds/set-rank` demande `REST.Guilds.SetRank`. `REST.Players.*` autorise tout un groupe, et `REST.*` autorise tout.

Celles-ci portent un autre nom :

| Adresse | Permission |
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
| `messages/send-as` | `REST.Messages.Send.` suivi du type, par exemple `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Pour les paramètres que seul le propriétaire peut modifier, un jeton a aussi besoin de `REST.OwnerSettings`. Pour un événement, il lui faut la permission de chaque étape.

## Une requête {#request}

Toutes les adresses se trouvent sous `/v1/pdapi/`. Envoyez le jeton avec chaque requête :

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Lire** se fait avec `GET`, les champs étant dans l'adresse : `?Player=steam_76561190000000000&Part=Items`. [Toutes les adresses de lecture](reading.md)
- **Agir** se fait avec `POST`, les champs étant en JSON. [Toutes les adresses d'actions](actions.md)

## La réponse {#answer}

En cas de succès :

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

En cas d'échec :

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Votre programme doit se fier à `Code`. `Message` est destiné aux humains, dans la langue du serveur.

| Statut | Signification |
| --- | --- |
| `400` | La requête contient une erreur, ou l'action n'a pas pu être faite. `Message` dit pourquoi. |
| `401` | Le jeton est inconnu. |
| `403` | Le jeton n'a pas la permission. `Message` la nomme. |
| `404` | Cette adresse n'existe pas. |

`SERVER_STARTING` signifie que le monde n'est pas encore prêt. `REQUEST_TIMEOUT` précise si la requête a été abandonnée ou si elle peut encore aboutir.
