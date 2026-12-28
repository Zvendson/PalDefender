# Paramètres

Tous les paramètres se trouvent dans `PalDefender/Config.json`. PalDefender crée le fichier à son premier démarrage et, après une mise à jour, ajoute les nouveaux paramètres avec leur valeur par défaut. Il ne change jamais une valeur que vous avez définie.

- **Dans le jeu** : *Paramètres du serveur* dans la fenêtre. Un changement s'applique aussitôt.
- **Dans le fichier** : enregistrez-le, puis écrivez `/reloadcfg` dans le tchat ou par RCON. Le serveur peut continuer de tourner.

![Les paramètres dans la fenêtre](../../assets/client/server-settings.png)

!!! note "Les symboles des tableaux"
    :material-key: Au départ, seul le propriétaire peut le modifier. :material-restart: Un redémarrage du serveur est nécessaire.

Si PalDefender ne peut pas lire le fichier, par exemple parce qu'il manque une virgule, il le signale dans le journal, garde les paramètres précédents et ne touche pas au fichier. Corrigez-le et écrivez `/reloadcfg`. JSON n'accepte ni commentaires ni virgule après la dernière entrée.

## Sanctions et avertissements {#punishments}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Dit aux joueurs dans le tchat qu'ils ont été pris en train de tricher. |
| `shouldWarnCheatersReason` | `false` | Leur dit aussi avec quoi ils ont été pris. |
| `shouldKickCheaters` | `true` | Expulse les joueurs pris à tricher. |
| `shouldBanCheaters` | `false` | Bannit les joueurs pris à tricher. |
| `shouldIPBanCheaters` | `false` | Bannit l'adresse IP des joueurs pris à tricher. Les autres utilisant la même adresse sont bannis avec eux. |
| `allowPlayerReports` | `true` | Permet aux joueurs de signaler les autres aux admins avec /report dans le chat. |
| `warningsUntilKick` | `0` | À partir de ce nombre d'avertissements donnés par les admins, chaque nouvel avertissement entraîne aussi l'expulsion du joueur. 0 pour jamais. |
| `warningsUntilBan` | `0` | À partir de ce nombre d'avertissements donnés par les admins, chaque nouvel avertissement entraîne aussi le bannissement du joueur. 0 pour jamais. |
| `warningBanMinutes` | `0` | Durée d'un bannissement pour trop d'avertissements, en minutes. 0 pour toujours. |

