# 구역과 플레이어 규칙

**구역**은 자체 규칙이 있는 지도의 한 부분입니다. **플레이어 규칙**은 모든 곳 또는 일부 구역에서 플레이어에게 특정한 일을 금지합니다. 둘 다 창에서 만드는 것이 가장 쉽습니다. 파일은 직접 편집하기를 좋아하는 분을 위한 것입니다.

## 구역 {#zones}

![구역과 그 규칙](../../assets/client/zones.png)

| 규칙 | 하는 일 |
| --- | --- |
| *아무도 건축할 수 없음* | 이미 그곳에 있는 것은 남습니다. |
| *다른 사람의 건축물 보호* | 플레이어는 다른 길드의 건축물을 손상시킬 수 없습니다. |
| PvP | 서버의 나머지 지역과 같게, 여기서 금지, 또는 여기서만 허용. PvP가 켜진 서버에서만 의미가 있습니다. |
| 들어갈 수 있는 사람 | 아무도 못 들어오게 하거나 특정 레벨의 플레이어만 허용합니다. 다른 사람은 경고를 받은 뒤 체력을 잃거나 밖으로 순간이동됩니다. |
| 메시지 | 플레이어가 들어오고 나갈 때 읽는 글입니다. |

구역을 그리는 방법은 [지도](../client/map.md#zones) 페이지에 있습니다. 서버 하나에 구역은 최대 100개입니다. 던전이나 투기장 전투 중인 플레이어에게는 적용되지 않습니다.

몇 가지 아이디어:

- **안전한 스폰 지점**: 아무도 건축할 수 없고 PvP는 금지.
- **투기장**: 여기서만 PvP 허용.
- **초보자를 위한 곳**: 레벨 20까지만.
- **닫힌 이벤트 장소**: 구역을 끌 때까지 닫혀 있음.

??? note "Zones.json 파일"
    파일을 바꾸면 PalDefender가 몇 초 안에 다시 읽습니다. 좌표는 게임 지도의 좌표입니다. 모서리가 있는 영역은 `Center`와 `Radius` 대신 `"Corners": [[x, y], [x, y], [x, y]]`를 씁니다.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp`는 `AsServer`, `Forbidden` 또는 `OnlyHere`입니다.
    - `Penalty`는 `Damage`(`EverySeconds`마다 체력의 `Percent`를 깎음), `SendOut`(밖으로 순간이동) 또는 `Warn`입니다. `GraceSeconds`가 지나면 시작됩니다.

## 플레이어 규칙 {#player-rules}

![무기에 관한 규칙](../../assets/client/player-rules.png)

규칙 하나는 다음 중 하나를 금지합니다:

| 내용 | 알아 두면 좋은 점 |
| --- | --- |
| 건축물 | 플레이어가 전에 지은 것은 남습니다. |
| 기술 배우기 | 원하면 플레이어가 전에 배운 기술도 없앱니다. 규칙이 없어져도 돌려받지 못합니다. |
| 무기로 싸우기 | 무기를 쏠 수는 있지만 피해를 주지 못합니다. |
| 팰 도축 | |
| 자신의 이름 변경 | |
| 팰 이름 변경 | |

처음 세 가지는 목록에서 대상을 고르거나 전부 금지합니다. 기술과 이름을 제외하면 규칙을 일부 구역에만 적용할 수 있습니다. 특정 역할을 예외로 둘 수도 있습니다. 일부 플레이어에게만 더 많은 것을 허용하고 싶다면 권한이 하나도 없는 역할을 만드세요.

??? note "PlayerRules.json 파일"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids`는 `Build`, `Learn`, `Attack`, `Butcher`, `Rename` 또는 `RenamePals`입니다.
    - `Things`는 ID이며, `*`는 어떤 글자든 뜻합니다. 무기는 등급마다 ID가 다릅니다.
    - `Zones`는 구역의 번호입니다. 비어 있으면 모든 곳을 뜻합니다.
    - `"AlsoLearned": true`는 플레이어가 전에 배운 기술도 없앱니다. 이런 규칙에는 대상 기술을 지정해야 합니다.

## 규칙과 관리자 {#bypass}

규칙은 관리자에게도 적용됩니다. `Zones.Bypass`나 `Rules.Bypass`가 있는 관리자는 채팅의 `/bypass`로 자신에게 적용되는 규칙을 끄고, 같은 방법으로 다시 켤 수 있습니다. 접속할 때마다 규칙은 다시 적용됩니다.
