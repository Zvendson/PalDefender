# Todos los archivos

Todo lo que PalDefender guarda está en la carpeta `PalDefender`: en `Pal/Binaries/Win64` en Windows, en `Pal/Binaries/Linux` en Linux.

| Archivo o carpeta | Qué contiene |
| --- | --- |
| `Config.json` | Los [ajustes](settings.md) |
| `AdminClient.json` | [Roles](roles.md), admins, invitaciones y la clave del servidor. Nunca lo compartas. |
| `AdminClientOwnerPassword.txt` | La contraseña de un solo uso para el primer dueño, hasta que se use |
| `Banlist.json` | Los [baneos](moderation.md#bans) |
| `WhiteList.json` | La [lista blanca](moderation.md#whitelist) |
| `Moderation.json` | Motivos guardados, notas y advertencias |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Reportes, el chat del equipo y regalos para jugadores desconectados |
| `Players.json` | Todos los jugadores que entraron alguna vez, con nombres, direcciones IP y tiempo de juego. Sin `savePlayerIPs`, las direcciones no se guardan. |
| `Zones.json`, `PlayerRules.json` | [Zonas y reglas para jugadores](zones-and-rules.md) |
| `Events.json` | [Eventos](events.md) |
| `Kits.json` | [Kits](../client/creative.md#kits) |
| `Undo.json` | Lo que los admins dieron y eliminaron últimamente |
| `History.db` | El [historial](logs-and-discord.md#history) |
| `StoredBases/` | [Bases guardadas](bases.md) |
| `DeletedBases/` | Lo que había en cada base destruida, para leerlo |
| `Pals/Templates/` | [Plantillas de Pal](pal-templates.md) |
| `Pals/Summons/` | [Invocaciones](summons.md) |
| `Pals/ImportRules/` | [Reglas de importación](import-rules.md) |
| `Pals/Deleted/` | Una copia de cada Pal que eliminó un admin |
| `RESTAPI/` | Los ajustes y los tokens de la [REST API](../api/index.md) |
| `Logs/` | Los [archivos de registro](logs-and-discord.md#logs) |
| `Crashes/` | Un informe de cada [caída](logs-and-discord.md#crashes) |

## Editar a mano {#editing}

- Después de un cambio en `Config.json`, `WhiteList.json` o `Banlist.json`, escribe `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` y `Moderation.json` se vuelven a leer solos.
- Si un archivo tiene un error, PalDefender lo dice en el registro, conserva lo que tenía y no sobrescribe tu archivo.

## Copias de seguridad {#backups}

Copia la carpeta completa de vez en cuando, de preferencia con el servidor apagado. Corresponde al mundo del servidor: las bases guardadas, los regalos y Deshacer no funcionan en otro mundo, excepto las [copias de bases](bases.md#copy).
