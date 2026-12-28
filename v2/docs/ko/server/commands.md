# 명령어

명령어는 게임 채팅에 입력하거나, 슬래시를 빼고 [RCON](rcon.md)으로 보내세요.

- `<this>`는 꼭 필요하고, `[this]`는 생략할 수 있습니다.
- **플레이어**는 `steam_76561190000000000`이나 `gdk_2535400000000000` 같은 UserId 또는 PlayerUId를 뜻합니다. `/iwantplayerlist`를 쓰면 게임의 플레이어 목록에 표시되고, 창의 프로필에도 나옵니다.
- **RCON**은 명령어가 RCON에서도 작동하는지 알려 줍니다. RCON에는 게임 속 캐릭터가 없으므로 항상 위치나 플레이어를 지정해야 합니다.
- **권한**은 명령어를 쓰기 위해 [역할](roles.md)에 필요한 것입니다.

!!! tip "ID는 어디서 찾나요?"
    [paldeck.cc](https://paldeck.cc/)에서 [아이템](https://paldeck.cc/items), [팰](https://paldeck.cc/pals), [기술](https://paldeck.cc/technology), [건축물](https://paldeck.cc/buildings), [패시브 스킬](https://paldeck.cc/passives), [스킬](https://paldeck.cc/skills)의 ID를 볼 수 있습니다. 창에서는 모두 이름으로 고릅니다.

![채팅에 나온 PalDefender의 응답](../../assets/server/chat.png)

## 모든 플레이어용 {#players}

| 명령어 | 하는 일 |
| --- | --- |
| `/w <player> <message>`, `/whisper` | 한 플레이어에게만 메시지를 보냅니다. 여기서는 이름도 쓸 수 있습니다. |
| `/r <message>`, `/reply` | 마지막으로 나에게 메시지를 보낸 사람에게 답합니다. |
| `/report <player> <reason>` | 플레이어를 관리자에게 신고합니다. |
| `/setlogin <password>` | 역할이 있는 플레이어용: 비밀번호를 정합니다. |
| `/login <password>` | 역할이 있는 플레이어용: 로그인합니다. |
| `/adminlogin <password>` | `/AdminPassword`처럼 서버의 관리자 비밀번호로 로그인합니다. |

## 제재 관리 {#moderation}

| 명령어 | 하는 일 | RCON | 권한 |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | 플레이어를 추방합니다. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | 플레이어를 영구 차단합니다. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | 일정 기간 차단합니다. 예: `30m`, `12h`, `7d`, `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | 접속 중인 플레이어의 IP 주소를 차단합니다. | ✓ | `Players.Ban` |
| `/banip <address>` | IP 주소를 차단합니다. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | 차단을 해제합니다. | ✓ | `Players.Unban` |
| `/unbanip <address>` | IP 주소의 차단을 해제합니다. | ✓ | `Players.Unban` |
| `/getip <player>` | 플레이어의 IP 주소를 표시합니다. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | 플레이어를 화이트리스트에 추가합니다. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | 플레이어를 화이트리스트에서 뺍니다. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | 화이트리스트를 표시합니다. | ✓ | `Whitelist.View` |
| `/spectate` | 게임의 관전 모드를 켭니다. | | `Commands.UseOthers` |
| `/imcheater` | 부정행위자가 어떤 처리를 받는지 자신에게 시험해 봅니다. | | `Commands.UseOthers` |

## 플레이어 {#characters}

| 명령어 | 하는 일 | RCON | 권한 |
| --- | --- | :-: | --- |
| `/tp …` | 순간이동합니다. [아래](#tp)를 참고하세요. | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | 나 또는 플레이어가 서 있는 위치를 표시합니다. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | 체력을 깎습니다. `50` 같은 수치나 `25%` 같은 비율을 씁니다. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | 플레이어를 처치합니다. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | 경험치를 지급합니다. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | 사용하지 않은 스테이터스 포인트를 지급합니다. 음수이면 회수합니다. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | 기술 포인트를 지급합니다. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | 고대 기술 포인트를 지급합니다. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | 기술 하나를, `all`이면 모두를 가르칩니다. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | 기술 하나를, `all`이면 모두를 회수합니다. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | 플레이어의 이름을 바꿉니다. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | 플레이어를 소속 길드의 길드장으로 만듭니다. | ✓ | `Guilds.SetRank` |

다음 명령어는 나 자신에게 같은 일을 하며 플레이어를 지정할 필요가 없습니다: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## 아이템 {#items}

| 명령어 | 하는 일 | RCON | 권한 |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | 아이템을 지급합니다. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | 여러 아이템을 지급합니다. 예: `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | 나에게 아이템을 지급합니다. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | 아이템을 삭제합니다. `all`이면 그 아이템을 전부 삭제합니다. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | 여러 아이템을 삭제합니다. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` 또는 `all`을 비웁니다. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | [종류](#relics)를 골라 쿠룰리스 상을 지급합니다. | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | 나에게 쿠룰리스 상을 지급합니다. | | `Players.SetRelic` |

## 팰 {#pals}

| 명령어 | 하는 일 | RCON | 권한 |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | 팰을 지급합니다. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | 나에게 팰을 지급합니다. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | [템플릿](pal-templates.md)으로 만든 팰을 지급합니다. | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | 나에게 템플릿으로 만든 팰을 지급합니다. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | 해당 팰이 든 [알](#eggs)을 지급합니다. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | 나에게 그런 알을 지급합니다. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | 템플릿으로 만든 팰이 든 알을 지급합니다. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | 나에게 그런 알을 지급합니다. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | 나에게 매우 강한 Jetragon이나 캐릭터를 강하게 해 주는 팰을 지급합니다. | | `Players.GivePal` |
| `/exportpals [player]` | 플레이어의 모든 팰을 템플릿으로 저장합니다. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | 팰을 삭제합니다. [아래](#deletepals)를 참고하세요. | ✓ | `Players.DeletePal` |

## 생성 {#spawning}

| 명령어 | 하는 일 | RCON | 권한 |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | 내 근처나 지정한 위치에 팰을 생성합니다. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | 위와 같으며, 누가 피해를 얼마나 주는지 집계합니다. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | [템플릿](pal-templates.md)으로 만든 팰을 생성합니다. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | 위와 같으며, 피해량을 집계합니다. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | NPC를 생성합니다. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | 보상이 있는 [소환](summons.md)을 실행합니다. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | 시추 시설을 초기화합니다. [아래](#resetoilrig)를 참고하세요. | | `Creative.ResetOilrig` |

## 거점 {#bases}

| 명령어 | 하는 일 | RCON | 권한 |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | 가장 가까운 거점이 누구의 것인지 알려 줍니다. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | 그 거점으로 순간이동합니다. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | 그 거점을 파괴합니다. PalDefender가 먼저 저장합니다. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | 가장 가까운 거점을 [저장](bases.md)합니다. | ✓ | `Bases.Store` |
| `/storedbases` | 가장 최근에 저장한 거점 10개를 표시합니다. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | 저장한 거점을 복원합니다. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | 내가 서 있는 곳에 내 길드의 거점으로 복사본을 설치합니다. | | `Bases.PlaceCopy` |
| `/findbases …` | 아무도 쓰지 않는 거점을 찾습니다. [아래](#findbases)를 참고하세요. | ✓ | `Commands.UseOthers` |
| `/exportguilds` | 모든 길드를 `PalDefender/guildexport.json`에 씁니다. | ✓ | `Commands.UseOthers` |

## 서버 {#server}

| 명령어 | 하는 일 | RCON | 권한 |
| --- | --- | :-: | --- |
| `/version` | 게임과 PalDefender의 버전을 표시합니다. | ✓ | `Server.View` |
| `/reloadcfg` | 설정, 화이트리스트, 차단 목록을 다시 읽습니다. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | 채팅으로 모두에게 메시지를 보냅니다. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | 모두에게 큰 알림을 표시합니다. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | 한 플레이어에게 보냅니다: `msg`, `log`, `ilog`, `vilog` 또는 `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | 시간을 설정합니다: `0`~`23`, `day` 또는 `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | 서버를 다시 시작할 때까지 PvP를 켜거나 끕니다. | | `Commands.UseOthers` |
| `/setting …` | 실행 중인 게임의 설정을 읽고 바꿉니다. [아래](#setting)를 참고하세요. | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | 플레이어를 게임 관리자로 만들거나 그 권한을 회수합니다. 서버를 나가면 끝납니다. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | `adminIPs`에 주소를 추가합니다. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | 게임 메뉴에 모든 플레이어의 ID를 표시합니다. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | 기술 또는 스킨의 ID 목록을 표시합니다. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | RCON용 명령어 목록을 표시합니다. | 전용 | |

![경고 알림](../../assets/server/alert.webp)

## 나 자신 {#self}

| 명령어 | 하는 일 | 권한 |
| --- | --- | --- |
| `/godmode [on or off]` | 피해를 전혀 받지 않으며 음식도 필요 없습니다. | `Cheats.GodMode` |
| `/admingun`, `/agun` | 맞는 것을 모두 파괴하는 총을 지급합니다. 죽거나 서버를 나가면 사라집니다. 앉은 자세로 상자를 쏘면 내용물도 삭제됩니다. | `Commands.UseOthers` |
| `/bypass [on or off]` | 나에게 적용되는 [구역 규칙과 플레이어 규칙](zones-and-rules.md#bypass)을 끕니다. | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | 내 관리자 권한을 끝냅니다. | |

## 일부 명령어 자세히 보기 {#more-about-some-commands}

### /tp {#tp}

| 명령어 | 누가 어디로 가는지 |
| --- | --- |
| `/tp <player>` | 나를 그 플레이어에게 |
| `/tp <player> <player>` | 첫 번째 플레이어를 두 번째 플레이어에게 |
| `/tp <X> <Y> [Z]` | 나를 지도의 그 위치로 |
| `/tp <player> <X> <Y> [Z]` | 그 플레이어를 그 위치로 |
| `/tp home` | 나를 내 길드의 가장 가까운 거점으로 |
| `/tp oilrig`, `/tp oilrig:Lv60` | 나를 시추 시설로: `Lv30`, `Lv55` 또는 `Lv60` |

`Z`가 없으면 PalDefender가 지면을 찾습니다.

### /deletepals {#deletepals}

!!! danger "필터가 없으면 플레이어의 모든 팰이 삭제됩니다"
    PalDefender가 이해하지 못하는 필터를 쓰면 아무것도 삭제되지 않습니다.

| 필터 | 예시 |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3`은 최대 세 마리를 삭제합니다 |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>`는 `lv30`, `lv55`, `lv60` 또는 `all`입니다. `[part]`는 `cannons`, `gastanks`, `enemies` 또는 `helicopter`이며, 없으면 시설 전체를 처음 상태로 되돌립니다. `/resetoilrig launchers`는 오픈 월드에서 파괴된 미사일 발사대를 다시 세웁니다. 게임은 이 발사대를 다시 세우지 않습니다.

시설에 있는 플레이어에게는 멀리 갔다가 돌아온 뒤에야 새 가스 탱크가 보입니다.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit`은 처음 찾은 거점으로, `next`는 다음 거점으로 데려가고, `kill`은 지금 보고 있는 거점을 파괴합니다. 창에서는 목록으로 같은 일을 할 수 있습니다. [비활성 거점](bases.md#inactive)을 참고하세요.

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

실행 중인 게임만 바꾸며, 다시 시작하면 사라집니다. 플레이어의 게임에는 이전 값이 표시될 수 있습니다. 계속 유지하려면 `PalWorldSettings.ini`를 사용하세요.

### 알 {#eggs}

알의 이름은 `PalEgg_`에 속성과 `01`부터 `05`까지의 크기를 붙인 것입니다. 예: `PalEgg_Dragon_05`. 속성은 `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark`, `Dragon`입니다.

### 쿠룰리스 상 {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
