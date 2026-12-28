# REST API

Con la REST API, tus propios programas pueden hacer todo lo que puede la ventana: un sitio web que muestra quién está en línea, un bot de Discord que banea, una tienda que da objetos.

## Actívala {#start}

1. Abre `PalDefender/RESTAPI/RESTConfig.json` y pon `"Enabled"` en `true`.
2. Crea un token, como se explica más abajo.
3. Reinicia el servidor. El registro dice `Running PalDefender RESTAPI on port 17993`.

| Campo | Valor predeterminado | Qué hace |
| --- | --- | --- |
| `Enabled` | `false` | Activa la API. |
| `Address` | `0.0.0.0` | Desde dónde se puede acceder. `127.0.0.1` es solo la propia máquina. |
| `Port` | `17993` | El puerto |
| `LogConsole` | `false` | Muestra las solicitudes en la consola. |
| `DefaultPermissions` | ninguno | Lo que puede hacer una solicitud sin token. Es mejor dejarlo vacío. |
| `Cors` | todos | Qué sitios web pueden usar la API desde un navegador |

!!! danger "No abras el puerto a internet"
    La API no está cifrada. Pon `Address` en `127.0.0.1` si tu programa se ejecuta en la misma máquina. Si la necesitas desde afuera, pon delante un proxy inverso con HTTPS, como Caddy o nginx.

## Tokens {#tokens}

Cada archivo en `PalDefender/RESTAPI/Tokens` es un token, excepto `TokenExample.json`. Copia ese archivo, ponle otro nombre a la copia y cámbiala:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Crea un token para cada programa. Su nombre aparece en el historial, así que puedes ver cuál hizo qué. `/reloadcfg` vuelve a leer los tokens.

## Permisos {#permissions}

El permiso de una dirección es `REST.` y sus dos partes: `players/give-item` necesita `REST.Players.GiveItem`, y `guilds/set-rank` necesita `REST.Guilds.SetRank`. `REST.Players.*` permite un grupo completo, y `REST.*` permite todo.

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

Para los ajustes que solo el dueño puede cambiar, el token también necesita `REST.OwnerSettings`. Para un evento, necesita el permiso de cada paso.

## Una solicitud {#request}

Todas las direcciones están bajo `/v1/pdapi/`. Envía el token con cada solicitud:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Leer** es `GET`, con los campos en la dirección: `?Player=steam_76561190000000000&Part=Items`. [Todas las direcciones de lectura](reading.md)
- **Hacer algo** es `POST`, con los campos como JSON. [Todas las direcciones de acciones](actions.md)

## La respuesta {#answer}

Cuando funcionó:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Cuando no funcionó:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Haz que tu programa revise `Code`. `Message` es para las personas y está en el idioma del servidor.

| Estado | Qué significa |
| --- | --- |
| `400` | Algo en la solicitud está mal, o no se pudo hacer. `Message` dice qué. |
| `401` | El token es desconocido. |
| `403` | El token no tiene el permiso. `Message` dice cuál. |
| `404` | Esa dirección no existe. |

`SERVER_STARTING` significa que el mundo aún no está listo. `REQUEST_TIMEOUT` dice si la solicitud se abandonó o si todavía puede completarse.
