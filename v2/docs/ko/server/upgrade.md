# 버전 1에서 2.0으로

PalDefender 2.0은 버전 1.10의 설정, 차단 목록, 화이트리스트, 템플릿, 가져오기 규칙을 이어받습니다. 직접 손봐야 할 수 있는 것은 두 가지입니다: REST API를 쓰는 도구와 치트를 쓰던 관리자.

## 업데이트하기 전에 {#before-you-update}

1. 1.10보다 이전 버전이라면 1.10.2을 한 번 실행하세요. 가장 오래된 설정은 그 버전만 이어받을 수 있습니다.
2. `PalDefender` 폴더를 복사해 두세요. 이전 버전으로 돌아가려면 필요합니다.
3. REST API를 쓰는 도구를 업데이트하세요. 아래를 참고하세요.

## 자동으로 옮겨지는 것 {#what-moves-by-itself}

처음 시작할 때 이전 이름을 읽고 새 이름으로 저장합니다:

| 이전 | 현재 |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled`(값이 반대) |
| `dontAnnounceAdminConnections` | `announceAdminConnections`(값이 반대) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [플레이어 규칙](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | [Game admin](roles.md#game-admin) 역할 |

`antiDupe`로 시작하는 설정과 `pvpMaxToPalDamage`, `pveMaxToPalBanThreshold`는 더 이상 아무 기능이 없어 삭제되었습니다.

## 관리자 {#admins}

`/AdminPassword`로 로그인하는 플레이어는 이제 `Game admin` 역할을 갖습니다. PalDefender가 이전 설정을 바탕으로 이 역할을 채우므로 전에 하던 일을 그대로 할 수 있습니다. 자신의 역할이 있는 사람은 그 역할이 허용하는 것만 할 수 있습니다.

## REST API {#rest-api}

이전 주소는 없어졌습니다. 주소마다 새 주소가 있습니다. [버전 1에서 옮겨 오기](../api/moving.md)를 참고하세요. `REST.*`가 있는 토큰은 이제 전보다 훨씬 많은 일을 할 수 있으므로 토큰을 확인하세요.

## 이전 버전으로 돌아가기 {#going-back}

서버를 중지하고, 이전 파일과 복사해 둔 `PalDefender` 폴더를 되돌려 놓은 다음 시작하세요. [버전 1의 위키](https://ultimeit.github.io/PalDefender/)는 계속 온라인으로 볼 수 있습니다.
