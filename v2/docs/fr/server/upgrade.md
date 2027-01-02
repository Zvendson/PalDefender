# De la version 1 à la 2.0

PalDefender 2.0 reprend vos paramètres, bannissements, liste blanche, modèles et règles d'importation de la version 1.10. Deux choses peuvent demander votre intervention : les outils qui utilisent la REST API, et les admins qui utilisaient des triches.

## Avant la mise à jour {#before-you-update}

1. Si votre version est antérieure à la 1.10, démarrez une fois la 1.10.2. Elle seule reprend les paramètres les plus anciens.
2. Faites une copie du dossier `PalDefender`. Vous en aurez besoin si vous voulez revenir en arrière.
3. Mettez à jour vos outils qui utilisent la REST API, voir ci-dessous.

## Ce qui est repris automatiquement {#what-moves-by-itself}

Le premier démarrage lit les anciens noms et enregistre les nouveaux :

| Avant | Maintenant |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (valeur inversée) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (valeur inversée) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Règles pour les joueurs](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | Le rôle [Game admin](roles.md#game-admin) |

Les paramètres qui commencent par `antiDupe`, ainsi que `pvpMaxToPalDamage` et `pveMaxToPalBanThreshold`, n'avaient plus aucun effet et ont été supprimés.

## Admins {#admins}

Les joueurs qui se connectent avec `/AdminPassword` ont maintenant le rôle `Game admin`. PalDefender le remplit à partir de vos anciens paramètres, pour qu'ils puissent faire ce qu'ils pouvaient faire avant. Quiconque a son propre rôle ne peut faire que ce que ce rôle autorise.

## REST API {#rest-api}

Les anciennes adresses n'existent plus. Chacune en a une nouvelle, voir [passer de la version 1 à la version 2](../api/moving.md). Un jeton avec `REST.*` peut maintenant faire bien plus qu'avant : vérifiez donc vos jetons.

## Revenir en arrière {#going-back}

Arrêtez le serveur, remettez les anciens fichiers et votre copie du dossier `PalDefender`, puis démarrez-le. Le [wiki de la version 1](https://zvendson.github.io/PalDefender/) reste en ligne.
