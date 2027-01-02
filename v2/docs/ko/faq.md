# FAQ

## 일반 {#general}

??? question "플레이어도 무언가를 설치해야 하나요?"
    아니요. PalDefender는 서버에서 실행됩니다. 플레이어는 Steam, Xbox, PlayStation, Mac에서 평소처럼 접속합니다. 창을 쓰려는 관리자만 클라이언트를 설치합니다.

??? question "버전 1.10.2와 버전 2 중 무엇을 써야 하나요?"
    서버가 안정적으로 돌아가야 한다면 1.10.2를 쓰세요. 관리자 창, 역할, 이벤트가 필요하고 버그를 감수할 수 있다면 버전 2를 쓰세요.

??? question "비용이 드나요?"
    무료입니다. 마음에 드신다면 [Ko-fi](https://ko-fi.com/T6T014OZZB)에서 후원하실 수 있습니다.

??? question "크로스플레이에서도 작동하나요?"
    네. PalDefender는 모든 플랫폼의 플레이어를 똑같이 대합니다. 다른 점은 하나뿐입니다. 계정에 역할을 부여하는 것은 Steam 플레이어만 가능합니다. 다른 사람은 일회용 비밀번호나 본인만의 비밀번호를 사용합니다.

??? question "싱글 플레이나 게임에서 직접 호스트할 때도 작동하나요?"
    아니요. 전용 서버가 필요합니다.

??? question "서버가 느려지나요?"
    느껴지지 않을 정도입니다. 기록과 파일은 게임과 별도로 쓰기 때문에 서버가 디스크를 기다리지 않습니다. `logAllDamage` 같은 상세 로그만 많은 양을 씁니다.

??? question "UE4SS나 다른 모드와 함께 쓸 수 있나요?"
    네, Windows에서 PalDefender는 UE4SS와 함께 작동합니다. 문제가 생기면 먼저 PalDefender만으로 서버를 실행한 다음 모드를 하나씩 추가해 보세요.

??? question "PalDefender가 데이터를 수집하나요?"
    서버가 실행 중이라는 사실과 버전, 플레이어 수를 저희에게 알립니다. 이름, ID, IP 주소, 채팅은 절대 보내지 않습니다. [보내는 내용](server/index.md#privacy)을 참고하세요.

## 설치 {#installing}

??? question "실행되고 있는지 어떻게 아나요?"
    콘솔에 `PalDefender Anti Cheat v2.0.0 loaded!`가 표시되고, 서버 프로그램 옆에 `PalDefender` 폴더가 생깁니다.

??? question "PalDefender 폴더가 없습니다."
    Windows에서는 `PalDefender.dll`과 `d3d9.dll` 두 파일이 모두 `Pal/Binaries/Win64`에 있는지, 백신이 옮기지 않았는지 확인하세요. Linux에서는 `LD_PRELOAD`의 전체 경로가 맞는지, 서버가 `Pal/Binaries/Linux`에 쓸 수 있는지 확인하세요.

??? question "서버가 시작할 때 크래시됩니다."
    1. 다른 모드를 모두 빼고 다시 시도하세요.
    2. PalDefender가 최신 버전이고 게임 버전에 맞는지 확인하세요.
    3. Windows에서는 [Visual C++ 재배포 가능 패키지](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)를 설치하세요.
    4. `PalDefender` 폴더의 이름을 바꾸고 다시 시작하세요. 이제 작동한다면 파일 중 하나가 원인입니다.
    5. `PalDefender/Crashes`의 `Report.txt`를 첨부해 [Discord](https://discord.gg/bdTxPbwSEW)에서 물어보세요.

??? question "Palworld가 업데이트되었습니다. 어떻게 하나요?"
    서버를 업데이트하기 전에 PalDefender의 새 버전이 있는지 확인하세요. 이전 버전은 새 게임에서 시작되지 않을 수 있습니다. 그러면 서버는 기본적으로 보호 없이 실행되지 않고 종료됩니다. 클라이언트도 새 버전이 필요합니다.

??? question "호스팅 업체에서 DLL 파일을 올리지 못하게 합니다."
    업체 고객 지원에 모드를 허용하는지 물어보세요. 저희 [파트너](partnerships.md)에서는 서버의 모든 파일에 접근할 수 있습니다.

## 관리자와 역할 {#admins}

??? question "소유자의 첫 비밀번호를 잃어버렸습니다."
    서버에 소유자가 없는 동안에는 시작할 때마다 새 비밀번호가 만들어집니다. 콘솔, 로그 또는 `PalDefender/AdminClientOwnerPassword.txt`를 확인하세요.

??? question "다른 사람이 소유자가 되었거나, 제 키를 잃어버렸습니다."
    서버를 중지하고 `PalDefender/AdminClient.json`의 `Admins`에서 잘못되었거나 오래된 소유자를 삭제한 뒤 다시 시작하세요. 소유자가 없으면 서버가 새 일회용 비밀번호를 만듭니다.

??? question "화이트리스트 때문에 관리자 명령어가 거부됩니다."
    게임의 관리자 비밀번호는 `adminIPs`에 있는 주소에서만 작동합니다. `Config.json`에 내 주소를 추가하고 RCON으로 `/reloadcfg`를 보내거나 서버를 다시 시작하세요. `useAdminWhitelist`를 끌 수도 있지만, 그러면 비밀번호를 알게 된 사람은 누구나 관리자가 됩니다. 자신에게 [역할](server/roles.md)을 주는 편이 낫습니다.

??? question "클라이언트가 없는 관리자도 명령어를 쓸 수 있나요?"
    네. 역할이 있으면 채팅에 명령어를 입력합니다. 역할이 비밀번호를 요구하면 `/login`으로 로그인합니다.

??? question "왜 명령어가 제 역할에 허용되지 않는다고 나오나요?"
    명령어마다 권한이 필요합니다. 어떤 권한인지는 [명령어 목록](server/commands.md)에 있으며, 소유자가 내 역할에서 그 권한을 체크할 수 있습니다.

??? question "플레이어에게 어떤 ID를 쓰나요?"
    `steam_76561190000000000` 같은 UserId입니다. `/iwantplayerlist`를 쓰면 게임의 플레이어 목록에 ID가 표시됩니다. 창에서는 이름만 클릭하면 됩니다.

## 부정행위와 차단 {#cheats}

??? question "실수로 누군가를 차단했습니다."
    *차단 목록* 페이지에서 해제하거나 `/unban <player>`를 입력하세요. IP 차단은 `/unbanip <address>`로 해제합니다.

??? question "저 자신을 차단했습니다."
    RCON으로 해제하거나, 서버를 중지하고 `PalDefender/Banlist.json`에서 내 항목을 삭제하세요.

??? question "정직한 플레이어가 추방되었습니다."
    랙이나 모드도 부정행위처럼 보일 수 있습니다. 무엇이 감지되었는지 확인하고, 그 검사를 끄거나 느슨하게 조정하세요. [이유 없이 추방되었나요?](server/moderation.md#false)를 참고하세요. 저희에게도 알려 주세요.

??? question "아무도 처벌하지 않고 지켜보기만 하려면 어떻게 하나요?"
    `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters`, `shouldIPBanCheaters`를 끄세요. 그래도 PalDefender는 치트를 막고 로그에 기록합니다.

??? question "어떻게 시험해 보나요?"
    `/imcheater`를 입력하세요. 서버가 부정행위자를 어떻게 처리하는지 보여 줍니다. 관리자에게는 내용만 알려 줍니다.

??? question "관리자도 적발되나요?"
    치트는 막지만, 검사 때문에 관리자가 추방되거나 차단되는 일은 없습니다. 다른 관리자에게는 알립니다. 역할에 특정 치트만 허용할 수도 있습니다. [관리자의 치트](server/roles.md#cheats)를 참고하세요.

## 월드 {#world}

??? question "거점이 파괴되었습니다. 되찾을 수 있나요?"
    관리자가 파괴했다면 [클릭 한 번](server/bases.md#put-back)으로 됩니다. 습격이나 플레이어 자신이 파괴했다면 누군가 미리 저장해 두었을 때만 됩니다. 그렇지 않으면 월드 백업이 필요합니다.

??? question "거점을 옮길 수 있나요?"
    네. 거점을 저장하고, 새 위치에 [복사본](server/bases.md#copy)을 설치한 다음 이전 거점을 파괴하세요. 팰은 복사본에 따라오지 않습니다.

??? question "기술이나 무기를 금지하려면 어떻게 하나요?"
    [플레이어 규칙](server/zones-and-rules.md#player-rules)을 사용하세요.

??? question "왜 제 이벤트가 실행되지 않나요?"
    *이벤트* 페이지의 목록을 보세요. 다음 실행 시각과 마지막 실행 결과가 나옵니다. 접속자가 너무 적었거나 이벤트가 이미 끝난 경우가 많습니다. *지금 실행*으로 시험해 볼 수 있습니다.

??? question "이벤트 시간이 맞지 않습니다."
    창에서는 내 PC의 시간으로 입력합니다. `Events.json` 파일의 매일 시각은 서버 시계를 따르며, 서버 시계는 대개 UTC입니다.

??? question "템플릿이나 소환이 작동하지 않습니다."
    파일은 올바른 JSON이어야 하고, 맞는 폴더에 있어야 하며, ID가 정확해야 합니다. 무엇이 잘못되었는지는 로그에 나옵니다. [템플릿](server/pal-templates.md#help)과 [소환](server/summons.md#check)을 참고하세요.

## 관리자 창 {#client}

??? question "단축키가 작동하지 않습니다. 왜 그런가요?"
    창은 PalDefender를 실행하고 관리자 클라이언트를 켠 서버에서, 내가 그곳의 관리자이거나 서버가 비밀번호를 받을 때만 열립니다. 다른 곳에서는 그 키가 게임의 원래 기능을 합니다. [로그인](client/sign-in.md#no-window)을 참고하세요.

??? question "매번 비밀번호를 입력해야 하나요?"
    아니요. 클라이언트가 이 PC에 자체 키를 만들고 서버가 이를 기억합니다. 이후에는 접속하면 바로 로그인됩니다.

??? question "Steam 게임과 Xbox 앱 게임을 둘 다 사용합니다."
    클라이언트는 두 계정 모두에서 작동합니다. 서버 입장에서는 두 계정이므로 각자 키가 있고 각자 초대가 필요합니다.

??? question "다른 플레이어가 제가 사용하는 걸 볼 수 있나요?"
    창은 당신의 PC에만 그려집니다. 창에서 한 작업은 서버가 처리하며, PalDefender가 기록에 남겨 다른 관리자가 볼 수 있습니다.

??? question "게임이 업데이트된 후 창이 사라졌습니다."
    클라이언트는 알고 있는 게임 버전에서만 시작합니다. 최신 버전을 받으세요. 게임 옆의 PalDefenderClient.log에 지원하는 버전이 적혀 있습니다.

??? question "컨트롤러로 사용할 수 있나요?"
    네, [컨트롤러](client/settings.md#controller)를 참고하세요.

??? question "PlayStation이나 Xbox 콘솔용 창도 있나요?"
    아니요, 콘솔에서는 모드를 실행할 수 없습니다. 콘솔을 쓰는 관리자는 채팅에서 명령어를 사용합니다.

??? question "설정은 어디에 있나요?"
    PalDefenderClient.dll 옆의 PalDefenderClient.json에 있습니다. 처음부터 다시 하려면 그 파일을 삭제하세요.

## 프로그램 {#programs}

??? question "REST API가 401 또는 403으로 응답합니다."
    `401`: 알 수 없는 토큰입니다. `Authorization: Bearer <token>` 줄을 확인하고, 파일 이름이 `TokenExample.json`이 아닌지 확인하세요. `403`: 토큰에 권한이 없습니다. 필요한 권한은 응답에 나옵니다.

??? question "버전 2.0부터 제 프로그램이 작동하지 않습니다."
    주소가 바뀌었습니다. [버전 1에서 옮겨 오기](api/moving.md)를 참고하세요.

??? question "RCON에서 글자가 깨져서 도착합니다."
    명령어를 Base64로 보내거나([RCON](server/rcon.md#base64) 참고), [REST API](api/index.md)를 사용하세요.

??? question "Discord에 아무것도 오지 않습니다."
    웹훅 주소가 맞는지, 필요한 알림이 켜져 있는지 확인하세요. [Discord](server/logs-and-discord.md#discord)를 참고하세요. Discord가 메시지를 거부한 이유는 로그에 나옵니다.

## 도움말 {#help}

??? question "어디서 도움을 받나요?"
    저희 [Discord](https://discord.gg/bdTxPbwSEW)에서 받을 수 있습니다. PalDefender와 게임의 버전, 무엇을 했고 어떤 일이 일어났는지 알려 주시고, `PalDefender/Logs`의 최신 파일을 첨부해 주세요.

??? question "오류나 새로운 치트는 어디에 신고하나요?"
    [GitHub](https://github.com/Zvendson/PalDefender/issues)에 신고하세요. 다른 사람이 악용할 수 있는 내용이라면 대신 Discord에서 운영자에게 비공개로 알려 주세요.
