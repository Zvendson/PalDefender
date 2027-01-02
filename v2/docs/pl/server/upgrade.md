# Z wersji 1 do 2.0

PalDefender 2.0 przejmuje twoje ustawienia, bany, białą listę, szablony i zasady importu z wersji 1.10. Dwie rzeczy mogą wymagać twojej ręki: narzędzia, które używają REST API, i admini, którzy używali oszustw.

## Zanim zaktualizujesz {#before-you-update}

1. Jeśli twoja wersja jest starsza niż 1.10, uruchom raz 1.10.2. Tylko ona przejmuje najstarsze ustawienia.
2. Zrób kopię folderu `PalDefender`. Będzie potrzebna, jeśli zechcesz wrócić.
3. Zaktualizuj swoje narzędzia, które używają REST API, patrz niżej.

## Co przenosi się samo {#what-moves-by-itself}

Pierwsze uruchomienie odczytuje stare nazwy i zapisuje nowe:

| Było | Jest teraz |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (na odwrót) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (na odwrót) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Zasady dla graczy](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | Rola [Game admin](roles.md#game-admin) |

Ustawienia, które zaczynają się od `antiDupe`, oraz `pvpMaxToPalDamage` i `pveMaxToPalBanThreshold` nic już nie robiły i zostały usunięte.

## Admini {#admins}

Gracze, którzy logują się przez `/AdminPassword`, mają teraz rolę `Game admin`. PalDefender wypełnia ją na podstawie twoich starych ustawień, aby mogli robić to, co wcześniej. Kto ma własną rolę, może robić tylko to, na co ona pozwala.

## REST API {#rest-api}

Starych adresów już nie ma. Każdy ma nowy odpowiednik, zobacz [przejście z wersji 1](../api/moving.md). Token z `REST.*` może teraz znacznie więcej niż wcześniej, więc sprawdź swoje tokeny.

## Powrót {#going-back}

Zatrzymaj serwer, przywróć stare pliki i swoją kopię folderu `PalDefender`, a potem uruchom serwer. [Wiki wersji 1](https://zvendson.github.io/PalDefender/) nadal jest dostępna online.
