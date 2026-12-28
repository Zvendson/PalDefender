# С версии 1 на 2.0

PalDefender 2.0 переносит ваши настройки, баны, белый список, шаблоны и правила импорта из версии 1.10. Вручную могут потребоваться две вещи: инструменты, которые используют REST API, и админы, которые пользовались читами.

## Перед обновлением {#before-you-update}

1. Если ваша версия старше 1.10, один раз запустите 1.10.2. Только она переносит самые старые настройки.
2. Сделайте копию папки `PalDefender`. Она понадобится, если вы захотите вернуться.
3. Обновите свои инструменты, которые используют REST API, см. ниже.

## Что переносится само {#what-moves-by-itself}

Первый запуск читает старые названия и сохраняет новые:

| Было | Стало |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (наоборот) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (наоборот) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Правила для игроков](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | Роль [Game admin](roles.md#game-admin) |

Настройки, которые начинаются с `antiDupe`, а также `pvpMaxToPalDamage` и `pveMaxToPalBanThreshold` уже ничего не делали, и их больше нет.

## Админы {#admins}

У игроков, которые входят через `/AdminPassword`, теперь роль `Game admin`. PalDefender заполняет её по вашим старым настройкам, чтобы им было можно то же, что и раньше. Тому, у кого есть своя роль, можно только то, что она разрешает.

## REST API {#rest-api}

Старых адресов больше нет. У каждого есть новый, см. [переход с версии 1](../api/moving.md). Токену с `REST.*` теперь может быть доступно гораздо больше, чем раньше, поэтому проверьте свои токены.

## Как вернуться {#going-back}

Остановите сервер, верните старые файлы и свою копию папки `PalDefender` и запустите его. [Вики версии 1](https://ultimeit.github.io/PalDefender/) по-прежнему доступна онлайн.
