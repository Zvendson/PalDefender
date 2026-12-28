# Einstellungen

Alle Einstellungen stehen in `PalDefender/Config.json`. PalDefender legt die Datei beim ersten Start an und ergänzt nach einem Update neue Einstellungen mit ihrem Standardwert. Einen Wert, den du gesetzt hast, ändert es nie.

- **Im Spiel**: *Servereinstellungen* im Fenster. Eine Änderung wirkt sofort.
- **In der Datei**: Speichere sie und schreib dann `/reloadcfg` in den Chat oder über RCON. Der Server kann dabei weiterlaufen.

![Die Einstellungen im Fenster](../../assets/client/server-settings.png)

!!! note "Die Zeichen in den Tabellen"
    :material-key: Anfangs darf nur der Besitzer sie ändern. :material-restart: Der Server muss dafür neu gestartet werden.

Kann PalDefender die Datei nicht lesen, zum Beispiel weil ein Komma fehlt, meldet es das im Log, behält die bisherigen Einstellungen und rührt die Datei nicht an. Korrigiere sie und schreib `/reloadcfg`. JSON kennt keine Kommentare und kein Komma nach dem letzten Eintrag.

## Strafen und Verwarnungen {#punishments}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Sagt Spielern im Chat, dass sie beim Cheaten erwischt wurden. |
| `shouldWarnCheatersReason` | `false` | Sagt ihnen auch, womit sie erwischt wurden. |
| `shouldKickCheaters` | `true` | Kickt Spieler, die beim Cheaten erwischt werden. |
| `shouldBanCheaters` | `false` | Bannt Spieler, die beim Cheaten erwischt werden. |
| `shouldIPBanCheaters` | `false` | Bannt die IP-Adresse von Spielern, die beim Cheaten erwischt werden. Andere hinter derselben Adresse werden mitgebannt. |
| `allowPlayerReports` | `true` | Lässt Spieler mit /report im Chat andere den Admins melden. |
| `warningsUntilKick` | `0` | Ab so vielen Verwarnungen durch Admins kickt jede neue den Spieler auch. 0 für nie. |
| `warningsUntilBan` | `0` | Ab so vielen Verwarnungen durch Admins bannt jede neue den Spieler auch. 0 für nie. |
| `warningBanMinutes` | `0` | Wie lange ein Bann wegen zu vieler Verwarnungen dauert, in Minuten. 0 für immer. |

## Cheat-Prüfungen {#checks}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Erwischt Spieler, die Gegenstände aus dem Nichts erzeugen. |
| `itemDupeDetectionEnabled` | `true` | Blockiert das Verschieben oder Kaufen einer negativen Anzahl von Gegenständen, das sie dupliziert. |
| `inventoryProtectionEnabled` | `true` | Verhindert, dass Spieler Gegenstände anderer nehmen oder zerstören. |
| `containerAccessDetectionEnabled` | `true` | Erwischt Spieler, die in Behälter greifen, die ihnen nicht gehören. |
| `fleaMarketDetectionEnabled` | `true` | Fängt Cheats auf dem Flohmarkt ab. |
| `fishingDetectionEnabled` | `true` | Blockiert das Fangen von Fischen ohne zu angeln und das Verbrauchen fremder Köder. |
| `palAccessDetectionEnabled` | `true` | Blockiert das Nehmen, Verschieben, Freilassen und Verkaufen der Pals anderer Spieler. |
| `impersonationDetectionEnabled` | `true` | Blockiert Anfragen im Namen eines anderen Spielers und das Ernennen eines Gildenmeisters, ohne selbst einer zu sein. |
| `malformedRequestDetectionEnabled` | `true` | Blockiert Anfragen mit Werten, die den Server abstürzen lassen können. |
| `rewardDetectionEnabled` | `true` | Blockiert Belohnungen für Emotes, die kein NPC gibt, und das Bestellen von Fischen, ohne zu bezahlen. |
| `attackSkillDetectionEnabled` | `true` | Blockiert, dass Pals Angriffsfähigkeiten bekommen, die sie nicht gelernt haben, oder mehr als passen. |
| `baseCampDupeDetectionEnabled` | `true` | Blockiert das Bauen ganz am Rand eines Lagers, das Gegenstände dupliziert. |
| `flyDetectionEnabled` | `true` | Erwischt Spieler, die ohne Flug-Pal fliegen. |
| `interactionDistanceDetectionEnabled` | `true` | Erwischt Spieler, die zu weit entfernte Dinge aufheben oder benutzen. |
| `lockedRecipeDetectionEnabled` | `true` | Blockiert das Herstellen von Dingen, die ein Spieler noch nicht freigeschaltet hat. |
| `workbenchRecipeDetectionEnabled` | `true` | Blockiert Rezepte an einer Werkbank, die sie nicht hat. |
| `techPointDetectionEnabled` | `true` | Blockiert das Freischalten von Technologien ohne genügend Technologiepunkte. |
| `palSphereDetectionEnabled` | `true` | Erwischt Spieler, die Pal-Sphären werfen, die sie nicht haben. |
| `illegalSphereDetectionEnabled` | `true` | Erwischt Spieler, die Pal-Sphären benutzen, die man im Spiel nicht bekommen kann. |
| `palStatsDetectionEnabled` | `true` | Erwischt Spieler, die die Werte eines Pals auf eine Weise erhöhen, die das Spiel nicht erlaubt. |
| `punishIllegalPalStats` | `true` | Bestraft sie auch. Aus schreibt es nur ins Log. |
| `surgeryDetectionEnabled` | `true` | Blockiert Operationen an Pals ohne Gespräch mit dem Arzt. |
| `punishSurgeryExploit` | `true` | Bestraft auch Spieler, die ohne den Arzt eine Operation versuchen. Aus schreibt es nur ins Log. |
| `debugFunctionDetectionEnabled` | `true` | Erwischt Spieler, die die Entwicklerfunktionen des Spiels benutzen. |
| `forgedDamageDetectionEnabled` | `true` | Fängt Schaden und Kills ab, die ein Spieler nur behauptet. |
| `pvpDetectionEnabled` | `true` | Fängt Schaden an anderen Spielern und ihren Pals ab, wenn der Server ihn nicht erlaubt. |
| `liftDetectionEnabled` | `true` | Verhindert, dass Spieler andere Spieler und ihre Pals hochheben. |
| `dismantleDetectionEnabled` | `true` | Verhindert, dass Spieler die Gebäude anderer abreißen. |
| `renameDetectionEnabled` | `true` | Verhindert, dass Spieler andere Spieler umbenennen. |
| `doubleLoginDetectionEnabled` | `true` | Lehnt den Beitritt eines Accounts ab, der schon auf dem Server ist. |

