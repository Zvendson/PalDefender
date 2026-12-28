# Von Version 1 auf 2.0

PalDefender 2.0 übernimmt deine Einstellungen, Banns, Whitelist, Vorlagen und Importregeln aus Version 1.10. Um zwei Dinge musst du dich vielleicht selbst kümmern: Werkzeuge, die die REST API nutzen, und Admins, die Cheats benutzt haben.

## Vor dem Update {#before-you-update}

1. Ist deine Version älter als 1.10, starte einmal 1.10.2. Nur diese Version übernimmt die ältesten Einstellungen.
2. Mach eine Kopie des Ordners `PalDefender`. Du brauchst sie, wenn du zurück möchtest.
3. Aktualisiere deine Werkzeuge, die die REST API nutzen, siehe unten.

## Was von selbst umzieht {#what-moves-by-itself}

Der erste Start liest die alten Namen und speichert die neuen:

| Früher | Heute |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (umgekehrt) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (umgekehrt) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Spielerregeln](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | Die Rolle [Game admin](roles.md#game-admin) |

Die Einstellungen, die mit `antiDupe` beginnen, sowie `pvpMaxToPalDamage` und `pveMaxToPalBanThreshold` hatten keine Wirkung mehr und sind weg.

## Admins {#admins}

Spieler, die sich mit `/AdminPassword` anmelden, haben jetzt die Rolle `Game admin`. PalDefender füllt sie aus deinen alten Einstellungen, damit sie dürfen, was sie vorher konnten. Wer eine eigene Rolle hat, darf nur, was diese Rolle erlaubt.

## REST API {#rest-api}

Die alten Adressen gibt es nicht mehr. Jede hat eine neue, siehe [Umstieg von Version 1](../api/moving.md). Ein Token mit `REST.*` darf jetzt vielleicht viel mehr als vorher, prüfe also deine Token.

## Zurück zur alten Version {#going-back}

Halte den Server an, spiel die alten Dateien und deine Kopie des Ordners `PalDefender` wieder ein und starte ihn. Das [Wiki von Version 1](https://ultimeit.github.io/PalDefender/) bleibt online.
