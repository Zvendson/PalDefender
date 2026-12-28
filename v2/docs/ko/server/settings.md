# 설정

모든 설정은 `PalDefender/Config.json`에 있습니다. PalDefender가 처음 시작할 때 이 파일을 만들고, 업데이트 후에는 새 설정을 기본값으로 추가합니다. 직접 정한 값은 절대 바꾸지 않습니다.

- **게임에서**: 창의 *서버 설정*. 변경 내용은 바로 적용됩니다.
- **파일에서**: 저장한 다음 채팅이나 RCON으로 `/reloadcfg`를 입력하세요. 서버는 계속 실행해도 됩니다.

![창에서 본 설정](../../assets/client/server-settings.png)

!!! note "표에 쓰인 기호"
    :material-key: 처음에는 소유자만 바꿀 수 있습니다. :material-restart: 서버를 다시 시작해야 합니다.

쉼표가 빠졌거나 해서 PalDefender가 파일을 읽지 못하면 로그에 알리고, 이전 설정을 유지하며, 파일을 건드리지 않습니다. 파일을 고치고 `/reloadcfg`를 입력하세요. JSON에는 주석을 쓸 수 없고 마지막 항목 뒤에 쉼표를 붙일 수 없습니다.

## 처벌과 경고 {#punishments}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | 플레이어들에게 채팅으로 치트가 적발되었음을 알립니다. |
| `shouldWarnCheatersReason` | `false` | 무엇 때문에 적발되었는지도 알려 줍니다. |
| `shouldKickCheaters` | `true` | 부정행위가 적발된 플레이어를 추방합니다. |
| `shouldBanCheaters` | `false` | 부정행위가 적발된 플레이어를 차단합니다. |
| `shouldIPBanCheaters` | `false` | 부정행위가 적발된 플레이어의 IP 주소를 차단합니다. 같은 주소를 쓰는 다른 사람도 함께 차단됩니다. |
| `allowPlayerReports` | `true` | 플레이어가 채팅에서 /report로 다른 사람을 관리자에게 신고할 수 있게 합니다. |
| `warningsUntilKick` | `0` | 관리자 경고가 이 횟수 이상이면 새 경고마다 플레이어를 추방합니다. 0이면 사용 안 함. |
| `warningsUntilBan` | `0` | 관리자 경고가 이 횟수 이상이면 새 경고마다 플레이어를 차단합니다. 0이면 사용 안 함. |
| `warningBanMinutes` | `0` | 경고 누적으로 인한 차단 기간(분)입니다. 0은 영구입니다. |