## Ausdauer, Schaden und Munition {#stamina}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Erwischt Spieler, deren Ausdauer nie sinkt. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Wie viele Sekunden das anhalten muss, bevor es als Cheat zählt. |
| `damageCheatDetectionEnabled` | `true` | Erwischt Spieler, die mehr Schaden machen, als sie können. |
| `damageCheatDetectionTolerancePercent` | `25` | Um wie viel Prozent mehr als möglich noch durchgelassen wird. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Das Wievielfache der Waffenstärke ein Treffer haben darf. |
| `ammoCheatDetectionEnabled` | `true` | Erwischt Waffen mit unmöglicher Munition. |

## Aufheben aus der Ferne {#picking-up}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Verhindert, dass Spieler Dinge aus der Ferne aufheben. |
| `antiVacuumMaxPickupDistance` | `800` | Wie weit entfernt etwas sein darf, um es aufzuheben. 100 ist ein Meter. |
| `antiVacuumBlockAutoPickup` | `true` | Prüft Gegenstände am Boden. |
| `antiVacuumBlockRelicObtain` | `true` | Prüft Lifmunk-Statuetten in der Welt. |
| `antiVacuumBlockNoteObtain` | `true` | Prüft Notizen in der Welt. |
| `antiVacuumBlockEggPickup` | `true` | Blockiert das automatische Aufsammeln von Eiern. |
| `antiVacuumShowBlockMessage` | `true` | Sagt dem Spieler, dass er zu weit weg war. |
| `antiVacuumBlockMessage` | ein Text | Was sie lesen, wenn sie zu weit weg sind. |

