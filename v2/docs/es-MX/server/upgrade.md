# De la versión 1 a la 2.0

PalDefender 2.0 conserva tus ajustes, baneos, lista blanca, plantillas y reglas de importación de la versión 1.10. Puede que tengas que ocuparte de dos cosas: las herramientas que usan la REST API y los admins que usaban trampas.

## Antes de actualizar {#before-you-update}

1. Si tu versión es anterior a la 1.10, inicia una vez la 1.10.2. Solo esa traspasa los ajustes más viejos.
2. Haz una copia de la carpeta `PalDefender`. La necesitas si quieres volver atrás.
3. Actualiza tus herramientas que usan la REST API, consulta más abajo.

## Lo que se traspasa solo {#what-moves-by-itself}

El primer inicio lee los nombres anteriores y guarda los nuevos:

| Antes | Ahora |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (al revés) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (al revés) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Reglas para jugadores](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | El rol [Game admin](roles.md#game-admin) |

Los ajustes que empiezan con `antiDupe`, así como `pvpMaxToPalDamage` y `pveMaxToPalBanThreshold`, ya no hacían nada y se eliminaron.

## Admins {#admins}

Los jugadores que inician sesión con `/AdminPassword` ahora tienen el rol `Game admin`. PalDefender lo llena a partir de tus ajustes anteriores, para que puedan hacer lo mismo que antes. Quien tiene un rol propio solo puede hacer lo que ese rol permite.

## REST API {#rest-api}

Las direcciones anteriores ya no existen. Cada una tiene una nueva, consulta [pasar desde la versión 1](../api/moving.md). Un token con `REST.*` ahora puede hacer mucho más que antes, así que revisa tus tokens.

## Volver atrás {#going-back}

Detén el servidor, vuelve a poner los archivos anteriores y tu copia de la carpeta `PalDefender`, e inícialo. La [wiki de la versión 1](https://zvendson.github.io/PalDefender/) sigue en línea.
