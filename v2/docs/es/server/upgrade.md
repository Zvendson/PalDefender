# De la versión 1 a la 2.0

PalDefender 2.0 conserva tus ajustes, baneos, lista blanca, plantillas y reglas de importación de la versión 1.10. Puede que tengas que ocuparte de dos cosas: las herramientas que usan la REST API y los admins que usaban trampas.

## Antes de actualizar {#before-you-update}

1. Si tu versión es anterior a la 1.10, inicia una vez la 1.10.2. Solo esa convierte los ajustes más antiguos.
2. Haz una copia de la carpeta `PalDefender`. La necesitas si quieres volver atrás.
3. Actualiza tus herramientas que usan la REST API, como se explica más abajo.

## Lo que se traslada solo {#what-moves-by-itself}

El primer inicio lee los nombres antiguos y guarda los nuevos:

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

Los ajustes que empiezan por `antiDupe`, así como `pvpMaxToPalDamage` y `pveMaxToPalBanThreshold`, ya no hacían nada y han desaparecido.

## Admins {#admins}

Los jugadores que inician sesión con `/AdminPassword` tienen ahora el rol `Game admin`. PalDefender lo rellena a partir de tus ajustes antiguos, para que puedan hacer lo mismo que antes. Quien tenga un rol propio solo puede hacer lo que permite ese rol.

## REST API {#rest-api}

Las direcciones antiguas ya no existen. Cada una tiene una nueva, consulta [pasar de la versión 1](../api/moving.md). Un token con `REST.*` puede hacer ahora mucho más que antes, así que revisa tus tokens.

## Volver atrás {#going-back}

Detén el servidor, vuelve a poner los archivos antiguos y tu copia de la carpeta `PalDefender`, e inícialo. La [wiki de la versión 1](https://ultimeit.github.io/PalDefender/) sigue en línea.