## Wer beitreten darf {#joining}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Lässt nur Spieler beitreten, die auf der Whitelist stehen. |
| `whitelistMessage` | ein Text | Was Spieler lesen, die nicht auf der Whitelist stehen. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Lehnt den Beitritt von Spielern ab, deren Name einen dieser Texte enthält. Großschreibung zählt. |
| `uniquePlayerNames` | `true` | Verhindert, dass zwei Spieler denselben Namen haben, egal ob groß oder klein geschrieben. Wer mit einem vergebenen Namen beitritt, bekommt eine Zahl dahinter. |
| `reservedNames` | [eine Liste](moderation.md#names) | Namen, die kein Spieler haben darf, egal ob groß oder klein; * steht für alles. Wer mit einem davon beitritt, heißt Player und eine Zahl. PalDefenders eigenen Namen kann niemand haben, auch ohne diese Liste. |

## Chat und Texte {#texts}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `language` | `en` | Die Sprache, die PalDefender im Chat und zu Spielern spricht. Logdateien bleiben auf Englisch. |
| `chatSenderName` | `PalDefender` | Der Name, unter dem PalDefender im Chat schreibt. Das Spiel zeigt SYSTEM blau und jeden anderen Namen weiß, und lange Nachrichten kommen unter einem anderen Namen in mehreren Teilen. |
| `MOTD` | drei Zeilen | Was Spieler beim Beitritt im Chat lesen, Zeile für Zeile. {PlayerName} und {ServerName} werden eingesetzt. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Hält Chatnachrichten mit einem dieser Wörter zurück. Admins des Spiels dürfen sie schreiben. |
| `allowWhispers` | `true` | Lässt Spieler einander mit /w privat schreiben und mit /r antworten. Admins können es im Verlauf lesen. |
| `hideChatFromOthers` | `true` | Sendet den Gildenchat, den Chat für Spieler in der Nähe und private Nachrichten nur an die Spieler, die sie lesen dürfen. Ohne diese Einstellung erhält das Spiel jedes Spielers alle Nachrichten und blendet sie nur aus. |
| `chatBypassWait` | `true` | Lässt Spieler so schnell schreiben, wie sie wollen. Bei Aus bleibt die vom Spiel eingefügte Pause erhalten. |
| `chatMessageMaxLen` | `128` | Wie lang eine Zeile im Chat sein darf. PalDefender teilt längere eigene in mehrere und nimmt keine längeren Befehle an. |

## Durchsagen im Chat {#announcements}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `announceConnections` | `false` | Sagt im Chat, wer beitritt und geht. |
| `announceAdminConnections` | `false` | Sagt es auch bei Admins. |
| `announcePunishments` | `false` | Sagt im Chat, wer wegen Cheatens gekickt oder gebannt wurde. |
| `announcePlayerDeaths` | `false` | Sagt im Chat, wer gestorben ist und wie. |
| `announceOpenOilrigBoxes` | `false` | Sagt im Chat, wer die letzte Truhe einer Bohrinsel geöffnet hat. |
| `announceHelicopterKills` | `false` | Sagt im Chat, wer den Helikopter einer Bohrinsel abgeschossen hat. |
| `announcePlayerSummons` | `false` | Sagt im Chat, welche Überfallbosse Spieler beschwören. |
| `announceAdminSummons` | `false` | Sagt im Chat, welche Pals Admins spawnen und wo. |
| `announceAdminSummonsKill` | `true` | Sagt im Chat, wer einen von einem Admin gespawnten Pal getötet hat. |

## Spielregeln {#rules}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Schaltet den Not-Respawn im Spielmenü ab. |
| `palStatsMaxRank` | `-1` | Wie weit Spieler die Werte eines Pals erhöhen dürfen. 0 für gar nicht, -1 für so weit, wie das Spiel erlaubt. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | Die IDs von Pals, die in keinem Lager arbeiten können. Varianten wie Alpha-Pals brauchen einen eigenen Eintrag. |
| `oilrigChestLockSeconds` | `300` | Wie viele Sekunden lang nur die Gilde, die den Helikopter abgeschossen hat, die letzte Truhe einer großen Bohrinsel öffnen darf. 0 für keine Sperre. |
| `droppedPalPickupRange` | `99999` | Wie weit entfernt ein fallen gelassener Pal sein darf, um ihn aufzuheben. 100 ist ein Meter. |
| `treeHitPauseSeconds` | `0.1` | Wie viele Sekunden zwischen zwei Treffern auf Bäume vergehen müssen. |
| `pvpMaxToBuildingDamage` | `100` | Der maximale Schaden, den ein Treffer an den Gebäuden anderer verursacht. 0 für keinen. |

## Spielerverlauf {#history}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Speichert, was Spieler und Admins tun. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Wie viele Tage das aufbewahrt wird; Älteres wird gelöscht. 0 für immer. |
| `recordPositions` :material-key: | `true` | Speichert, wo Spieler sind, für Spuren und die Heatmap auf der Karte. Dafür muss der Verlauf eingeschaltet sein. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Wie viele Tage die Orte der Spieler aufbewahrt werden, aber nicht länger als der übrige Verlauf. 32 Spieler, die nie ruhen, brauchen 6 MB am Tag. |
| `shareChatHistory` | `true` | Lässt jeden Spieler mit dem PalDefender Client den globalen Chat lesen, nicht nur Admins. |
| `shareChatSinceFirstJoin` | `true` | Sie lesen nur, was seit ihrem ersten Beitritt geschrieben wurde. |

## Logdateien {#logs}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `logChat` | `true` | Schreibt den Chat ins Log. |
| `logPlayerLogins` | `true` | Schreibt ins Log, wer beitritt und geht. |
| `logPlayerDeaths` | `true` | Schreibt ins Log, wer gestorben ist und wie. |
| `logPlayerBuildings` | `true` | Schreibt ins Log, was Spieler bauen und abreißen. |
| `logPlayerSummons` | `true` | Schreibt ins Log, welche Überfallsbosse Spieler beschwören. |
| `logPlayerCaptures` | `true` | Schreibt ins Log, welche Pals Spieler fangen. |
| `logCraftings` | `true` | Schreibt ins Log, was Spieler herstellen. |
| `logTechUnlocks` | `true` | Schreibt ins Log, welche Technologien Spieler freischalten. |
| `logFleaMarket` | `true` | Schreibt ins Log, was auf dem Flohmarkt verkauft und gekauft wird. |
| `logOpenOilrigBoxes` | `true` | Schreibt ins Log, wer die Truhen der Bohrinseln öffnet. |
| `logHelicopterKills` | `true` | Schreibt ins Log, wer Helikopter von Bohrinseln abschießt. |
| `logPlayerDamage` | `false` | Schreibt den Schaden, den Spieler machen, ins Log. Das ist viel. |
| `logSummonDamage` | `true` | Schreibt jeden Treffer auf und durch einen gespawnten Pal in eine eigene Datei. |
| `logAllDamage` | `false` | Schreibt jeden Treffer auf irgendwen in eine eigene Datei. Auf einem vollen Server ist das viel. |
| `logPlayerIP` | `true` | Schreibt die IP-Adresse der Spieler neben ihren Namen. |
| `logPlayerUID` | `false` | Schreibt die PlayerUId der Spieler neben ihren Namen. |
| `savePlayerIPs` | `true` | Speichert die IP-Adressen der Spieler in Players.json. |
| `logRCON` | `false` | Schreibt Befehle, die über RCON kommen, ins Log. |
| `logNetworking` | `false` | Schreibt, was die Spiele der Spieler vom Server verlangen, in eine eigene Datei. Das ist viel. |
| `logNetworkingToConsole` | `true` | Zeigt es auch in der Konsole des Servers. |

## Discord-Webhooks {#webhooks}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | leer | Wohin PalDefender den Chat postet. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | leer | Wohin PalDefender den Chat der Gilden postet. |
| `PalWebhooks.webhookURL_Commands` :material-key: | leer | Wohin PalDefender die benutzten Befehle postet. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | leer | Wohin PalDefender postet, wer gestorben ist. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | leer | Wohin PalDefender postet, wer beitritt und geht. |
| `PalWebhooks.webhookURL_Summons` :material-key: | leer | Wohin PalDefender postet, was beschworen wird. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | leer | Wohin PalDefender postet, was auf Bohrinseln passiert. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | leer | Wohin PalDefender postet, wer beim Cheaten erwischt wird. |

## Admin-Befehle {#commands}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Nimmt Admin-Befehle im Chat nur von den Admin-IP-Adressen an. |
| `adminIPs` :material-key: | `127.0.0.1` | Die Admin-IP-Adressen. |
| `adminAutoLogin` :material-key: | `false` | Macht jeden, der von einer Admin-IP-Adresse beitritt, ohne Passwort zum Admin des Spiels. |
| `allowGodmodeOnehit` :material-key: | `false` | Admins im Godmode töten mit einem Treffer. |
| `preventAdminPasswordInChat` :material-key: | `true` | Hält Chatnachrichten zurück, die das Admin-Passwort des Servers enthalten. |

## Server und RCON {#server}

| Einstellung | Standard | Was es tut |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Stoppt den Server, wenn PalDefender nicht starten kann, damit er nie ungeschützt läuft. |
| `RCONTimeout` | `31` | Nach wie vielen Sekunden ohne Befehl eine RCON-Verbindung geschlossen wird. |
| `RCONbase64` | `false` | Liest über RCON alles als Base64, was sich so lesen lässt. PalDefender erkennt Base64 auch ohne das, es wird also kaum je gebraucht. |

## Die Nachricht des Tages {#motd}

`MOTD` ist eine Liste von Zeilen. PalDefender setzt für diese Wörter etwas ein:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Sprachen {#languages}

`language` nimmt einen dieser Werte: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Sie gilt für Chatnachrichten, Antworten auf Befehle, die Gründe bei Kicks und Banns und die REST API. Logdateien und Konsole bleiben auf Englisch, ebenso die Namen von Gegenständen und Pals. PalDefender übersetzt seine eigenen Standardtexte, zum Beispiel `MOTD`, solange du sie nicht geändert hast.
