# Impostazioni

Tutte le impostazioni sono in `PalDefender/Config.json`. PalDefender crea il file al primo avvio e dopo un aggiornamento aggiunge le impostazioni nuove con il loro valore predefinito. Non cambia mai un valore impostato da te.

- **Nel gioco**: *Impostazioni del server* nella finestra. Una modifica ha effetto subito.
- **Nel file**: salvalo, poi scrivi `/reloadcfg` nella chat o tramite RCON. Il server può restare in funzione.

![Le impostazioni nella finestra](../../assets/client/server-settings.png)

!!! note "I simboli nelle tabelle"
    :material-key: All'inizio può cambiarla solo il proprietario. :material-restart: Richiede un riavvio del server.

Se PalDefender non riesce a leggere il file, per esempio perché manca una virgola, lo segnala nel log, mantiene le impostazioni di prima e non tocca il file. Correggilo e scrivi `/reloadcfg`. JSON non ammette commenti né una virgola dopo l'ultima voce.

## Punizioni e avvertimenti {#punishments}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Comunica ai giocatori in chat che sono stati sorpresi a barare. |
| `shouldWarnCheatersReason` | `false` | Dice loro anche per cosa sono stati sorpresi. |
| `shouldKickCheaters` | `true` | Espelle i giocatori sorpresi a barare. |
| `shouldBanCheaters` | `false` | Banna i giocatori sorpresi a barare. |
| `shouldIPBanCheaters` | `false` | Banna l'indirizzo IP dei giocatori sorpresi a barare. Chi usa lo stesso indirizzo viene bannato con loro. |
| `allowPlayerReports` | `true` | Consente ai giocatori di segnalare altri agli admin con /report in chat. |
| `warningsUntilKick` | `0` | Da questo numero di avvertimenti degli admin in poi, ogni nuovo avvertimento espelle anche il giocatore. 0 per mai. |
| `warningsUntilBan` | `0` | Da questo numero di avvertimenti degli admin in poi, ogni nuovo avvertimento banna anche il giocatore. 0 per mai. |
| `warningBanMinutes` | `0` | Quanto dura un ban per troppi avvertimenti, in minuti. 0 per sempre. |

## Controlli anti-trucco {#checks}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Rileva i giocatori che creano oggetti dal nulla. |
| `itemDupeDetectionEnabled` | `true` | Blocca lo spostamento o l'acquisto di un numero negativo di oggetti, che li duplica. |
| `inventoryProtectionEnabled` | `true` | Impedisce ai giocatori di prendere o distruggere oggetti altrui. |
| `containerAccessDetectionEnabled` | `true` | Rileva i giocatori che accedono a contenitori non loro. |
| `fleaMarketDetectionEnabled` | `true` | Rileva i trucchi al mercatino. |
| `fishingDetectionEnabled` | `true` | Blocca la cattura di pesci senza pescarli e il consumo delle esche altrui. |
| `palAccessDetectionEnabled` | `true` | Blocca il prendere, spostare, liberare o vendere i Pal di altri giocatori. |
| `impersonationDetectionEnabled` | `true` | Blocca le richieste a nome di un altro giocatore e la nomina di un capogilda senza esserlo. |
| `malformedRequestDetectionEnabled` | `true` | Blocca le richieste con valori che possono mandare in crash il server. |
| `rewardDetectionEnabled` | `true` | Blocca le ricompense per emote che nessun NPC dà e gli ordini di pesci senza pagare. |
| `attackSkillDetectionEnabled` | `true` | Blocca l'assegnazione ai Pal di abilità d'attacco che non hanno imparato, o più di quante ne entrano. |
| `baseCampDupeDetectionEnabled` | `true` | Blocca la costruzione proprio al bordo di una base, che duplica gli oggetti. |
| `flyDetectionEnabled` | `true` | Rileva i giocatori che volano senza un Pal su cui volare. |
| `interactionDistanceDetectionEnabled` | `true` | Rileva i giocatori che raccolgono o usano cose troppo lontane. |
| `lockedRecipeDetectionEnabled` | `true` | Blocca la creazione di ciò che un giocatore non ha ancora sbloccato. |
| `workbenchRecipeDetectionEnabled` | `true` | Blocca le ricette su un banco da lavoro che non le ha. |
| `techPointDetectionEnabled` | `true` | Blocca lo sblocco di tecnologie senza punti sufficienti. |
| `palSphereDetectionEnabled` | `true` | Rileva i giocatori che lanciano Sfere Pal che non hanno. |
| `illegalSphereDetectionEnabled` | `true` | Rileva i giocatori che usano Sfere Pal che nessuno può ottenere nel gioco. |
| `palStatsDetectionEnabled` | `true` | Rileva i giocatori che aumentano le statistiche di un Pal in modi non consentiti dal gioco. |
| `punishIllegalPalStats` | `true` | Li punisce anche. Se disattivato, lo scrive solo nel log. |
| `surgeryDetectionEnabled` | `true` | Blocca gli interventi chirurgici sui Pal senza parlare con il medico. |
| `punishSurgeryExploit` | `true` | Punisce anche chi prova un intervento chirurgico senza il medico. Se disattivato, lo scrive solo nel log. |
| `debugFunctionDetectionEnabled` | `true` | Rileva i giocatori che usano le funzioni del gioco per sviluppatori. |
| `forgedDamageDetectionEnabled` | `true` | Rileva danni e uccisioni che un giocatore si limita a dichiarare. |
| `pvpDetectionEnabled` | `true` | Rileva danni ad altri giocatori e ai loro Pal quando il server non li consente. |
| `liftDetectionEnabled` | `true` | Impedisce ai giocatori di sollevare altri giocatori e i loro Pal. |
| `dismantleDetectionEnabled` | `true` | Impedisce ai giocatori di smantellare gli edifici altrui. |
| `renameDetectionEnabled` | `true` | Impedisce ai giocatori di rinominare altri giocatori. |
| `doubleLoginDetectionEnabled` | `true` | Rifiuta l'ingresso a un account già presente sul server. |

