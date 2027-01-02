# PalDefender 설치

Windows 또는 64비트 Linux에서 실행되는 Palworld 전용 서버가 필요합니다. 아직 서버를 찾고 있다면 저희 [파트너](../partnerships.md)를 확인해 보세요.

!!! warning "버전 2는 베타입니다"
    아직 버그가 있을 수 있습니다. 먼저 서버 사본에서 사용해 보고, 작동하지 않는 부분을 알려 주세요. 안정 버전은 1.10.2이며 [별도의 위키](https://zvendson.github.io/PalDefender/)가 있습니다.

[GitHub Releases](https://github.com/Zvendson/PalDefender/releases)에서 버전 2의 최신 베타를 다운로드하세요.

## Windows {#windows}

1. 서버를 중지하세요.
2. `PalDefender_Windows.zip`의 압축을 푸세요. `PalDefender.dll`과 `d3d9.dll`이 들어 있습니다.
3. 두 파일을 `Pal/Binaries/Win64`에, `PalServer-Win64-Shipping.exe` 옆에 넣으세요.
4. 평소처럼 서버를 시작하세요.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Discord와 서버 상태 전송에는 `libcurl4`가 필요합니다(Debian과 Ubuntu에서는 `sudo apt install libcurl4`). 없어도 나머지는 모두 작동합니다. ARM 서버는 지원하지 않습니다.

1. 서버를 중지하세요.
2. `PalDefender_Linux.zip`의 압축을 풀고 `PalDefender.so`를 `Pal/Binaries/Linux`에 넣으세요.
3. 서버를 실행하는 사용자가 그 폴더에 쓸 수 있는지 확인하세요.
4. PalDefender를 먼저 불러오도록 해서 서버를 시작하세요. 경로는 전체 경로여야 합니다:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

systemd를 쓴다면 유닛의 `[Service]` 부분에 다음을 추가하세요:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    셸 스크립트로 서버를 시작한다면 `exec`를 쓰세요. 그래야 `docker stop`이 서버에 전달되고, 서버가 끝나기 전에 PalDefender가 월드를 저장합니다.

## Linux에서 실행하는 Windows 서버 {#windows-server-on-linux}

Windows 버전은 Wine이나 Proton에서도 실행됩니다. Windows용 단계를 따르세요. Wine이나 Proton 설정은 직접 하셔야 합니다.

## 실행되고 있나요? {#is-it-running}

서버가 시작할 때 콘솔에 다음과 같이 나옵니다:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.`는 대부분 폴더를 만들지 못했다는 뜻입니다. 서버가 파일 옆에 쓸 수 있는지 확인하세요. 보호 없이 실행되는 일이 없도록, 이때 서버는 기본적으로 종료됩니다.

## 업데이트 {#update}

1. 새 버전의 변경 사항을 읽으세요. 버전 1에서 올라온다면 [이 페이지](upgrade.md)를 읽으세요.
2. 서버를 중지하고 `PalDefender` 폴더를 복사해 두세요.
3. 파일을 새 파일로 바꾸고 서버를 시작하세요.

업데이트는 직접 정한 설정을 절대 바꾸지 않습니다. 새 설정은 기본값으로 추가됩니다.

## 제거 {#remove}

서버를 중지하고 `PalDefender.dll`과 `d3d9.dll`을 삭제하거나 `LD_PRELOAD`를 다시 빼세요. `PalDefender` 폴더에는 설정, 차단 목록, 기록이 들어 있습니다. 더 이상 필요하지 않을 때만 삭제하세요.
