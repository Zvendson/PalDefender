# Dalla versione 1 alla 2.0

PalDefender 2.0 riprende impostazioni, ban, whitelist, modelli e regole di importazione dalla versione 1.10. Due cose potrebbero richiedere il tuo intervento: gli strumenti che usano la REST API, e gli admin che usavano trucchi.

## Prima di aggiornare {#before-you-update}

1. Se la tua versione è precedente alla 1.10, avvia una volta la 1.10.2. Solo quella riprende le impostazioni più vecchie.
2. Fai una copia della cartella `PalDefender`. Ti serve se vuoi tornare indietro.
3. Aggiorna i tuoi strumenti che usano la REST API, vedi sotto.

## Cosa si trasferisce da solo {#what-moves-by-itself}

Il primo avvio legge i vecchi nomi e salva quelli nuovi:

| Prima | Ora |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (al contrario) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (al contrario) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Regole per i giocatori](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | Il ruolo [Game admin](roles.md#game-admin) |

Le impostazioni che iniziano con `antiDupe`, così come `pvpMaxToPalDamage` e `pveMaxToPalBanThreshold`, non avevano più alcun effetto e sono state rimosse.

## Admin {#admins}

I giocatori che accedono con `/AdminPassword` ora hanno il ruolo `Game admin`. PalDefender lo compila dalle tue vecchie impostazioni, così possono fare ciò che potevano prima. Chi ha un ruolo proprio può fare solo ciò che quel ruolo consente.

## REST API {#rest-api}

I vecchi indirizzi non esistono più. Ognuno ne ha uno nuovo, vedi [passare dalla versione 1](../api/moving.md). Un token con `REST.*` ora può fare molto più di prima, quindi controlla i tuoi token.

## Tornare indietro {#going-back}

Ferma il server, rimetti i vecchi file e la tua copia della cartella `PalDefender`, e avvialo. La [wiki della versione 1](https://ultimeit.github.io/PalDefender/) resta online.
