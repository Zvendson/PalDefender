# Ajustes

Todos los ajustes están en `PalDefender/Config.json`. PalDefender crea el archivo en su primer inicio y, tras una actualización, añade los ajustes nuevos con su valor por defecto. Nunca cambia un valor que hayas puesto tú.

- **En el juego**: *Ajustes del servidor* en la ventana. Los cambios se aplican al momento.
- **En el archivo**: guárdalo y luego escribe `/reloadcfg` en el chat o por RCON. El servidor puede seguir en marcha.

![Los ajustes en la ventana](../../assets/client/server-settings.png)

!!! note "Los símbolos de las tablas"
    :material-key: Al principio solo puede cambiarlo el propietario. :material-restart: Hace falta reiniciar el servidor.

Si PalDefender no puede leer el archivo, por ejemplo porque falta una coma, lo dice en el registro, conserva los ajustes anteriores y no toca el archivo. Corrígelo y escribe `/reloadcfg`. JSON no admite comentarios ni una coma después de la última entrada.

## Castigos y advertencias {#punishments}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Avisa en el chat a los jugadores de que se les ha atrapado haciendo trampas. |
| `shouldWarnCheatersReason` | `false` | También les dice con qué se les ha atrapado. |
| `shouldKickCheaters` | `true` | Expulsa a los jugadores atrapados haciendo trampas. |
| `shouldBanCheaters` | `false` | Banea a los jugadores atrapados haciendo trampas. |
| `shouldIPBanCheaters` | `false` | Banea la dirección IP de los jugadores atrapados haciendo trampas. Los demás que usen la misma dirección también quedan baneados. |
| `allowPlayerReports` | `true` | Permite a los jugadores reportar a otros a los administradores con /report en el chat. |
| `warningsUntilKick` | `0` | A partir de este número de advertencias de admins, cada nueva además expulsa al jugador. 0 para nunca. |
| `warningsUntilBan` | `0` | A partir de este número de advertencias de admins, cada nueva además banea al jugador. 0 para nunca. |
| `warningBanMinutes` | `0` | Cuántos minutos dura un baneo por demasiadas advertencias. 0 para siempre. |

## Comprobaciones de trampas {#checks}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Detecta a los jugadores que crean objetos de la nada. |
| `itemDupeDetectionEnabled` | `true` | Impide mover o comprar una cantidad negativa de objetos, lo que los duplica. |
| `inventoryProtectionEnabled` | `true` | Impide que los jugadores tomen o destruyan objetos de otros jugadores. |
| `containerAccessDetectionEnabled` | `true` | Detecta a los jugadores que meten mano en contenedores que no son suyos. |
| `fleaMarketDetectionEnabled` | `true` | Detecta trampas en el mercadillo. |
| `fishingDetectionEnabled` | `true` | Impide atrapar peces sin pescarlos y gastar el cebo de otros. |
| `palAccessDetectionEnabled` | `true` | Impide tomar, mover, liberar o vender los Pals de otros jugadores. |
| `impersonationDetectionEnabled` | `true` | Impide las peticiones en nombre de otro jugador y nombrar a un Maestro del gremio sin ser el Maestro del gremio. |
| `malformedRequestDetectionEnabled` | `true` | Impide las peticiones con valores que pueden bloquear el servidor. |
| `rewardDetectionEnabled` | `true` | Impide tomar recompensas por gestos que ningún NPC da y pedir peces sin pagar. |
| `attackSkillDetectionEnabled` | `true` | Impide dar a los Pals técnicas de ataque que no han aprendido o más de las que caben. |
| `baseCampDupeDetectionEnabled` | `true` | Impide construir en el borde mismo de una base, lo que duplica objetos. |
| `flyDetectionEnabled` | `true` | Detecta a los jugadores que vuelan sin un Pal en el que volar. |
| `interactionDistanceDetectionEnabled` | `true` | Detecta a los jugadores que recogen o usan cosas que están demasiado lejos. |
| `lockedRecipeDetectionEnabled` | `true` | Impide fabricar lo que un jugador aún no ha desbloqueado. |
| `workbenchRecipeDetectionEnabled` | `true` | Impide usar recetas en un banco de trabajo que no las tiene. |
| `techPointDetectionEnabled` | `true` | Impide desbloquear tecnologías sin puntos suficientes. |
| `palSphereDetectionEnabled` | `true` | Detecta a los jugadores que lanzan Esferas Pal que no tienen. |
| `illegalSphereDetectionEnabled` | `true` | Detecta a los jugadores que usan Esferas Pal que nadie puede conseguir en el juego. |
| `palStatsDetectionEnabled` | `true` | Detecta a los jugadores que suben las estadísticas de un Pal de formas que el juego no permite. |
| `punishIllegalPalStats` | `true` | También los castiga. Desactivado solo lo anota en el registro. |
| `surgeryDetectionEnabled` | `true` | Impide la cirugía en Pals sin hablar con el médico. |
| `punishSurgeryExploit` | `true` | También castiga a los jugadores que intentan una cirugía sin el médico. Desactivado solo lo anota en el registro. |
| `debugFunctionDetectionEnabled` | `true` | Detecta a los jugadores que usan las funciones del juego para desarrolladores. |
| `forgedDamageDetectionEnabled` | `true` | Detecta daño y muertes que un jugador solo afirma haber causado. |
| `pvpDetectionEnabled` | `true` | Detecta daño a otros jugadores y a sus Pals cuando el servidor no lo permite. |
| `liftDetectionEnabled` | `true` | Impide que los jugadores levanten a otros jugadores y a sus Pals. |
| `dismantleDetectionEnabled` | `true` | Impide que los jugadores destruyan las construcciones de otros. |
| `renameDetectionEnabled` | `true` | Impide que los jugadores cambien el nombre de otros jugadores. |
| `doubleLoginDetectionEnabled` | `true` | No deja entrar a una cuenta que ya está en el servidor. |

