# RCON

PalDefender는 게임의 RCON에 자체 [명령어](commands.md)를 추가합니다. 어떤 RCON 프로그램이든 쓸 수 있습니다.

## 켜기 {#turn-it-on}

RCON은 Palworld 자체의 기능입니다. `PalWorldSettings.ini`에서 `RCONEnabled=True`로 설정하고 `AdminPassword`를 정한 다음 서버를 다시 시작하세요. `RCONPort`를 바꾸지 않으면 포트는 `25575`입니다.

!!! danger "RCON 포트를 절대 인터넷에 열지 마세요"
    RCON은 암호화되지 않으며, 비밀번호를 아는 사람은 무엇이든 할 수 있습니다. 서버 컴퓨터에서 직접, 홈 네트워크 안에서, 또는 VPN을 통해 사용하세요.

## 사용하기 {#use-it}

- 명령어를 슬래시 없이 보내세요: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds`는 모든 명령어와 각 명령어에 필요한 단어 수를 표시합니다.
- 모든 명령어는 정확히 하나의 응답을 보냅니다. `version`을 비롯한 몇몇 명령어는 JSON으로 응답합니다.
- RCON은 무엇이든 할 수 있습니다. 역할은 채팅, 창, REST API에서만 적용됩니다.

## 깨져서 도착하는 글자 {#base64}

일부 RCON 프로그램은 `ä`, `я`, `漢` 같은 글자를 깨뜨립니다. 그런 명령어는 Base64로 보내세요. PalDefender가 자동으로 알아보고 Base64로 응답합니다. 일반 명령어도 그대로 함께 쓸 수 있습니다.

`RCONbase64`는 거의 필요하지 않습니다. 명령어가 아닌 아주 짧은 글을 Base64로 보내는 프로그램을 위한 것입니다.

## 더 나은 방법: REST API {#better-the-rest-api}

직접 만든 도구에는 [REST API](../api/index.md)가 더 좋습니다. 프로그램마다 토큰을 따로 쓰고, 권한이 있으며, 프로그램이 읽기 쉬운 형식으로 응답합니다.