## Contrôles anti-triche {#checks}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Détecte les joueurs qui créent des objets à partir de rien. |
| `itemDupeDetectionEnabled` | `true` | Bloque le déplacement ou l'achat d'un nombre négatif d'objets, qui les duplique. |
| `inventoryProtectionEnabled` | `true` | Empêche les joueurs de prendre ou de détruire les objets des autres. |
| `containerAccessDetectionEnabled` | `true` | Détecte les joueurs qui accèdent à des conteneurs qui ne sont pas à eux. |
| `fleaMarketDetectionEnabled` | `true` | Détecte la triche au marché aux puces. |
| `fishingDetectionEnabled` | `true` | Bloque la capture de poissons sans les pêcher et l'utilisation des appâts des autres. |
| `palAccessDetectionEnabled` | `true` | Bloque le fait de prendre, déplacer, relâcher ou vendre les Pals d'autres joueurs. |
| `impersonationDetectionEnabled` | `true` | Bloque les requêtes au nom d'un autre joueur et la nomination d'un maître de guilde sans l'être. |
| `malformedRequestDetectionEnabled` | `true` | Bloque les requêtes dont les valeurs peuvent faire planter le serveur. |
| `rewardDetectionEnabled` | `true` | Bloque les récompenses d'emotes qu'aucun PNJ ne donne et les commandes de poissons sans payer. |
| `attackSkillDetectionEnabled` | `true` | Bloque le fait de donner aux Pals des compétences d'attaque qu'ils n'ont pas apprises, ou plus qu'ils ne peuvent en avoir. |
| `baseCampDupeDetectionEnabled` | `true` | Bloque la construction tout au bord d'une base, car elle permet de dupliquer des objets. |
| `flyDetectionEnabled` | `true` | Détecte les joueurs qui volent sans Pal volant. |
| `interactionDistanceDetectionEnabled` | `true` | Détecte les joueurs qui ramassent ou utilisent des choses trop éloignées. |
| `lockedRecipeDetectionEnabled` | `true` | Bloque la fabrication de ce qu'un joueur n'a pas encore débloqué. |
| `workbenchRecipeDetectionEnabled` | `true` | Bloque l'utilisation de recettes sur un établi qui ne les possède pas. |
| `techPointDetectionEnabled` | `true` | Bloque le déblocage de technologies sans assez de points. |
| `palSphereDetectionEnabled` | `true` | Détecte les joueurs qui lancent des Sphères de Pal qu'ils n'ont pas. |
| `illegalSphereDetectionEnabled` | `true` | Repère les joueurs qui utilisent des Sphères de Pal que personne ne peut obtenir dans le jeu. |
| `palStatsDetectionEnabled` | `true` | Détecte les joueurs qui augmentent les stats d'un Pal d'une façon que le jeu ne permet pas. |
| `punishIllegalPalStats` | `true` | Les punit aussi. Désactivé, c'est seulement noté dans le journal. |
| `surgeryDetectionEnabled` | `true` | Bloque la chirurgie sur des Pals sans parler au docteur. |
| `punishSurgeryExploit` | `true` | Punit aussi les joueurs qui tentent une chirurgie sans le docteur. Désactivé, c'est seulement noté dans le journal. |
| `debugFunctionDetectionEnabled` | `true` | Détecte les joueurs qui utilisent les fonctions du jeu réservées aux développeurs. |
| `forgedDamageDetectionEnabled` | `true` | Détecte les dégâts et les éliminations qu'un joueur prétend seulement avoir causés. |
| `pvpDetectionEnabled` | `true` | Détecte les dégâts aux autres joueurs et à leurs Pals quand le serveur ne les permet pas. |
| `liftDetectionEnabled` | `true` | Empêche les joueurs de soulever les autres joueurs et leurs Pals. |
| `dismantleDetectionEnabled` | `true` | Empêche les joueurs de démonter les constructions des autres. |
| `renameDetectionEnabled` | `true` | Empêche les joueurs de renommer d'autres joueurs. |
| `doubleLoginDetectionEnabled` | `true` | Refuse l'entrée à un compte déjà présent sur le serveur. |

## Endurance, dégâts et munitions {#stamina}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Détecte les joueurs dont l'endurance ne baisse jamais. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Pendant combien de secondes cela doit durer avant de compter comme triche. |
| `damageCheatDetectionEnabled` | `true` | Détecte les joueurs qui font plus de dégâts qu'ils ne le peuvent. |
| `damageCheatDetectionTolerancePercent` | `25` | Combien au-delà du possible est encore autorisé, en pourcentage. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Jusqu'à combien de fois la puissance de l'arme peut être multipliée pour un coup. |
| `ammoCheatDetectionEnabled` | `true` | Détecte les armes aux munitions impossibles. |

## Ramassage à distance {#picking-up}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Empêche les joueurs de ramasser des choses de loin. |
| `antiVacuumMaxPickupDistance` | `800` | À quelle distance une chose peut être ramassée. 100 correspond à un mètre. |
| `antiVacuumBlockAutoPickup` | `true` | Vérifie les objets au sol. |
| `antiVacuumBlockRelicObtain` | `true` | Vérifie les statues de Lifmunk dans le monde. |
| `antiVacuumBlockNoteObtain` | `true` | Vérifie les notes dans le monde. |
| `antiVacuumBlockEggPickup` | `true` | Bloque le ramassage automatique des œufs. |
| `antiVacuumShowBlockMessage` | `true` | Dit au joueur qu'il était trop loin. |
| `antiVacuumBlockMessage` | un texte | Ce qu'ils lisent quand ils sont trop loin. |