## Energía, daño y munición {#stamina}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Detecta a los jugadores cuya energía nunca baja. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Cuántos segundos tiene que durar eso para que cuente como trampa. |
| `damageCheatDetectionEnabled` | `true` | Detecta a los jugadores que hacen más daño del que pueden. |
| `damageCheatDetectionTolerancePercent` | `25` | Cuánto más de lo posible se deja pasar todavía, en porcentaje. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Cuántas veces la potencia del arma puede tener un golpe. |
| `ammoCheatDetectionEnabled` | `true` | Detecta armas con munición imposible. |

## Recoger desde lejos {#picking-up}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Impide que los jugadores recojan cosas desde muy lejos. |
| `antiVacuumMaxPickupDistance` | `800` | A qué distancia puede estar algo para recogerlo. 100 es un metro. |
| `antiVacuumBlockAutoPickup` | `true` | Comprueba los objetos del suelo. |
| `antiVacuumBlockRelicObtain` | `true` | Comprueba las estatuas de Lifmunk del mundo. |
| `antiVacuumBlockNoteObtain` | `true` | Comprueba las notas del mundo. |
| `antiVacuumBlockEggPickup` | `true` | Impide recoger huevos automáticamente. |
| `antiVacuumShowBlockMessage` | `true` | Avisa al jugador de que estaba demasiado lejos. |
| `antiVacuumBlockMessage` | un texto | Lo que leen cuando están demasiado lejos. |

