# 읽기

이 주소들은 읽기만 합니다. `GET`을 사용하고 필드를 주소에 넣으세요: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player`는 UserId, PlayerUId 또는 접속 중인 사람의 이름입니다.

## 플레이어 {#players}

| 주소 | 필드 | 응답 내용 |
| --- | --- | --- |
| `players/list` | | 지금까지 접속한 모든 플레이어 |
| `players/find` | `Text`, `Key`, `Limit` | 기록에 있는 플레이어 |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | 프로필(오프라인도 가능). `Part`는 `Overview`, `Items`, `Pals`, `Bases`, `Statistics` 중 하나입니다. |
| `players/inventory` | `Player` | 접속 중인 플레이어의 아이템 |
| `players/pals` | `Player` | 플레이어의 팰 |
| `players/technologies` | `Player` | 플레이어의 기술 |
| `players/progression` | `Player` | 레벨, 포인트, 쿠룰리스 상 |
| `players/notes` | `Player` | 메모와 경고 |
| `bans/overview`, `bans/list` | | 차단과 저장된 사유, 또는 차단만 |
| `gifts/list` | | 대기 중인 선물 |
| `reports/list` | | 신고 |

## 월드 {#world}

| 주소 | 필드 | 응답 내용 |
| --- | --- | --- |
| `map/overview` | `Offline` | 플레이어와 거점, 그리고 그 위치 |
| `map/buildings` | `Base`, 또는 `Near`(`x,y`)와 `Radius` | 건축물 |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | 플레이어의 이동 경로 |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | 플레이어가 있던 곳, 또는 어떤 일이 일어난 곳 |
| `zones/list`, `rules/list` | | 구역과 플레이어 규칙 |
| `oilrigs/list` | | 시추 시설에서 파괴된 것 |
| `guilds/list` | | 길드와 그 길드원 및 거점 |
| `guilds/details` | `Guild` | 한 길드의 모든 정보 |
| `guilds/storage` | `Guild`, `Container` | 길드의 보관함 목록, 또는 한 보관함의 내용. `GuildChest`는 길드 상자입니다. |
| `items/owners` | `Item` | 아이템을 가진 곳: 접속 중인 플레이어와 보관함 |
| `items/offline-owners` | `Item` | 같은 내용을 오프라인 플레이어에 대해 |
| `bases/inactive` | `Days` | 그 기간 동안 아무도 쓰지 않은 거점 |
| `bases/cleanup` | | 비활성 거점 제거의 진행 상황 |
| `bases/stored` | | 저장한 거점 |

## 기록과 채팅 {#history}

| 주소 | 필드 | 응답 내용 |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | 일어난 일(최신순) |
| `history/suspects` | | 부정행위로 적발된 플레이어 |
| `messages/chat` | `Before`, `Limit` | 전체 채팅 |
| `staff-chat/read` | | 운영진 채팅 |
| `undo/list` | | 되돌릴 수 있는 것 |

`Kinds`에는 다음 중 하나 이상을 쉼표로 구분해 넣습니다: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

시간은 1970년부터 지난 초로 나타냅니다.

## 서버 {#server}

| 주소 | 필드 | 응답 내용 |
| --- | --- | --- |
| `server/status` | | 플레이어, 프레임 속도, 날짜와 시간, 가동 시간, 버전 |
| `server/version` | | PalDefender의 버전 |
| `server/catalog` | | 모든 아이템, 팰, NPC, 쿠룰리스 상의 ID와 이름 |
| `creative/list` | | 키트와 소환 |
| `events/list` | | 이벤트와 각 이벤트의 다음 실행 시각 |
| `admins/list` | | 관리자, 역할, 대기 중인 초대 |
| `settings/list` | | 설정. 웹훅은 설정되어 있는지만 알려 줍니다. |
| `whitelist/list` | | 화이트리스트 |
