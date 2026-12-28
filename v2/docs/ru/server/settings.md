# Настройки

Все настройки находятся в `PalDefender/Config.json`. PalDefender создаёт этот файл при первом запуске, а после обновления добавляет новые настройки со значением по умолчанию. Заданные вами значения он никогда не меняет.

- **В игре**: *Настройки сервера* в окне. Изменение действует сразу.
- **В файле**: сохраните его, затем напишите `/reloadcfg` в чат или отправьте через RCON. Сервер останавливать не нужно.

![Настройки в окне](../../assets/client/server-settings.png)

!!! note "Значки в таблицах"
    :material-key: Изначально это может менять только владелец. :material-restart: Нужен перезапуск сервера.

Если PalDefender не может прочитать файл, например из-за пропущенной запятой, он пишет об этом в лог, оставляет прежние настройки и не трогает файл. Исправьте его и напишите `/reloadcfg`. В JSON нет комментариев и не бывает запятой после последней записи.

## Наказания и предупреждения {#punishments}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Сообщает игрокам в чате, что их поймали на читах. |
| `shouldWarnCheatersReason` | `false` | Также сообщает им, на чём их поймали. |
| `shouldKickCheaters` | `true` | Кикает игроков, пойманных на читах. |
| `shouldBanCheaters` | `false` | Банит игроков, пойманных на читах. |
| `shouldIPBanCheaters` | `false` | Банит IP-адреса игроков, пойманных на читах. Другие игроки с тем же адресом банятся вместе с ними. |
| `allowPlayerReports` | `true` | Даёт игрокам жаловаться на других админам командой /report в чате. |
| `warningsUntilKick` | `0` | Начиная с этого числа предупреждений от админов каждое новое также кикает игрока. 0 — никогда. |
| `warningsUntilBan` | `0` | Начиная с этого числа предупреждений от админов каждое новое также банит игрока. 0 — никогда. |
| `warningBanMinutes` | `0` | Сколько минут длится бан за слишком много предупреждений. 0 — навсегда. |

## Проверки на читы {#checks}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Ловит игроков, создающих предметы из ничего. |
| `itemDupeDetectionEnabled` | `true` | Запрещает перемещать или покупать отрицательное число предметов: так их копируют. |
| `inventoryProtectionEnabled` | `true` | Не даёт игрокам забирать или уничтожать предметы других игроков. |
| `containerAccessDetectionEnabled` | `true` | Ловит игроков, лезущих в чужие контейнеры. |
| `fleaMarketDetectionEnabled` | `true` | Ловит читы на барахолке. |
| `fishingDetectionEnabled` | `true` | Запрещает получать рыбу без рыбалки и тратить чужую наживку. |
| `palAccessDetectionEnabled` | `true` | Запрещает забирать, перемещать, отпускать и продавать Палов других игроков. |
| `impersonationDetectionEnabled` | `true` | Запрещает запросы от имени другого игрока и назначение главы гильдии тем, кто им не является. |
| `malformedRequestDetectionEnabled` | `true` | Запрещает запросы со значениями, которые могут обрушить сервер. |
| `rewardDetectionEnabled` | `true` | Запрещает получать награды за эмоции, которых не даёт ни один NPC, и заказывать рыбу без оплаты. |
| `attackSkillDetectionEnabled` | `true` | Запрещает давать Палам активные навыки, которых они не изучили, или больше, чем помещается. |
| `baseCampDupeDetectionEnabled` | `true` | Запрещает строить у самого края базы: так копируют предметы. |
| `flyDetectionEnabled` | `true` | Ловит игроков, летающих без Пала, на котором можно летать. |
| `interactionDistanceDetectionEnabled` | `true` | Ловит игроков, подбирающих или использующих вещи слишком далеко от себя. |
| `lockedRecipeDetectionEnabled` | `true` | Запрещает создавать то, что игрок ещё не открыл. |
| `workbenchRecipeDetectionEnabled` | `true` | Запрещает на верстаке рецепты, которых у него нет. |
| `techPointDetectionEnabled` | `true` | Запрещает открывать технологии без достаточного числа очков. |
| `palSphereDetectionEnabled` | `true` | Ловит игроков, бросающих Пал-сферы, которых у них нет. |
| `illegalSphereDetectionEnabled` | `true` | Ловит игроков, которые используют Пал-сферы, которые нельзя получить в игре. |
| `palStatsDetectionEnabled` | `true` | Ловит игроков, повышающих характеристики Пала способом, который игра не допускает. |
| `punishIllegalPalStats` | `true` | Также наказывает их. Выключено: только запись в лог. |
| `surgeryDetectionEnabled` | `true` | Запрещает операции над Палами без разговора с доктором. |
| `punishSurgeryExploit` | `true` | Также наказывает тех, кто пробует операцию без доктора. Выключено: только запись в лог. |
| `debugFunctionDetectionEnabled` | `true` | Ловит игроков, использующих функции игры для разработчиков. |
| `forgedDamageDetectionEnabled` | `true` | Ловит урон и убийства, о которых игрок только заявляет. |
| `pvpDetectionEnabled` | `true` | Ловит урон другим игрокам и их Палам, когда сервер это запрещает. |
| `liftDetectionEnabled` | `true` | Не даёт игрокам поднимать других игроков и их Палов. |
| `dismantleDetectionEnabled` | `true` | Не даёт игрокам разбирать чужие постройки. |
| `renameDetectionEnabled` | `true` | Не даёт игрокам переименовывать других игроков. |
| `doubleLoginDetectionEnabled` | `true` | Не пускает учётную запись, которая уже на сервере. |