## 부정행위 검사 {#checks}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | 없는 아이템을 만들어 내는 플레이어를 잡아냅니다. |
| `itemDupeDetectionEnabled` | `true` | 음수 개수의 아이템 이동이나 구매를 막습니다. 아이템이 복사되기 때문입니다. |
| `inventoryProtectionEnabled` | `true` | 플레이어가 다른 플레이어의 아이템을 가져가거나 파괴하지 못하게 합니다. |
| `containerAccessDetectionEnabled` | `true` | 자기 것이 아닌 보관함에 손대는 플레이어를 잡아냅니다. |
| `fleaMarketDetectionEnabled` | `true` | 플리마켓에서의 부정행위를 잡아냅니다. |
| `fishingDetectionEnabled` | `true` | 낚시하지 않고 물고기를 잡는 것과 다른 사람의 미끼를 쓰는 것을 막습니다. |
| `palAccessDetectionEnabled` | `true` | 다른 플레이어의 팰을 가져가거나 옮기거나 놓아주거나 파는 것을 막습니다. |
| `impersonationDetectionEnabled` | `true` | 다른 플레이어의 이름으로 보내는 요청과, 길드장이 아닌데 길드장을 임명하는 것을 막습니다. |
| `malformedRequestDetectionEnabled` | `true` | 서버를 멈추게 할 수 있는 값이 담긴 요청을 막습니다. |
| `rewardDetectionEnabled` | `true` | 어떤 NPC도 주지 않는 감정 표현 보상을 받는 것과 값을 치르지 않고 물고기를 주문하는 것을 막습니다. |
| `attackSkillDetectionEnabled` | `true` | 배우지 않은 공격 스킬이나 한도보다 많은 공격 스킬을 팰에게 주는 것을 막습니다. |
| `baseCampDupeDetectionEnabled` | `true` | 거점 가장자리 끝에서의 건설을 막습니다. 아이템이 복사되기 때문입니다. |
| `flyDetectionEnabled` | `true` | 타고 날 팰 없이 비행하는 플레이어를 잡아냅니다. |
| `interactionDistanceDetectionEnabled` | `true` | 너무 멀리 있는 것을 줍거나 사용하는 플레이어를 잡아냅니다. |
| `lockedRecipeDetectionEnabled` | `true` | 아직 해금하지 않은 것의 제작을 막습니다. |
| `workbenchRecipeDetectionEnabled` | `true` | 해당 작업대에 없는 레시피의 제작을 막습니다. |
| `techPointDetectionEnabled` | `true` | 포인트가 부족한 기술 해금을 막습니다. |
| `palSphereDetectionEnabled` | `true` | 가지고 있지 않은 팰 스피어를 던지는 플레이어를 잡아냅니다. |
| `illegalSphereDetectionEnabled` | `true` | 게임에서 얻을 수 없는 팰 스피어를 사용하는 플레이어를 잡아냅니다. |
| `palStatsDetectionEnabled` | `true` | 게임이 허용하지 않는 방식으로 팰의 스탯을 올리는 플레이어를 잡아냅니다. |
| `punishIllegalPalStats` | `true` | 처벌도 합니다. 끄면 로그에만 기록합니다. |
| `surgeryDetectionEnabled` | `true` | 의사와 대화하지 않은 팰 수술을 막습니다. |
| `punishSurgeryExploit` | `true` | 의사 없이 수술을 시도하는 플레이어도 처벌합니다. 끄면 로그에만 기록합니다. |
| `debugFunctionDetectionEnabled` | `true` | 게임의 개발자용 기능을 사용하는 플레이어를 잡아냅니다. |
| `forgedDamageDetectionEnabled` | `true` | 플레이어가 주장만 하는 피해와 처치를 잡아냅니다. |
| `pvpDetectionEnabled` | `true` | 서버가 허용하지 않는데 다른 플레이어와 그 팰에게 주는 피해를 잡아냅니다. |
| `liftDetectionEnabled` | `true` | 플레이어가 다른 플레이어와 그 팰을 들어 올리지 못하게 합니다. |
| `dismantleDetectionEnabled` | `true` | 플레이어가 다른 사람의 건축물을 해체하지 못하게 합니다. |
| `renameDetectionEnabled` | `true` | 플레이어가 다른 플레이어의 이름을 바꾸지 못하게 합니다. |
| `doubleLoginDetectionEnabled` | `true` | 이미 서버에 있는 계정의 접속을 거부합니다. |

## 기력, 피해, 탄약 {#stamina}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | 기력이 줄지 않는 플레이어를 잡아냅니다. |
| `staminaCheatDetectionThresholdSeconds` | `5` | 그 상태가 몇 초 동안 지속되어야 부정행위로 볼지 정합니다. |
| `damageCheatDetectionEnabled` | `true` | 가능한 것보다 큰 피해를 주는 플레이어를 잡아냅니다. |
| `damageCheatDetectionTolerancePercent` | `25` | 가능한 값보다 얼마나 더 허용할지 정합니다(퍼센트). |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | 한 번의 공격이 무기 위력의 몇 배까지 가능한지 정합니다. |
| `ammoCheatDetectionEnabled` | `true` | 불가능한 탄약을 가진 무기를 잡아냅니다. |

