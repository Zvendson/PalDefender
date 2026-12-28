# REST API

Con la REST API, tus propios programas pueden hacer todo lo que hace la ventana: una web que muestra quién está conectado, un bot de Discord que banea, una tienda que entrega objetos.

## Actívala {#start}

1. Abre `PalDefender/RESTAPI/RESTConfig.json` y pon `"Enabled"` en `true`.
2. Crea un token, como se explica más abajo.
3. Reinicia el servidor. En el registro aparece `Running PalDefender RESTAPI on port 17993`.

| Campo | Por defecto | Qué hace |
| --- | --- | --- |
| `Enabled` | `false` | Activa la API. |
| `Address` | `0.0.0.0` | Desde dónde se puede acceder a ella. `127.0.0.1` es solo la propia máquina. |
| `Port` | `17993` | El puerto |
| `LogConsole` | `false` | Muestra las peticiones en la consola. |
| `DefaultPermissions` | ninguno | Lo que puede hacer una petición sin token. Lo mejor es dejarlo vacío. |
| `Cors` | todos | Qué sitios web pueden usar la API desde un navegador |

!!! danger "No abras el puerto a internet"
    La API no está cifrada. Pon `Address` en `127.0.0.1` si tu programa se ejecuta en la misma máquina. Si necesitas acceder desde fuera, pon delante un proxy inverso con HTTPS, como Caddy o nginx.

## Tokens {#tokens}

Cada archivo de `PalDefender/RESTAPI/Tokens` es un token, excepto `TokenExample.json`. Copia ese, ponle otro nombre a la copia y modifícala:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Crea un token para cada programa. Su nombre aparece en el historial, así que puedes ver cuál hizo qué. `/reloadcfg` vuelve a leer los tokens.

## Permisos {#permissions}

El permiso de una dirección es `REST.` seguido de sus dos partes: `players/give-item` necesita `REST.Players.GiveItem`, y `guilds/set-rank` necesita `REST.Guilds.SetRank`. `REST.Players.*` permite un grupo entero, y `REST.*` lo permite todo.

Estas tienen otro nombre:

| Dirección | Permiso |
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
| `messages/send-as` | `REST.Messages.Send.` y el tipo, como `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Para los ajustes que solo puede cambiar el propietario, el token también necesita `REST.OwnerSettings`. Para un evento, necesita el permiso de cada paso.

## Una petición {#request}

Todas las direcciones están bajo `/v1/pdapi/`. Envía el token con cada petición:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Leer** se hace con `GET`, con los campos en la dirección: `?Player=steam_76561190000000000&Part=Items`. [Todas las direcciones de lectura](reading.md)
- **Hacer algo** se hace con `POST`, con los campos como JSON. [Todas las direcciones de acciones](actions.md)

## La respuesta {#answer}

Si ha funcionado:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Si no ha funcionado:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Haz que tu programa mire `Code`. `Message` es para personas y está en el idioma del servidor.

| Estado | Qué significa |
| --- | --- |
| `400` | Algo en la petición está mal, o no se ha podido hacer. `Message` dice qué. |
| `401` | El token es desconocido. |
| `403` | El token no tiene el permiso. `Message` dice cuál. |
| `404` | Esa dirección no existe. |

`SERVER_STARTING` significa que el mundo aún no está listo. `REQUEST_TIMEOUT` indica si se ha descartado la petición o si todavía puede llevarse a cabo.