## Выносливость, урон и боеприпасы {#stamina}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Ловит игроков, у которых выносливость не убывает. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Сколько секунд это должно продолжаться, чтобы считаться читом. |
| `damageCheatDetectionEnabled` | `true` | Ловит игроков, наносящих больше урона, чем возможно. |
| `damageCheatDetectionTolerancePercent` | `25` | На сколько процентов можно превысить возможное. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Во сколько раз урон удара может превышать силу оружия. |
| `ammoCheatDetectionEnabled` | `true` | Ловит оружие с невозможными патронами. |

## Подбор издалека {#picking-up}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Не даёт игрокам подбирать вещи издалека. |
| `antiVacuumMaxPickupDistance` | `800` | На каком расстоянии может быть предмет, чтобы его подобрать. 100 — один метр. |
| `antiVacuumBlockAutoPickup` | `true` | Проверяет предметы на земле. |
| `antiVacuumBlockRelicObtain` | `true` | Проверяет статуи Лифманка в мире. |
| `antiVacuumBlockNoteObtain` | `true` | Проверяет записки в мире. |
| `antiVacuumBlockEggPickup` | `true` | Запрещает автоматически подбирать Яйца Палов. |
| `antiVacuumShowBlockMessage` | `true` | Сообщает игроку, что он был слишком далеко. |
| `antiVacuumBlockMessage` | текст | Что они читают, когда слишком далеко. |