## 멀리서 줍기 {#picking-up}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | 플레이어가 멀리서 물건을 줍지 못하게 합니다. |
| `antiVacuumMaxPickupDistance` | `800` | 물건을 주울 수 있는 거리입니다. 100은 1미터입니다. |
| `antiVacuumBlockAutoPickup` | `true` | 바닥의 아이템을 검사합니다. |
| `antiVacuumBlockRelicObtain` | `true` | 월드의 쿠룰리스 상을 검사합니다. |
| `antiVacuumBlockNoteObtain` | `true` | 월드의 메모를 검사합니다. |
| `antiVacuumBlockEggPickup` | `true` | 알 자동 줍기를 막습니다. |
| `antiVacuumShowBlockMessage` | `true` | 너무 멀리 있었음을 플레이어에게 알립니다. |
| `antiVacuumBlockMessage` | 글 | 너무 멀리 있을 때 읽는 문구입니다. |

## 접속 가능 대상 {#joining}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | 화이트리스트에 있는 플레이어만 접속할 수 있게 합니다. |
| `whitelistMessage` | 글 | 화이트리스트에 없는 플레이어가 읽는 문구입니다. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | 이름에 이 문구 중 하나가 들어 있는 플레이어의 접속을 거부합니다. 대소문자를 구분합니다. |
| `uniquePlayerNames` | `true` | 대소문자와 관계없이 두 플레이어가 같은 이름을 쓰지 못하게 합니다. 이미 쓰는 이름으로 접속하면 뒤에 숫자가 붙습니다. |
| `reservedNames` | [목록](moderation.md#names) | 플레이어가 쓸 수 없는 이름입니다. 대소문자는 구분하지 않으며 *는 무엇이든 뜻합니다. 이런 이름으로 참가하면 Player와 숫자로 불립니다. PalDefender의 이름은 이 목록이 없어도 아무도 쓸 수 없습니다. |

## 채팅과 문구 {#texts}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `language` | `en` | PalDefender가 채팅과 플레이어에게 사용하는 언어입니다. 로그 파일은 영어로 유지됩니다. |
| `chatSenderName` | `PalDefender` | PalDefender가 채팅에 쓰는 이름입니다. 게임은 SYSTEM을 파란색으로, 다른 이름은 흰색으로 표시하며, 다른 이름을 쓰면 긴 메시지는 여러 부분으로 나뉘어 옵니다. |
| `MOTD` | 세 줄 | 접속할 때 플레이어가 채팅에서 읽는 문구(줄 단위)입니다. {PlayerName}과 {ServerName}은 채워집니다. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | 이 단어가 들어간 채팅 메시지를 막습니다. 게임 관리자는 쓸 수 있습니다. |
| `allowWhispers` | `true` | 플레이어가 /w로 서로 귓속말을 보내고 /r로 답할 수 있습니다. 관리자는 기록에서 읽을 수 있습니다. |
| `hideChatFromOthers` | `true` | 길드 채팅, 근처 플레이어 채팅, 개인 메시지를 읽을 수 있는 플레이어에게만 보냅니다. 이 기능이 없으면 모든 플레이어의 게임이 모든 메시지를 받고 숨기기만 합니다. |
| `chatBypassWait` | `true` | 플레이어가 원하는 만큼 빠르게 채팅할 수 있게 합니다. 끄면 게임의 대기 시간이 유지됩니다. |
| `chatMessageMaxLen` | `128` | 채팅 한 줄의 최대 길이입니다. PalDefender의 긴 메시지는 여러 줄로 나누며, 더 긴 명령어는 받지 않습니다. |

## 채팅 알림 {#announcements}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `announceConnections` | `false` | 누가 접속하고 나갔는지 채팅에 알립니다. |
| `announceAdminConnections` | `false` | 관리자에 대해서도 알립니다. |
| `announcePunishments` | `false` | 부정행위로 추방되거나 차단된 사람을 채팅에 알립니다. |
| `announcePlayerDeaths` | `false` | 누가 어떻게 죽었는지 채팅에 알립니다. |
| `announceOpenOilrigBoxes` | `false` | 원유 채굴 시설의 마지막 상자를 누가 열었는지 채팅에 알립니다. |
| `announceHelicopterKills` | `false` | 시추 시설의 헬리콥터를 누가 격추했는지 채팅에 알립니다. |
| `announcePlayerSummons` | `false` | 플레이어가 어떤 습격 보스를 소환했는지 채팅에 알립니다. |
| `announceAdminSummons` | `false` | 관리자가 어떤 팰을 어디에 생성했는지 채팅에 알립니다. |
| `announceAdminSummonsKill` | `true` | 관리자가 생성한 팰을 누가 처치했는지 채팅에 알립니다. |

## 게임 규칙 {#rules}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | 게임 메뉴의 긴급 부활을 끕니다. |
| `palStatsMaxRank` | `-1` | 플레이어가 팰의 스탯을 얼마나 올릴 수 있는지 정합니다. 0은 불가, -1은 게임이 허용하는 만큼입니다. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | 거점에서 일할 수 없는 팰의 ID입니다. 알파 팰 같은 변종은 별도 항목이 필요합니다. |
| `oilrigChestLockSeconds` | `300` | 대형 원유 채굴 시설의 헬리콥터를 격추한 길드만 마지막 상자를 열 수 있는 시간(초)입니다. 0이면 잠그지 않습니다. |
| `droppedPalPickupRange` | `99999` | 떨어진 팰을 주울 수 있는 거리입니다. 100은 1미터입니다. |
| `treeHitPauseSeconds` | `0.1` | 나무를 두 번 때리는 사이에 지나야 하는 시간(초)입니다. |
| `pvpMaxToBuildingDamage` | `100` | 다른 사람의 건축물에 한 번의 공격이 주는 최대 피해입니다. 0은 피해 없음. |

## 플레이어 기록 {#history}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | 플레이어와 관리자의 행동을 보관합니다. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | 보관하는 일수이며, 더 오래된 것은 삭제됩니다. 0은 영구 보관입니다. |
| `recordPositions` :material-key: | `true` | 지도의 이동 경로와 히트맵을 위해 플레이어의 위치를 보관합니다. 기록이 켜져 있어야 합니다. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | 플레이어의 위치를 보관하는 일수입니다. 단, 나머지 기록보다 오래 보관하지는 않습니다. 플레이어 32명이 쉬지 않고 플레이하면 하루에 6 MB를 차지합니다. |
| `shareChatHistory` | `true` | 관리자뿐 아니라 PalDefender Client를 쓰는 모든 플레이어가 전체 채팅을 읽을 수 있게 합니다. |
| `shareChatSinceFirstJoin` | `true` | 처음 접속한 이후에 작성된 내용만 읽습니다. |

## 로그 파일 {#logs}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `logChat` | `true` | 채팅을 로그에 기록합니다. |
| `logPlayerLogins` | `true` | 접속과 퇴장을 로그에 기록합니다. |
| `logPlayerDeaths` | `true` | 누가 어떻게 죽었는지 로그에 기록합니다. |
| `logPlayerBuildings` | `true` | 플레이어의 건설과 해체를 로그에 기록합니다. |
| `logPlayerSummons` | `true` | 플레이어가 소환한 습격 보스를 로그에 기록합니다. |
| `logPlayerCaptures` | `true` | 플레이어가 포획한 팰을 로그에 기록합니다. |
| `logCraftings` | `true` | 플레이어의 제작을 로그에 기록합니다. |
| `logTechUnlocks` | `true` | 플레이어가 해금한 기술을 로그에 기록합니다. |
| `logFleaMarket` | `true` | 플리마켓의 판매와 구매를 로그에 기록합니다. |
| `logOpenOilrigBoxes` | `true` | 시추 시설의 상자를 연 사람을 로그에 기록합니다. |
| `logHelicopterKills` | `true` | 시추 시설의 헬리콥터를 격추한 사람을 로그에 기록합니다. |
| `logPlayerDamage` | `false` | 플레이어가 주는 피해를 로그에 기록합니다. 양이 많습니다. |
| `logSummonDamage` | `true` | 소환된 팰에게 가하거나 소환된 팰이 가하는 모든 공격을 별도 파일에 기록합니다. |
| `logAllDamage` | `false` | 모든 대상이 입거나 가하는 타격을 별도 파일에 기록합니다. 붐비는 서버에서는 양이 많습니다. |
| `logPlayerIP` | `true` | 플레이어 이름 옆에 IP 주소를 기록합니다. |
| `logPlayerUID` | `false` | 플레이어 이름 옆에 PlayerUId를 기록합니다. |
| `savePlayerIPs` | `true` | 플레이어의 IP 주소를 Players.json에 보관합니다. |
| `logRCON` | `false` | RCON으로 들어오는 명령어를 로그에 기록합니다. |
| `logNetworking` | `false` | 플레이어의 게임이 서버에 요청하는 내용을 별도 파일에 기록합니다. 양이 많습니다. |
| `logNetworkingToConsole` | `true` | 서버 콘솔에도 표시합니다. |

## Discord 웹훅 {#webhooks}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | 비어 있음 | PalDefender가 채팅을 게시할 곳입니다. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | 비어 있음 | PalDefender가 길드 채팅을 게시할 곳입니다. |
| `PalWebhooks.webhookURL_Commands` :material-key: | 비어 있음 | PalDefender가 사용된 명령어를 게시할 곳입니다. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | 비어 있음 | PalDefender가 사망 소식을 게시할 곳입니다. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | 비어 있음 | PalDefender가 접속과 퇴장을 게시할 곳입니다. |
| `PalWebhooks.webhookURL_Summons` :material-key: | 비어 있음 | PalDefender가 소환 내역을 게시할 곳입니다. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | 비어 있음 | PalDefender가 시추 시설에서 일어난 일을 게시할 곳입니다. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | 비어 있음 | PalDefender가 부정행위 적발을 게시할 곳입니다. |

## 관리자 명령어 {#commands}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | 채팅의 관리자 명령어는 관리자 IP 주소에서만 받습니다. |
| `adminIPs` :material-key: | `127.0.0.1` | 관리자 IP 주소입니다. |
| `adminAutoLogin` :material-key: | `false` | 관리자 IP 주소에서 접속한 사람을 비밀번호 없이 게임 관리자로 만듭니다. |
| `allowGodmodeOnehit` :material-key: | `false` | 무적 모드인 관리자는 한 방에 처치합니다. |
| `preventAdminPasswordInChat` :material-key: | `true` | 서버의 관리자 비밀번호가 들어간 채팅 메시지를 막습니다. |

## 서버 및 RCON {#server}

| 설정 | 기본값 | 하는 일 |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | PalDefender를 시작할 수 없으면 서버를 중지하여 보호 없이 실행되지 않게 합니다. |
| `RCONTimeout` | `31` | 명령이 몇 초 동안 없으면 RCON 연결을 닫을지 정합니다. |
| `RCONbase64` | `false` | RCON으로 받은 것 중 Base64로 읽을 수 있는 것은 모두 Base64로 처리합니다. 이 설정이 없어도 PalDefender가 Base64를 알아보므로 거의 필요하지 않습니다. |

## 오늘의 메시지 {#motd}

`MOTD`는 여러 줄의 목록입니다. PalDefender는 다음 단어를 실제 값으로 채웁니다:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## 언어 {#languages}

`language`에는 다음 중 하나를 넣습니다: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

채팅 메시지, 명령어 응답, 추방과 차단 사유, REST API에 적용됩니다. 로그 파일과 콘솔은 영어로 유지되며, 아이템과 팰의 이름도 마찬가지입니다. `MOTD` 같은 PalDefender의 기본 글은 직접 바꾸지 않은 한 번역되어 나옵니다.