## Quién puede entrar {#joining}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Solo deja entrar a los jugadores que están en la lista blanca. |
| `whitelistMessage` | un texto | Lo que leen los jugadores que no están en la lista blanca. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | No deja entrar a los jugadores cuyo nombre contenga alguno de estos textos. Se distinguen las mayúsculas. |
| `uniquePlayerNames` | `true` | Evita que dos jugadores tengan el mismo nombre, en mayúsculas o minúsculas. Quien entre con uno ocupado recibe un número detrás. |
| `reservedNames` | [una lista](moderation.md#names) | Nombres que ningún jugador puede tener, en mayúsculas o minúsculas; * vale por cualquier cosa. Quien entre con uno se llama Player y un número. Nadie puede tener el nombre de PalDefender, tampoco sin esta lista. |

## Chat y textos {#texts}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `language` | `en` | El idioma que habla PalDefender en el chat y con los jugadores. Los archivos de registro siguen en inglés. |
| `chatSenderName` | `PalDefender` | El nombre con el que PalDefender escribe en el chat. El juego muestra SYSTEM en azul y cualquier otro nombre en blanco, y los mensajes largos llegan en varias partes con otro nombre. |
| `MOTD` | tres líneas | Lo que los jugadores leen en el chat al entrar, línea a línea. {PlayerName} y {ServerName} se rellenan. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Retiene los mensajes de chat que contienen alguna de estas palabras. Los admins del juego sí pueden escribirlas. |
| `allowWhispers` | `true` | Permite a los jugadores escribirse en privado con /w y responder con /r. Los administradores pueden leerlo en el historial. |
| `hideChatFromOthers` | `true` | Envía el chat del gremio, el chat para jugadores cercanos y los mensajes privados solo a los jugadores que pueden leerlos. Sin esto, el juego de cada jugador los recibe todos y solo los oculta. |
| `chatBypassWait` | `true` | Permite a los jugadores escribir tan rápido como quieran. Si se desactiva, se mantiene la pausa del juego. |
| `chatMessageMaxLen` | `128` | Cuán larga puede ser una línea del chat. PalDefender corta en varias las suyas más largas y no acepta comandos más largos. |

## Anuncios en el chat {#announcements}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `announceConnections` | `false` | Dice en el chat quién entra y sale. |
| `announceAdminConnections` | `false` | También lo dice de los administradores. |
| `announcePunishments` | `false` | Dice en el chat quién ha sido expulsado o baneado por hacer trampas. |
| `announcePlayerDeaths` | `false` | Dice en el chat quién ha muerto y cómo. |
| `announceOpenOilrigBoxes` | `false` | Dice en el chat quién ha abierto el último cofre de una plataforma petrolífera. |
| `announceHelicopterKills` | `false` | Dice en el chat quién ha derribado el helicóptero de una plataforma petrolífera. |
| `announcePlayerSummons` | `false` | Dice en el chat qué jefes de invasión invocan los jugadores. |
| `announceAdminSummons` | `false` | Dice en el chat qué Pals generan los admins y dónde. |
| `announceAdminSummonsKill` | `true` | Dice en el chat quién ha matado a un Pal generado por un admin. |

## Reglas del juego {#rules}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Desactiva la reaparición de emergencia en el menú del juego. |
| `palStatsMaxRank` | `-1` | Cuánto pueden subir los jugadores las estadísticas de un Pal. 0 para nada, -1 hasta donde permita el juego. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | Los identificadores de los Pals que no pueden trabajar en una base. Las variantes, como los Pals alfa, necesitan una entrada propia. |
| `oilrigChestLockSeconds` | `300` | Durante cuántos segundos solo el gremio que derribó el helicóptero puede abrir el último cofre de una plataforma petrolífera grande. 0 para no bloquearlo. |
| `droppedPalPickupRange` | `99999` | A qué distancia puede estar un Pal tirado para recogerlo. 100 es un metro. |
| `treeHitPauseSeconds` | `0.1` | Cuántos segundos tienen que pasar entre dos golpes a árboles. |
| `pvpMaxToBuildingDamage` | `100` | El daño máximo que puede causar un golpe a las construcciones de otros. 0 para ninguno. |

## Historial del jugador {#history}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Guarda lo que hacen los jugadores y los admins. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Cuántos días se guarda; lo más antiguo se borra. 0 para siempre. |
| `recordPositions` :material-key: | `true` | Guarda dónde están los jugadores para los recorridos y el mapa de calor. Necesita que el historial esté activado. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Cuántos días se guardan los lugares de los jugadores, pero no más que el resto del historial. 32 jugadores que nunca descansan ocupan 6 MB al día. |
| `shareChatHistory` | `true` | Permite que todos los jugadores con PalDefender Client lean el chat global, no solo los administradores. |
| `shareChatSinceFirstJoin` | `true` | Solo leen lo escrito desde que entraron por primera vez. |

## Archivos de registro {#logs}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `logChat` | `true` | Anota el chat en el registro. |
| `logPlayerLogins` | `true` | Anota en el registro quién entra y sale. |
| `logPlayerDeaths` | `true` | Anota en el registro quién ha muerto y cómo. |
| `logPlayerBuildings` | `true` | Anota en el registro lo que los jugadores construyen y desmontan. |
| `logPlayerSummons` | `true` | Anota en el registro qué jefes de invasión invocan los jugadores. |
| `logPlayerCaptures` | `true` | Anota en el registro qué Pals capturan los jugadores. |
| `logCraftings` | `true` | Anota en el registro lo que fabrican los jugadores. |
| `logTechUnlocks` | `true` | Anota en el registro qué tecnologías desbloquean los jugadores. |
| `logFleaMarket` | `true` | Anota en el registro lo que se vende y compra en el mercadillo. |
| `logOpenOilrigBoxes` | `true` | Anota en el registro quién abre los cofres de las plataformas petrolíferas. |
| `logHelicopterKills` | `true` | Anota en el registro quién derriba los helicópteros de las plataformas petrolíferas. |
| `logPlayerDamage` | `false` | Anota en el registro el daño que hacen los jugadores. Es mucho. |
| `logSummonDamage` | `true` | Escribe en un archivo aparte cada golpe a un Pal generado y cada golpe suyo. |
| `logAllDamage` | `false` | Escribe en un archivo aparte cada golpe a cualquiera. Es mucho en un servidor concurrido. |
| `logPlayerIP` | `true` | Escribe la dirección IP de los jugadores junto a su nombre. |
| `logPlayerUID` | `false` | Escribe el PlayerUId de los jugadores junto a su nombre. |
| `savePlayerIPs` | `true` | Guarda las direcciones IP de los jugadores en Players.json. |
| `logRCON` | `false` | Anota en el registro los comandos que llegan por RCON. |
| `logNetworking` | `false` | Escribe en un archivo aparte lo que los juegos de los jugadores piden al servidor. Es mucho. |
| `logNetworkingToConsole` | `true` | También lo muestra en la consola del servidor. |

## Webhooks de Discord {#webhooks}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | vacío | Dónde publica PalDefender el chat. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | vacío | Dónde publica PalDefender el chat de los gremios. |
| `PalWebhooks.webhookURL_Commands` :material-key: | vacío | Dónde publica PalDefender los comandos usados. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | vacío | Dónde publica PalDefender quién ha muerto. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | vacío | Dónde publica PalDefender quién entra y sale. |
| `PalWebhooks.webhookURL_Summons` :material-key: | vacío | Dónde publica PalDefender lo que se invoca. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | vacío | Dónde publica PalDefender lo que pasa en las plataformas petrolíferas. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | vacío | Dónde publica PalDefender a quién atrapan haciendo trampas. |

## Comandos de admin {#commands}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Solo acepta comandos de admin en el chat desde las direcciones IP de admin. |
| `adminIPs` :material-key: | `127.0.0.1` | Las direcciones IP de los admins. |
| `adminAutoLogin` :material-key: | `false` | Convierte en administrador del juego, sin contraseña, a quien entre desde una IP de administrador. |
| `allowGodmodeOnehit` :material-key: | `false` | Los admins en modo dios matan de un solo golpe. |
| `preventAdminPasswordInChat` :material-key: | `true` | Retiene los mensajes de chat que contienen la contraseña de admin del servidor. |

## Servidor y RCON {#server}

| Ajuste | Por defecto | Qué hace |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Detiene el servidor si PalDefender no puede iniciarse, para que nunca funcione sin protección. |
| `RCONTimeout` | `31` | Tras cuántos segundos sin ningún comando se cierra una conexión RCON. |
| `RCONbase64` | `false` | Toma como Base64 todo lo que llega por RCON y se puede leer así. PalDefender reconoce Base64 también sin esto, así que casi nunca hace falta. |

## El mensaje del día {#motd}

`MOTD` es una lista de líneas. PalDefender sustituye estas palabras:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Idiomas {#languages}

`language` acepta uno de estos: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Vale para los mensajes del chat, las respuestas a los comandos, los motivos de expulsiones y baneos, y la REST API. Los archivos de registro y la consola se quedan en inglés, igual que los nombres de objetos y Pals. PalDefender traduce sus propios textos por defecto, como `MOTD`, mientras no los hayas cambiado.
