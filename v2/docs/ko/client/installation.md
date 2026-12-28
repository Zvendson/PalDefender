# 클라이언트 설치

클라이언트는 내 게임에 넣는 파일 두 개입니다. 서버에는 PalDefender 2.0이 필요합니다.

1. [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases)에서 `PalDefenderClient.zip`을 다운로드하세요.
2. 게임을 종료하세요.
3. `d3d9.dll`과 `PalDefenderClient.dll`을 게임 폴더에 넣으세요:

| 게임 | 폴더 |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, `Palworld-Win64-Shipping.exe` 옆 |
| Xbox 앱 | `Pal/Binaries/WinGDK`, `Palworld-WinGDK-Shipping.exe` 옆 |

4. 게임을 시작하세요. 환영 창이 나타납니다.

![환영 창](../../assets/client/welcome.png)

!!! tip "폴더 찾기"
    **Steam**: Palworld를 마우스 오른쪽 버튼으로 클릭하고 ‘관리’에서 ‘로컬 파일 보기’를 선택하세요. **Xbox 앱**: 게임 옆의 점 세 개를 누르고 ‘관리’, ‘파일’, ‘찾아보기’를 차례로 선택하세요.

!!! warning "이름이 같은 서로 다른 두 파일"
    서버에도 `d3d9.dll`이 있지만 다른 파일입니다. 게임에는 `PalDefenderClient.zip`의 파일을, 서버에는 `PalDefender_Windows.zip`의 파일을 쓰세요.

## 초기 설정 {#setup}

환영 창에서 단축키, 컨트롤러, 언어, 모양을 고릅니다. 모두 나중에 *설정*에서 바꿀 수 있습니다.

![단축키, 컨트롤러, 모양 고르기](../../assets/client/welcome-setup.png)

## Xbox 앱판 게임에서 {#xbox}

같은 파일 두 개가 그대로 작동합니다. 서버에서는 Steam판과 Xbox판이 서로 다른 계정이므로 각각 초대가 필요합니다.

![Xbox 앱판 게임에서 연 창](../../assets/client/xbox.png)

## 게임 업데이트 후 {#update}

클라이언트는 정해진 게임 버전에서만 작동합니다. 새 게임 버전에서는 새 클라이언트가 나올 때까지 꺼져 있으며, 게임 옆의 `PalDefenderClient.log`에 그 내용이 나옵니다. 게임 자체는 평소처럼 실행됩니다. 새 버전을 다운로드해 두 파일을 모두 바꾸세요.

## 제거 {#remove}

`d3d9.dll`과 `PalDefenderClient.dll`을 삭제하세요. 설정은 같은 폴더의 `PalDefenderClient.json`에 있습니다.