## Resistenza, danni e proiettili {#stamina}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Rileva i giocatori la cui resistenza non cala mai. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Per quanti secondi deve continuare prima di essere considerato un trucco. |
| `damageCheatDetectionEnabled` | `true` | Rileva i giocatori che infliggono più danni di quanto possano. |
| `damageCheatDetectionTolerancePercent` | `25` | Quanto in più del possibile viene ancora accettato, in percentuale. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Quante volte può essere moltiplicata la potenza dell'arma di un colpo. |
| `ammoCheatDetectionEnabled` | `true` | Rileva armi con munizioni impossibili. |

## Raccolta da lontano {#picking-up}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Impedisce ai giocatori di raccogliere cose da lontano. |
| `antiVacuumMaxPickupDistance` | `800` | Quanto può essere lontano un oggetto per poterlo raccogliere. 100 equivale a un metro. |
| `antiVacuumBlockAutoPickup` | `true` | Controlla gli oggetti a terra. |
| `antiVacuumBlockRelicObtain` | `true` | Controlla le Statue di Lifmunk nel mondo. |
| `antiVacuumBlockNoteObtain` | `true` | Controlla le note nel mondo. |
| `antiVacuumBlockEggPickup` | `true` | Blocca la raccolta automatica delle uova. |
| `antiVacuumShowBlockMessage` | `true` | Dice al giocatore che era troppo lontano. |
| `antiVacuumBlockMessage` | un testo | Ciò che leggono quando sono troppo lontani. |

