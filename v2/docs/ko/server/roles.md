# 역할과 권한

역할은 관리자가 창에서, 그리고 채팅 명령어로 무엇을 할 수 있는지 정합니다. 그 이상은 어디에서도 할 수 없습니다. 서버가 모든 작업을 하나하나 검사합니다.

![한 서버의 관리자와 역할](../../assets/client/admins.png)

## 역할의 종류 {#roles}

| 역할 | 대상 |
| --- | --- |
| `Owner` | 서버의 주인입니다. 모든 것을 할 수 있습니다. 이 역할은 바꿀 수 없으며, 서버에는 항상 소유자가 한 명은 남습니다. |
| `Admin` | 믿을 수 있는 사람입니다. 거의 모든 것을 할 수 있지만 관리자 초대, 역할 편집, 치트 사용은 할 수 없습니다. |
| `Moderator` | 도우미입니다. 관전, 경고, 추방, 차단, 순간이동, 신고 처리를 할 수 있지만 아무것도 지급할 수 없습니다. |
| `Viewer` | 보기만 합니다: 플레이어, 지도, 길드, 통계. |
| `Game admin` | 게임의 관리자 비밀번호로 로그인했으며 다른 역할이 없는 사람입니다. [아래](#game-admin)를 참고하세요. |

*관리자* 페이지의 *새 역할*로 나만의 역할을 만듭니다. 이름을 정하고 허용할 작업을 체크하세요. 변경 내용은 접속 중인 관리자에게도 바로 적용됩니다.

![역할 만들기](../../assets/client/role-editor.png)

- 자신에게 없는 권한은 아무도 줄 수 없고, 자신보다 더 많은 것을 할 수 있는 역할도 바꿀 수 없습니다.
- 처음에는 소유자만 역할을 편집할 수 있습니다. `Roles.Manage`를 주면 다른 역할도 할 수 있습니다.
- 누군가 가지고 있는 역할은 삭제할 수 없습니다.

## 역할 부여하기 {#giving}

두 가지 방법이 있습니다. 둘 다 *관리자* 페이지에 있습니다.

**일회용 비밀번호로**(클라이언트가 있는 모두에게 가능): *누군가 초대하기*를 눌러 역할을 고르고 비밀번호를 전달하세요. 상대방은 접속해서 `Insert`를 누르고 입력합니다. 한 번만, 그리고 정한 기간 안에만 쓸 수 있습니다.

**계정에**(Steam 플레이어, 클라이언트가 없어도 가능): *계정에 역할 부여*를 누르고 플레이어를 고르거나 UserId를 입력하세요. 접속하는 즉시 역할을 갖습니다.

!!! warning "계정에 부여한 역할에는 계정 확인이 필요합니다"
    PalDefender는 게임이 계정을 확인한 뒤에만 이런 역할을 줍니다. Xbox 앱 플레이어와 `-NoSteam` 또는 `bUseAuth=False`로 실행하는 서버에서는 계정이 확인되지 않아 누구나 다른 사람인 척할 수 있습니다. 그런 경우에는 일회용 비밀번호나 본인만의 비밀번호를 사용하세요. 이 때문에 플레이하지 못하는 사람은 없습니다.

## 본인만의 비밀번호 {#passwords}

*이 역할을 가진 모든 사람에게 본인만의 비밀번호를 요구합니다*를 켜면 역할이 더 안전해집니다. 이 역할의 관리자는 접속할 때마다 로그인하며, 그전에는 역할이 아무것도 허용하지 않습니다.

- 클라이언트가 있으면 창에서 비밀번호를 묻습니다.
- 클라이언트가 없으면 처음에는 `/setlogin <password>`, 그다음부터는 `/login <password>`를 입력합니다.
- 비밀번호를 다섯 번 틀리면 플레이어는 다시 접속해야 합니다.
- 잊어버렸나요? *관리자* 페이지에서 *비밀번호 초기화*를 누르세요. 서버는 솔트를 더한 Argon2id 해시만 보관하므로 비밀번호를 누구에게도 보여 줄 수 없습니다.

## 게임의 관리자 {#game-admin}

`/AdminPassword`나 `/adminlogin`으로 로그인했고 자신의 역할이 없는 사람은 `Game admin` 역할을 받습니다. 이 역할이 허용하는 것은 바꿀 수 있지만, 이름을 바꾸거나 삭제할 수는 없습니다. 명령어 전용 역할이므로 관리자 비밀번호로는 창을 열 수 없습니다.

자신의 역할이 있는 사람은 관리자 비밀번호를 써도 그 역할이 허용하는 것만 할 수 있습니다. 비밀번호가 작동하는 주소는 `useAdminWhitelist`와 `adminIPs`로 정합니다.

## 관리자의 치트 {#cheats}

관리자는 부정행위 검사로 추방되거나 차단되지 않습니다. 그래도 치트는 막고 다른 관리자에게 알립니다. 어떤 역할이 치트를 실제로 쓰게 하려면 *PalDefender가 허용하는 치트*에서 체크하세요. 그러면 검사가 그 역할을 건너뛰고 아무에게도 알리지 않습니다.

서버를 크래시시키는 요청과 다른 플레이어의 이름으로 온 요청에 대한 검사는 아무도 끌 수 없습니다.

## 항상 금지 {#denied}

역할 편집기의 *항상 금지*는 역할이 허용하는 모든 것보다 우선합니다. *플레이어*의 모든 권한이 있지만 아이템은 절대 지급하면 안 되는 역할이라면, *플레이어*를 체크하고 *아이템 지급*을 금지하세요.

## 파일에서 {#file}

역할은 `PalDefender/AdminClient.json`에 있습니다. `Players.*`는 `Players.`로 시작하는 모든 것을, `*`는 모든 것을 뜻합니다.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

이 파일의 `"Enabled": false`는 이 서버의 모든 사람에게 창을 끕니다.

## 모든 권한 {#permissions}

체크 표시는 새 서버에서 각 역할이 가진 권한입니다. 소유자는 모두 가지고 있습니다. 일부 권한에는 다른 권한이 포함됩니다. 차단할 수 있으면 해제도 할 수 있고, 무언가를 바꿀 수 있으면 볼 수도 있습니다.

[REST API](../api/index.md#permissions)에는 `REST.`로 시작하는 별도의 권한이 있습니다

### 플레이어 {#p-players}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | 플레이어와 프로필 보기 | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | ID와 IP 주소 보기 | ✓ | ✓ | |
| `Players.Kick` | 플레이어 추방 | ✓ | ✓ | |
| `Players.Ban` | 플레이어 차단 | ✓ | ✓ | |
| `Players.Unban` | 플레이어 차단 해제 | ✓ | ✓ | |
| `Players.ViewBans` | 차단된 사람 보기 | ✓ | ✓ | |
| `Players.Warn` | 플레이어 경고 | ✓ | ✓ | |
| `Players.ViewNotes` | 플레이어에 대한 메모와 경고 읽기 | ✓ | ✓ | |
| `Players.AddNote` | 플레이어에 대한 메모 쓰기 | ✓ | ✓ | |
| `Players.DeleteNote` | 메모 삭제 및 경고 취소 | ✓ | | |
| `Players.SaveReason` | 모든 관리자를 위해 사유 저장 | ✓ | | |
| `Players.DeleteReason` | 저장된 사유 삭제 | ✓ | | |
| `Players.ViewGifts` | 오프라인 플레이어 선물 보기 | ✓ | | |
| `Players.CancelGift` | 오프라인 플레이어 선물 회수 | ✓ | | |
| `Players.TeleportTo` | 플레이어에게 순간이동 | ✓ | ✓ | |
| `Players.Watch` | 플레이어 관전 | ✓ | ✓ | |
| `Players.Bring` | 플레이어를 자신에게 소환 | ✓ | ✓ | |
| `Players.Hurt` | 플레이어에게 피해 주기 | ✓ | | |
| `Players.Kill` | 플레이어 처치 | ✓ | | |
| `Players.GiveItem` | 아이템 지급 | ✓ | | |
| `Players.DeleteItem` | 아이템 삭제 | ✓ | | |
| `Players.GivePal` | 팰 지급 | ✓ | | |
| `Players.GiveEgg` | 알 지급 | ✓ | | |
| `Players.DeletePal` | 팰 삭제 | ✓ | | |
| `Players.Undo` | 관리자가 지급하고 삭제한 것 되돌리기 | ✓ | | |
| `Players.GiveExp` | 경험치 지급 | ✓ | | |
| `Players.SetMoney` | 돈 변경 | ✓ | | |
| `Players.SetRelic` | 쿠룰리스 상 변경 | ✓ | | |
| `Players.ChangeStatusPoints` | 스테이터스 포인트 변경 | ✓ | | |
| `Players.ChangeTechnologyPoints` | 기술 포인트 변경 | ✓ | | |
| `Players.ChangeAncientPoints` | 고대 기술 포인트 변경 | ✓ | | |
| `Players.LearnTechnology` | 기술 지급 | ✓ | | |
| `Players.ForgetTechnology` | 기술 제거 | ✓ | | |

### 실시간 로그 {#p-log}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | 접속, 퇴장, 치트 보기 | ✓ | ✓ | ✓ |

### 거점 {#p-bases}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | 거점과 건축물 보기 | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | 거점 전체 파괴 | ✓ | | |
| `Bases.DestroyInactive` | 더 이상 아무도 쓰지 않는 거점 파괴 | ✓ | | |
| `Bases.DestroyBuilding` | 건축물 하나씩 파괴 | ✓ | | |
| `Bases.ViewStored` | 저장한 거점 보기 | ✓ | | |
| `Bases.Store` | 거점 저장 | ✓ | | |
| `Bases.PutBack` | 저장한 거점 복원 | ✓ | | |
| `Bases.PlaceCopy` | 저장한 거점의 복사본 설치 | ✓ | | |
| `Bases.DeleteStored` | 저장한 거점 삭제 | ✓ | | |

### 지도 {#p-map}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | 지도 보기 | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | 거점으로 순간이동 | ✓ | ✓ | |
| `Map.TeleportToPoint` | 지도 어디로든 순간이동 | ✓ | ✓ | |
| `Map.GoBack` | 순간이동 후 되돌아가기 | ✓ | ✓ | |

### 기록 {#p-history}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `History.View` | 기록과 채팅 읽기 | ✓ | ✓ | |

### 통계 {#p-statistics}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | 통계 보기 | ✓ | ✓ | ✓ |

### 크리에이티브 {#p-creative}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | 팰 생성 | ✓ | | |
| `Creative.SpawnNpc` | NPC 생성 | ✓ | | |
| `Creative.Summon` | 소환 실행 | ✓ | | |
| `Creative.GiveKit` | 키트 지급 | ✓ | | |
| `Creative.SaveKit` | 키트 만들기 및 변경 | ✓ | | |
| `Creative.DeleteKit` | 키트 삭제 | ✓ | | |
| `Creative.ResetOilrig` | 시추 시설과 그곳에서 파괴되는 것 초기화 | ✓ | | |
| `Creative.RestoreLaunchers` | 오픈 월드의 파괴된 미사일 발사대 다시 세우기 | ✓ | | |

### 길드 {#p-guilds}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | 길드 보기 | ✓ | ✓ | ✓ |
| `Guilds.Create` | 길드 만들기 | ✓ | | |
| `Guilds.Rename` | 길드 이름 변경 | ✓ | | |
| `Guilds.SetRank` | 길드 직급 변경 | ✓ | | |
| `Guilds.Join` | 플레이어를 길드에 넣기 | ✓ | | |
| `Guilds.Leave` | 플레이어를 길드에서 내보내기 | ✓ | | |
| `Guilds.ViewStorage` | 길드 상자와 보관함 보기 | ✓ | | |
| `Guilds.AddItem` | 안에 아이템 넣기 | ✓ | | |
| `Guilds.DeleteItem` | 안의 아이템 삭제 | ✓ | | |

### 메시지 {#p-messages}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | 플레이어에게 메시지 보내기 | ✓ | ✓ | |
| `Messages.Broadcast` | 모두에게 메시지 보내기 | ✓ | ✓ | |
| `Messages.Alert` | 모두에게 알림 표시 | ✓ | ✓ | |

### 운영진 채팅 {#p-staffchat}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | 운영진 채팅 읽기 | ✓ | ✓ | |
| `StaffChat.Write` | 운영진 채팅에 쓰기 | ✓ | ✓ | |

### 신고 {#p-reports}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | 플레이어 신고 보기 | ✓ | ✓ | |
| `Reports.Handle` | 신고 담당 및 종료 | ✓ | ✓ | |

### 이벤트 {#p-events}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | 이벤트(서버가 자동으로 하는 일) 보기 | ✓ | | |
| `Events.Manage` | 역할이 허용하는 작업을 하는 이벤트 만들기 및 변경 | ✓ | | |

### 구역 {#p-zones}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | 지도에서 구역 보기 | ✓ | ✓ | ✓ |
| `Zones.Manage` | 구역 그리기, 변경, 삭제 | ✓ | | |
| `Zones.Bypass` | /bypass로 자신에게 구역 규칙 적용 안 하기 | ✓ | ✓ | |

### 플레이어 규칙 {#p-rules}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | 플레이어가 해서는 안 되는 것에 대한 규칙 보기 | ✓ | ✓ | |
| `Rules.Manage` | 이 규칙들을 만들고, 변경하고, 삭제 | ✓ | | |
| `Rules.Bypass` | /bypass로 자신에게 해당 규칙 적용 안 하기 | ✓ | ✓ | |

### 서버 {#p-server}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | 서버 상태 보기 | ✓ | ✓ | ✓ |

### 서버 설정 {#p-settings}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | PalDefender 설정 보기 | ✓ | | |
| `Settings.Change` | PalDefender 설정 변경 | ✓ | | |
| `Settings.ChangeBannedNames` | 접속할 수 없는 이름 변경 | | | |

### 화이트리스트 {#p-whitelist}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | 화이트리스트 보기 | ✓ | | |
| `Whitelist.Add` | 화이트리스트에 플레이어 추가 | ✓ | | |
| `Whitelist.Remove` | 화이트리스트에서 플레이어 제거 | ✓ | | |
| `Whitelist.Switch` | 화이트리스트 켜고 끄기 | | | |

### 관리자 {#p-admins}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | 관리자 보기 | ✓ | | |
| `Admins.Invite` | 관리자 초대 | | | |
| `Admins.CancelInvite` | 초대 취소 | | | |
| `Admins.Revoke` | 관리자의 접근 권한 회수 | | | |
| `Roles.Manage` | 역할을 편집하고 계정에 부여 | | | |
| `Audit.View` | 관리자가 한 일 읽기 | ✓ | | |

### 채팅 명령어와 치트 {#p-commands}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | /setadmin처럼 다른 권한이 없는 관리자 명령어 사용 | | | |
| `Cheats.GodMode` | 자신의 무적 모드 켜기 | | | |

### PalDefender가 허용하는 치트 {#p-cheats-bypass}

| 권한 | 허용하는 것 | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | 아이템 치트 | | | |
| `Cheats.Bypass.Spawn` | 팰 생성 및 개발자 기능 | | | |
| `Cheats.Bypass.Spheres` | 금지되었거나 없는 팰 스피어 | | | |
| `Cheats.Bypass.PalStats` | 비정상적인 팰 능력치와 공격 스킬 | | | |
| `Cheats.Bypass.ImportPals` | 금지된 팰 가져오기 | | | |
| `Cheats.Bypass.Damage` | 피해 치트 | | | |
| `Cheats.Bypass.Ammo` | 탄약 치트 | | | |
| `Cheats.Bypass.Stamina` | 기력 치트 | | | |
| `Cheats.Bypass.Fly` | 팰 없이 비행 | | | |
| `Cheats.Bypass.Distance` | 멀리서 줍기 및 열기 | | | |
| `Cheats.Bypass.Craft` | 잠금 해제되지 않은 것 제작 | | | |
| `Cheats.Bypass.Technology` | 포인트가 부족한 기술 | | | |
| `Cheats.Bypass.Dupe` | 아이템 복제 | | | |
| `Cheats.Bypass.Containers` | 다른 플레이어의 보관함과 인벤토리 | | | |
| `Cheats.Bypass.OthersPals` | 다른 플레이어의 팰 들기 및 옮기기 | | | |
| `Cheats.Bypass.Dismantle` | 다른 플레이어의 건축물 해체 | | | |
| `Cheats.Bypass.Rename` | 다른 플레이어 이름 변경 | | | |
| `Cheats.Bypass.Surgery` | 의사 없이 팰 수술 | | | |
| `Cheats.Bypass.Rewards` | 게임이 지급할 의무가 없는 보상 | | | |
| `Cheats.Bypass.Fishing` | 낚시 치트 | | | |
| `Cheats.Bypass.FleaMarket` | 벼룩시장 치트 | | | |