## Qui peut rejoindre {#joining}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Ne laisse entrer que les joueurs sur la liste blanche. |
| `whitelistMessage` | un texte | Ce que lisent les joueurs qui ne sont pas sur la liste blanche. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Refuse les joueurs dont le nom contient un de ces textes. Les majuscules comptent. |
| `uniquePlayerNames` | `true` | Empêche deux joueurs d'avoir le même nom, quelle que soit la casse. Toute personne qui rejoint avec un nom déjà pris reçoit un numéro à la suite. |
| `reservedNames` | [une liste](moderation.md#names) | Noms qu'aucun joueur ne peut avoir, en majuscules ou minuscules ; * remplace n'importe quoi. Toute personne qui rejoint avec l'un de ces noms est appelée Player suivi d'un numéro. Personne ne peut porter le nom de PalDefender, même sans cette liste. |

## Tchat et textes {#texts}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `language` | `en` | La langue que PalDefender parle dans le tchat et aux joueurs. Les fichiers journaux restent en anglais. |
| `chatSenderName` | `PalDefender` | Le nom sous lequel PalDefender écrit dans le tchat. Le jeu affiche SYSTEM en bleu et tout autre nom en blanc, et les longs messages arrivent en plusieurs parties sous un autre nom. |
| `MOTD` | trois lignes | Ce que les joueurs lisent dans le tchat à leur arrivée, ligne par ligne. {PlayerName} et {ServerName} sont remplacés. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Retient les messages du tchat qui contiennent un de ces mots. Les admins du jeu peuvent les écrire. |
| `allowWhispers` | `true` | Permet aux joueurs de s'écrire en privé avec /w et de répondre avec /r. Les admins peuvent le lire dans l'historique. |
| `hideChatFromOthers` | `true` | N'envoie le tchat de guilde, le tchat de proximité et les messages privés qu'aux joueurs qui peuvent les lire. Sans cela, le jeu de chaque joueur les reçoit tous et ne fait que les masquer. |
| `chatBypassWait` | `true` | Laisse les joueurs écrire aussi vite qu'ils le souhaitent. Si elle est désactivée, le jeu conserve sa pause. |
| `chatMessageMaxLen` | `128` | Longueur maximale d'une ligne du tchat. PalDefender découpe automatiquement les lignes trop longues en plusieurs et n'accepte pas les commandes plus longues. |

## Annonces dans le tchat {#announcements}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `announceConnections` | `false` | Annonce dans le tchat qui arrive et qui part. |
| `announceAdminConnections` | `false` | Le dit aussi pour les administrateurs. |
| `announcePunishments` | `false` | Annonce dans le tchat qui a été expulsé ou banni pour triche. |
| `announcePlayerDeaths` | `false` | Annonce dans le tchat qui est mort, et comment. |
| `announceOpenOilrigBoxes` | `false` | Annonce dans le tchat qui a ouvert le dernier coffre d'une plate-forme pétrolière. |
| `announceHelicopterKills` | `false` | Annonce dans le tchat qui a abattu l'hélicoptère d'une plate-forme pétrolière. |
| `announcePlayerSummons` | `false` | Annonce dans le tchat quels boss de raid les joueurs invoquent. |
| `announceAdminSummons` | `false` | Annonce dans le tchat quels Pals les admins font apparaître, et où. |
| `announceAdminSummonsKill` | `true` | Annonce dans le tchat qui a tué un Pal qu'un admin a fait apparaître. |

## Règles du jeu {#rules}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Désactive la réapparition d'urgence dans le menu du jeu. |
| `palStatsMaxRank` | `-1` | Jusqu'où les joueurs peuvent augmenter les stats d'un Pal. 0 pour pas du tout, -1 pour aussi loin que le jeu le permet. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | Les ID des Pals qui ne peuvent pas travailler dans une base. Les variantes, comme les Pals Alpha, ont besoin de leur propre entrée. |
| `oilrigChestLockSeconds` | `300` | Pendant combien de secondes seule la guilde qui a abattu l'hélicoptère peut ouvrir le dernier coffre d'une grande plateforme pétrolière. 0 pour aucun verrou. |
| `droppedPalPickupRange` | `99999` | À quelle distance un Pal lâché peut être ramassé. 100 correspond à un mètre. |
| `treeHitPauseSeconds` | `0.1` | Combien de secondes doivent passer entre deux coups sur des arbres. |
| `pvpMaxToBuildingDamage` | `100` | Les dégâts maximaux d'un coup sur les constructions des autres. 0 pour aucun. |

## Historique des joueurs {#history}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Conserve ce que font les joueurs et les admins. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Combien de jours cela est conservé ; le plus ancien est supprimé. 0 pour toujours. |
| `recordPositions` :material-key: | `true` | Enregistre où sont les joueurs, pour les trajets et la carte de chaleur sur la carte. L'historique doit être activé. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Combien de jours les positions des joueurs sont conservées, mais pas plus longtemps que le reste de l'historique. 32 joueurs constamment en ligne occupent 6 Mo par jour. |
| `shareChatHistory` | `true` | Permet à tout joueur avec le PalDefender Client de lire le chat global, pas seulement aux admins. |
| `shareChatSinceFirstJoin` | `true` | Ils ne lisent que ce qui a été écrit depuis leur première arrivée. |

## Fichiers journaux {#logs}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `logChat` | `true` | Note le tchat dans le journal. |
| `logPlayerLogins` | `true` | Note dans le journal qui arrive et qui part. |
| `logPlayerDeaths` | `true` | Note dans le journal qui est mort, et comment. |
| `logPlayerBuildings` | `true` | Note dans le journal ce que les joueurs construisent et démontent. |
| `logPlayerSummons` | `true` | Note dans le journal quels boss de raid les joueurs invoquent. |
| `logPlayerCaptures` | `true` | Note dans le journal quels Pals les joueurs capturent. |
| `logCraftings` | `true` | Note dans le journal ce que les joueurs fabriquent. |
| `logTechUnlocks` | `true` | Note dans le journal quelles technologies les joueurs débloquent. |
| `logFleaMarket` | `true` | Note dans le journal ce qui se vend et s'achète au marché aux puces. |
| `logOpenOilrigBoxes` | `true` | Note dans le journal qui ouvre les coffres des plates-formes pétrolières. |
| `logHelicopterKills` | `true` | Note dans le journal qui abat les hélicoptères des plates-formes pétrolières. |
| `logPlayerDamage` | `false` | Note dans le journal les dégâts infligés par les joueurs. Cela fait beaucoup. |
| `logSummonDamage` | `true` | Note dans un fichier distinct chaque coup reçu ou infligé par un Pal apparu. |
| `logAllDamage` | `false` | Écrit chaque coup sur n'importe qui dans un fichier à part. Cela fait beaucoup sur un serveur chargé. |
| `logPlayerIP` | `true` | Écrit l'adresse IP des joueurs à côté de leur nom. |
| `logPlayerUID` | `false` | Écrit le PlayerUId des joueurs à côté de leur nom. |
| `savePlayerIPs` | `true` | Conserve les adresses IP des joueurs dans Players.json. |
| `logRCON` | `false` | Note dans le journal les commandes reçues par RCON. |
| `logNetworking` | `false` | Écrit dans un fichier à part ce que les jeux des joueurs demandent au serveur. Cela fait beaucoup. |
| `logNetworkingToConsole` | `true` | L'affiche aussi dans la console du serveur. |

## Webhooks Discord {#webhooks}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | vide | Où PalDefender publie le tchat. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | vide | Où PalDefender publie le tchat des guildes. |
| `PalWebhooks.webhookURL_Commands` :material-key: | vide | Où PalDefender publie les commandes utilisées. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | vide | Où PalDefender publie qui est mort. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | vide | Où PalDefender publie qui arrive et qui part. |
| `PalWebhooks.webhookURL_Summons` :material-key: | vide | Où PalDefender publie ce qui est invoqué. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | vide | Où PalDefender publie ce qui se passe sur les plates-formes pétrolières. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | vide | Où PalDefender publie qui est pris à tricher. |

## Commandes admin {#commands}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | N'accepte les commandes admin dans le chat que depuis les adresses IP admin. |
| `adminIPs` :material-key: | `127.0.0.1` | Les adresses IP des admins. |
| `adminAutoLogin` :material-key: | `false` | Toute personne qui se connecte depuis une adresse IP d'admin devient admin du jeu, sans mot de passe. |
| `allowGodmodeOnehit` :material-key: | `false` | Les admins en mode invincible tuent d'un seul coup. |
| `preventAdminPasswordInChat` :material-key: | `true` | Retient les messages du tchat qui contiennent le mot de passe admin du serveur. |

## Serveur et RCON {#server}

| Paramètre | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Arrête le serveur quand PalDefender ne peut pas démarrer, pour qu'il ne tourne jamais sans protection. |
| `RCONTimeout` | `31` | Après combien de secondes sans commande une connexion RCON est fermée. |
| `RCONbase64` | `false` | Lit en Base64 tout ce qui arrive par RCON et peut être lu ainsi. PalDefender reconnaît le Base64 même sans cela, ce n'est donc presque jamais nécessaire. |

## Le message du jour {#motd}

`MOTD` est une liste de lignes. PalDefender y remplace ces mots :

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Langues {#languages}

`language` accepte l'une de ces valeurs : `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Ce paramètre vaut pour les messages du tchat, les réponses aux commandes, les motifs d'expulsion et de bannissement, et la REST API. Les fichiers journaux et la console restent en anglais, tout comme les noms des objets et des Pals. PalDefender traduit ses propres textes par défaut, comme `MOTD`, tant que vous ne les avez pas modifiés.