## Chi può entrare {#joining}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Lascia entrare solo i giocatori nella whitelist. |
| `whitelistMessage` | un testo | Ciò che leggono i giocatori non in whitelist. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Rifiuta i giocatori il cui nome contiene uno di questi testi. Le maiuscole contano. |
| `uniquePlayerNames` | `true` | Impedisce che due giocatori abbiano lo stesso nome, maiuscole o minuscole. Chi entra con un nome già preso riceve un numero alla fine. |
| `reservedNames` | [un elenco](moderation.md#names) | Nomi che nessun giocatore può avere, maiuscoli o minuscoli; * sta per qualsiasi cosa. Chi entra con uno di questi si chiama Player e un numero. Nessuno può avere il nome di PalDefender, anche senza questa lista. |

## Chat e testi {#texts}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `language` | `en` | La lingua che PalDefender parla in chat e ai giocatori. I file di log restano in inglese. |
| `chatSenderName` | `PalDefender` | Il nome con cui PalDefender scrive nella chat. Il gioco mostra SYSTEM in blu e ogni altro nome in bianco, e i messaggi lunghi arrivano in più parti sotto un altro nome. |
| `MOTD` | tre righe | Ciò che i giocatori leggono in chat quando entrano, riga per riga. {PlayerName} e {ServerName} vengono compilati. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Blocca i messaggi in chat che contengono una di queste parole. Gli admin del gioco possono scriverle. |
| `allowWhispers` | `true` | Permette ai giocatori di scriversi in privato con /w e di rispondere con /r. Gli admin possono leggerlo nella cronologia. |
| `hideChatFromOthers` | `true` | Invia la chat di gilda, la chat per i giocatori vicini e i messaggi privati solo ai giocatori che possono leggerli. Senza, il gioco di ogni giocatore li riceve tutti e si limita a nasconderli. |
| `chatBypassWait` | `true` | Permette ai giocatori di scrivere senza limiti di velocità. Se disattivata, mantiene la pausa imposta dal gioco. |
| `chatMessageMaxLen` | `128` | Quanto può essere lunga una riga in chat. PalDefender divide quelle più lunghe in più righe e non accetta comandi più lunghi. |

## Annunci in chat {#announcements}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `announceConnections` | `false` | Annuncia in chat chi entra ed esce. |
| `announceAdminConnections` | `false` | Lo dice anche degli admin. |
| `announcePunishments` | `false` | Annuncia in chat chi è stato espulso o bannato perché barava. |
| `announcePlayerDeaths` | `false` | Annuncia in chat chi è morto, e come. |
| `announceOpenOilrigBoxes` | `false` | Annuncia in chat chi ha aperto l'ultimo forziere di una piattaforma petrolifera. |
| `announceHelicopterKills` | `false` | Annuncia in chat chi ha abbattuto l'elicottero di una piattaforma petrolifera. |
| `announcePlayerSummons` | `false` | Annuncia in chat quali boss delle invasioni evocano i giocatori. |
| `announceAdminSummons` | `false` | Annuncia in chat quali Pal generano gli admin, e dove. |
| `announceAdminSummonsKill` | `true` | Annuncia in chat chi ha ucciso un Pal generato da un admin. |

## Regole del gioco {#rules}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Disattiva la rinascita d'emergenza nel menu del gioco. |
| `palStatsMaxRank` | `-1` | Fino a dove i giocatori possono aumentare le statistiche di un Pal. 0 per niente, -1 fin dove lo consente il gioco. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | Gli ID dei Pal che non possono lavorare in una base. Le varianti, come i Pal alfa, richiedono una voce propria. |
| `oilrigChestLockSeconds` | `300` | Per quanti secondi solo la gilda che ha abbattuto l'elicottero può aprire l'ultimo forziere di una grande piattaforma petrolifera. 0 per disattivare il blocco. |
| `droppedPalPickupRange` | `99999` | Quanto può essere lontano un Pal lasciato cadere per raccoglierlo. 100 è un metro. |
| `treeHitPauseSeconds` | `0.1` | Quanti secondi devono passare tra due colpi agli alberi. |
| `pvpMaxToBuildingDamage` | `100` | Il danno massimo che un colpo infligge agli edifici altrui. 0 per nessuno. |

## Cronologia dei giocatori {#history}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Conserva ciò che fanno giocatori e admin. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Per quanti giorni viene conservato; il più vecchio viene eliminato. 0 per sempre. |
| `recordPositions` :material-key: | `true` | Registra dove si trovano i giocatori, per i percorsi e la mappa di calore sulla mappa. La cronologia deve essere attiva. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Per quanti giorni vengono conservate le posizioni dei giocatori, ma non più a lungo del resto della cronologia. 32 giocatori che non si fermano mai occupano 6 MB al giorno. |
| `shareChatHistory` | `true` | Consente a ogni giocatore con PalDefender Client di leggere la chat globale, non solo agli admin. |
| `shareChatSinceFirstJoin` | `true` | Leggono solo ciò che è stato scritto dal loro primo ingresso. |

## File di log {#logs}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `logChat` | `true` | Scrive la chat nel log. |
| `logPlayerLogins` | `true` | Scrive nel log chi entra ed esce. |
| `logPlayerDeaths` | `true` | Scrive nel log chi è morto, e come. |
| `logPlayerBuildings` | `true` | Scrive nel log cosa costruiscono e smantellano i giocatori. |
| `logPlayerSummons` | `true` | Scrive nel log quali boss delle invasioni evocano i giocatori. |
| `logPlayerCaptures` | `true` | Scrive nel log quali Pal catturano i giocatori. |
| `logCraftings` | `true` | Scrive nel log cosa creano i giocatori. |
| `logTechUnlocks` | `true` | Scrive nel log quali tecnologie sbloccano i giocatori. |
| `logFleaMarket` | `true` | Scrive nel log cosa si vende e compra al mercatino. |
| `logOpenOilrigBoxes` | `true` | Scrive nel log chi apre le casse delle piattaforme petrolifere. |
| `logHelicopterKills` | `true` | Scrive nel log chi abbatte gli elicotteri delle piattaforme petrolifere. |
| `logPlayerDamage` | `false` | Scrive nel log i danni inflitti dai giocatori. Sono molti. |
| `logSummonDamage` | `true` | Scrive in un file a parte ogni colpo dato e ricevuto da un Pal generato. |
| `logAllDamage` | `false` | Scrive in un file a parte ogni colpo su chiunque. Su un server affollato sono molti. |
| `logPlayerIP` | `true` | Scrive l'indirizzo IP dei giocatori accanto al nome. |
| `logPlayerUID` | `false` | Scrive il PlayerUId dei giocatori accanto al nome. |
| `savePlayerIPs` | `true` | Conserva gli indirizzi IP dei giocatori in Players.json. |
| `logRCON` | `false` | Scrive nel log i comandi ricevuti via RCON. |
| `logNetworking` | `false` | Scrive in un file a parte ciò che i giochi dei giocatori chiedono al server. È molto. |
| `logNetworkingToConsole` | `true` | Lo mostra anche nella console del server. |

## Webhook di Discord {#webhooks}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | vuoto | Dove PalDefender pubblica la chat. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | vuoto | Dove PalDefender pubblica la chat delle gilde. |
| `PalWebhooks.webhookURL_Commands` :material-key: | vuoto | Dove PalDefender pubblica i comandi usati. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | vuoto | Dove PalDefender pubblica chi è morto. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | vuoto | Dove PalDefender pubblica chi entra ed esce. |
| `PalWebhooks.webhookURL_Summons` :material-key: | vuoto | Dove PalDefender pubblica ciò che viene evocato. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | vuoto | Dove PalDefender pubblica ciò che succede sulle piattaforme petrolifere. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | vuoto | Dove PalDefender pubblica chi viene sorpreso a barare. |

## Comandi admin {#commands}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Accetta i comandi admin in chat solo dagli indirizzi IP admin. |
| `adminIPs` :material-key: | `127.0.0.1` | Gli indirizzi IP degli admin. |
| `adminAutoLogin` :material-key: | `false` | Rende admin del gioco chiunque entri da un indirizzo IP admin, senza password. |
| `allowGodmodeOnehit` :material-key: | `false` | Gli admin in godmode uccidono con un solo colpo. |
| `preventAdminPasswordInChat` :material-key: | `true` | Blocca i messaggi in chat che contengono la password admin del server. |

## Server e RCON {#server}

| Impostazione | Predefinito | Cosa fa |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Ferma il server se PalDefender non riesce ad avviarsi, così non gira mai senza protezione. |
| `RCONTimeout` | `31` | Dopo quanti secondi senza comandi una connessione RCON viene chiusa. |
| `RCONbase64` | `false` | Legge come Base64 tutto ciò che arriva via RCON e si può leggere così. PalDefender riconosce Base64 anche senza questo, quindi non serve quasi mai. |

## Il messaggio del giorno {#motd}

`MOTD` è un elenco di righe. PalDefender sostituisce queste parole:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Lingue {#languages}

`language` accetta uno di questi valori: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Vale per i messaggi nella chat, le risposte ai comandi, i motivi di espulsioni e ban, e la REST API. I file di log e la console restano in inglese, e così i nomi di oggetti e Pal. PalDefender traduce i propri testi predefiniti, come `MOTD`, finché non li cambi.
