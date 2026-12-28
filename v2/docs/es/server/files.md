# Todos los archivos

Todo lo que guarda PalDefender está en la carpeta `PalDefender`: en `Pal/Binaries/Win64` en Windows y en `Pal/Binaries/Linux` en Linux.

| Archivo o carpeta | Qué contiene |
| --- | --- |
| `Config.json` | Los [ajustes](settings.md) |
| `AdminClient.json` | [Roles](roles.md), admins, invitaciones y la clave del servidor. No lo compartas nunca. |
| `AdminClientOwnerPassword.txt` | La contraseña de un solo uso para el primer propietario, hasta que se use |
| `Banlist.json` | Los [baneos](moderation.md#bans) |
| `WhiteList.json` | La [lista blanca](moderation.md#whitelist) |
| `Moderation.json` | Motivos guardados, notas y advertencias |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Denuncias, el chat del equipo y regalos para jugadores sin conexión |
| `Players.json` | Todos los jugadores que han entrado alguna vez, con nombres, direcciones IP y tiempo de juego. Sin `savePlayerIPs`, las direcciones no se guardan. |
| `Zones.json`, `PlayerRules.json` | [Zonas y reglas para jugadores](zones-and-rules.md) |
| `Events.json` | [Eventos](events.md) |
| `Kits.json` | [Kits](../client/creative.md#kits) |
| `Undo.json` | Lo que los admins han dado y eliminado últimamente |
| `History.db` | El [historial](logs-and-discord.md#history) |
| `StoredBases/` | [Bases guardadas](bases.md) |
| `DeletedBases/` | Lo que había en cada base destruida, para leerlo |
| `Pals/Templates/` | [Plantillas de Pals](pal-templates.md) |
| `Pals/Summons/` | [Invocaciones](summons.md) |
| `Pals/ImportRules/` | [Reglas de importación](import-rules.md) |
| `Pals/Deleted/` | Una copia de cada Pal que ha eliminado un admin |
| `RESTAPI/` | Los ajustes y tokens de la [REST API](../api/index.md) |
| `Logs/` | Los [archivos de registro](logs-and-discord.md#logs) |
| `Crashes/` | Un informe de cada [cierre inesperado](logs-and-discord.md#crashes) |

## Editar a mano {#editing}

- Después de cambiar `Config.json`, `WhiteList.json` o `Banlist.json`, escribe `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` y `Moderation.json` se vuelven a leer solos.
- Si un archivo tiene un error, PalDefender lo dice en el registro, conserva lo que tenía y no sobrescribe tu archivo.

## Copias de seguridad {#backups}

Copia la carpeta entera de vez en cuando, mejor con el servidor apagado. Va ligada al mundo del servidor: las bases guardadas, los regalos y la función de deshacer no sirven en otro mundo, salvo las [copias de bases](bases.md#copy).