## Кто может войти {#joining}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Пускает только игроков из белого списка. |
| `whitelistMessage` | текст | Что читают игроки, которых нет в белом списке. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Не пускает игроков, в имени которых есть один из этих текстов. Регистр букв важен. |
| `uniquePlayerNames` | `true` | Не даёт двум игрокам иметь одно имя, без учёта регистра. Кто входит с занятым именем, получает номер в конце. |
| `reservedNames` | [список](moderation.md#names) | Имена, которые не может носить ни один игрок, в любом регистре; * означает что угодно. Кто войдёт с таким именем, будет зваться Player с номером. Имя самого PalDefender не может носить никто, даже без этого списка. |

## Чат и тексты {#texts}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `language` | `en` | Язык, на котором PalDefender пишет в чате и игрокам. Файлы логов остаются на английском. |
| `chatSenderName` | `PalDefender` | Имя, под которым PalDefender пишет в чате. Игра показывает SYSTEM голубым, а любое другое имя белым, и длинные сообщения под другим именем приходят несколькими частями. |
| `MOTD` | три строки | Что игроки читают в чате при входе, строка за строкой. {PlayerName} и {ServerName} подставляются. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Не пропускает сообщения чата с этими словами. Админы игры могут их писать. |
| `allowWhispers` | `true` | Игроки могут писать друг другу лично через /w и отвечать через /r. Админы могут прочитать это в истории. |
| `hideChatFromOthers` | `true` | Отправляет сообщения из чата гильдии, чата для игроков поблизости и личные сообщения только игрокам, которым разрешено их читать. Без этого игра каждого игрока получает все сообщения и лишь скрывает те, которые ему нельзя читать. |
| `chatBypassWait` | `true` | Даёт игрокам писать сколь угодно часто. Выключено: пауза игры сохраняется. |
| `chatMessageMaxLen` | `128` | Какой длины может быть строка в чате. Свои более длинные PalDefender делит на несколько, а более длинные команды не принимает. |

## Объявления в чате {#announcements}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `announceConnections` | `false` | Сообщает в чате, кто заходит и выходит. |
| `announceAdminConnections` | `false` | Сообщает это и об админах. |
| `announcePunishments` | `false` | Сообщает в чате, кого кикнули или забанили за читы. |
| `announcePlayerDeaths` | `false` | Сообщает в чате, кто умер и как. |
| `announceOpenOilrigBoxes` | `false` | Сообщает в чате, кто открыл последний сундук нефтяной платформы. |
| `announceHelicopterKills` | `false` | Сообщает в чате, кто сбил вертолёт нефтяной платформы. |
| `announcePlayerSummons` | `false` | Сообщает в чате, каких боссов нападения призывают игроки. |
| `announceAdminSummons` | `false` | Сообщает в чате, каких Палов создают админы и где. |
| `announceAdminSummonsKill` | `true` | Сообщает в чате, кто убил Пала, созданного админом. |

## Правила игры {#rules}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Отключает экстренное возрождение в меню игры. |
| `palStatsMaxRank` | `-1` | Насколько игроки могут повышать характеристики Пала. 0 — нисколько, -1 — сколько позволяет игра. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | ID Палов, которые не могут работать на базе. Вариантам, таким как Альфа Палы, нужна отдельная запись. |
| `oilrigChestLockSeconds` | `300` | Сколько секунд только гильдия, сбившая вертолёт, может открыть последний сундук большой нефтяной платформы. 0 — без блокировки. |
| `droppedPalPickupRange` | `99999` | На каком расстоянии может находиться брошенный Пал, чтобы его подобрать. 100 — один метр. |
| `treeHitPauseSeconds` | `0.1` | Сколько секунд должно пройти между двумя ударами по деревьям. |
| `pvpMaxToBuildingDamage` | `100` | Наибольший урон от удара по чужим постройкам. 0 — никакого. |

## История игрока {#history}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Хранит то, что делают игроки и админы. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Сколько дней это хранится; более старое удаляется. 0 — навсегда. |
| `recordPositions` :material-key: | `true` | Сохраняет местоположение игроков для следов и тепловой карты. Для этого история должна быть включена. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Сколько дней хранятся места игроков, но не дольше остальной истории. 32 игрока, которые никогда не отдыхают, занимают 6 МБ в день. |
| `shareChatHistory` | `true` | Даёт читать глобальный чат всем игрокам с PalDefender Client, а не только админам. |
| `shareChatSinceFirstJoin` | `true` | Они читают только то, что написано после их первого входа. |

## Файлы логов {#logs}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `logChat` | `true` | Пишет чат в лог. |
| `logPlayerLogins` | `true` | Пишет в лог, кто заходит и выходит. |
| `logPlayerDeaths` | `true` | Пишет в лог, кто умер и как. |
| `logPlayerBuildings` | `true` | Пишет в лог, что игроки строят и разбирают. |
| `logPlayerSummons` | `true` | Пишет в лог, каких боссов нападения призывают игроки. |
| `logPlayerCaptures` | `true` | Пишет в лог, каких Палов ловят игроки. |
| `logCraftings` | `true` | Пишет в лог, что игроки создают. |
| `logTechUnlocks` | `true` | Пишет в лог, какие технологии открывают игроки. |
| `logFleaMarket` | `true` | Пишет в лог, что продают и покупают на барахолке. |
| `logOpenOilrigBoxes` | `true` | Пишет в лог, кто открывает сундуки нефтяных платформ. |
| `logHelicopterKills` | `true` | Пишет в лог, кто сбивает вертолёты нефтяных платформ. |
| `logPlayerDamage` | `false` | Пишет в лог урон, наносимый игроками. Это много. |
| `logSummonDamage` | `true` | Пишет каждый удар, нанесённый созданному Палу или нанесённый им, в отдельный файл. |
| `logAllDamage` | `false` | Пишет каждый удар по кому угодно в отдельный файл. На загруженном сервере это много. |
| `logPlayerIP` | `true` | Пишет IP-адрес игроков рядом с именем. |
| `logPlayerUID` | `false` | Пишет PlayerUId игроков рядом с именем. |
| `savePlayerIPs` | `true` | Хранит IP-адреса игроков в Players.json. |
| `logRCON` | `false` | Пишет в лог команды, приходящие по RCON. |
| `logNetworking` | `false` | Пишет в отдельный файл, что игры игроков запрашивают у сервера. Это много. |
| `logNetworkingToConsole` | `true` | Также показывает это в консоли сервера. |

## Вебхуки Discord {#webhooks}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | пусто | Куда PalDefender отправляет чат. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | пусто | Куда PalDefender отправляет чат гильдий. |
| `PalWebhooks.webhookURL_Commands` :material-key: | пусто | Куда PalDefender отправляет использованные команды. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | пусто | Куда PalDefender отправляет, кто умер. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | пусто | Куда PalDefender отправляет, кто заходит и выходит. |
| `PalWebhooks.webhookURL_Summons` :material-key: | пусто | Куда PalDefender отправляет сведения о призывах. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | пусто | Куда PalDefender отправляет события на нефтяных платформах. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | пусто | Куда PalDefender отправляет, кого поймали на читах. |

## Админ-команды {#commands}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Принимает админ-команды в чате только с IP-адресов админов. |
| `adminIPs` :material-key: | `127.0.0.1` | IP-адреса админов. |
| `adminAutoLogin` :material-key: | `false` | Делает каждого, кто заходит с IP-адреса админа, админом игры без пароля. |
| `allowGodmodeOnehit` :material-key: | `false` | Админы в режиме бога убивают с одного удара. |
| `preventAdminPasswordInChat` :material-key: | `true` | Не пропускает сообщения чата, содержащие пароль админа сервера. |

## Сервер и RCON {#server}

| Настройка | По умолчанию | Что делает |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Останавливает сервер, если PalDefender не может запуститься, чтобы он не работал без защиты. |
| `RCONTimeout` | `31` | Через сколько секунд без команд закрывается RCON-соединение. |
| `RCONbase64` | `false` | Читает как Base64 всё, что приходит по RCON и может быть так прочитано. PalDefender распознаёт Base64 и без этого, поэтому настройка почти никогда не нужна. |

## Приветственное сообщение {#motd}

`MOTD` — это список строк. PalDefender подставляет вместо этих слов нужные значения:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Языки {#languages}

`language` принимает одно из значений: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Это касается сообщений в чате, ответов на команды, причин киков и банов и REST API. Файлы логов и консоль остаются на английском, как и названия предметов и Палов. Свои тексты по умолчанию, например `MOTD`, PalDefender переводит, пока вы их не изменили.
