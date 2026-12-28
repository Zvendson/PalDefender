# 작업

이 주소들은 실제로 무언가를 실행합니다. `POST`를 사용하고 필드를 JSON으로 보내세요. 대괄호 안의 필드는 생략할 수 있습니다.

- `Player`는 UserId, PlayerUId 또는 접속 중인 사람의 이름입니다.
- 플레이어를 대상으로 하는 작업은 대부분 `Player` 대신 `Players`도 받습니다. 최대 100명의 목록이거나, 접속 중인 모두를 뜻하는 `"Online"`입니다. 응답의 `Results`에는 각 플레이어의 결과가 한 줄씩 들어 있습니다.
- `By`는 접속 중인 플레이어입니다. 위치가 필요한 작업은 이 플레이어의 위치를 기준으로 실행됩니다.
- `"WhenTheyJoin": true`를 넣으면 지급하는 것이 오프라인 플레이어를 위한 선물이 됩니다.

## 지급과 회수 {#give}

| 주소 | 필드 |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item`(알), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates`(파일 이름 목록) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount`(음수이면 회수) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`(프로필에 나온 그대로) |
| `players/delete-items` | `Player`, `Slots`: 같은 항목의 목록, 최대 200개 |
| `players/delete-pal` | `Player`, `Pal`(프로필에 나온 ID) |
| `undo/apply` | `Undo`(해당 번호) |
| `gifts/cancel` | `Gift`(해당 번호) |

`NewPal`에는 `Species`만 있으면 됩니다. `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky`, `Nickname`도 넣을 수 있습니다.

## 제재 관리 {#moderation}

| 주소 | 필드 |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]`(없으면 영구) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, 추가할 때는 `[Minutes]` |
| `bans/add-ip`, `bans/remove-ip` | `Address`, 추가할 때는 `[Minutes]` |
| `bans/lift` | `UserId` 또는 `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note`(해당 번호) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report`(해당 번호) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: UserId, IP 주소 또는 패턴 |
| `whitelist/switch` | `On` |

`Cause`는 `Attack`, `Fall`, `Poison`, `Burn`, `Drown`, `Temperature` 중 하나입니다.

## 메시지 {#messages}

| 주소 | 필드 |
| --- | --- |
| `messages/broadcast` | `Text`: 모두에게 보내는 채팅 한 줄 |
| `messages/alert` | `Text`: 모두에게 보여 주는 큰 알림 |
| `messages/send` | `Player`, `Text`, `[AsNotice]` 또는 `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType`은 `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant`, `PlayerAlert` 중 하나입니다.

![게임에 표시된 경고 알림](../../assets/server/alert.webp)

## 순간이동 {#teleport}

| 주소 | 필드 |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` 또는 `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player`(관전할 때만), `By` |

## 생성 {#spawn}

| 주소 | 필드 |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, 그리고 `Spawn`에 `Where`가 없으면 `By` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, 그리고 `Spawn`에 `Where`가 없으면 `By` |
| `creative/summon` | `Summon`(파일) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn`에는 `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle`, `BossName`을 넣을 수 있습니다.

## 길드와 거점 {#guilds}

| 주소 | 필드 |
| --- | --- |
| `guilds/create` | `Player`(길드장), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]`(거점 주변 거리, 미터 단위, 최대 500) |
| `bases/put-back` | `Stored`(해당 `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` 또는 `By`, `[Turn]`(각도), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases`(ID 최대 200개), `Days` |
| `bases/stop-cleanup` | |

## 서버 {#server}

| 주소 | 필드 |
| --- | --- |
| `zones/save`, `rules/save` | [구역 또는 규칙](../server/zones-and-rules.md)입니다. 번호가 없으면 새로 만듭니다. |
| `zones/delete`, `zones/switch` | `Zone`, 켜고 끌 때는 `On` |
| `rules/delete`, `rules/switch` | `Rule`, 켜고 끌 때는 `On` |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, 기존 이벤트를 바꿀 때는 `[Event]` |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: `Key`, `Now`, `[Was]`의 목록 |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
