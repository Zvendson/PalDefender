# Установка PalDefender

Нужен выделенный сервер Palworld на Windows или 64-битном Linux. Если вы ещё ищете сервер, посмотрите на нашего [партнёра](../partnerships.md).

!!! warning "Версия 2 — это бета"
    В ней ещё могут быть ошибки. Сначала попробуйте её на копии своего сервера и расскажите нам, что не работает. Стабильная версия — 1.10.2, и у неё есть [своя вики](https://zvendson.github.io/PalDefender/).

Скачайте последнюю бету версии 2 на [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).

## Windows {#windows}

1. Остановите сервер.
2. Распакуйте `PalDefender_Windows.zip`. Внутри `PalDefender.dll` и `d3d9.dll`.
3. Положите оба файла в `Pal/Binaries/Win64`, рядом с `PalServer-Win64-Shipping.exe`.
4. Запустите сервер как обычно.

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

Для Discord и сигнала о работе сервера нужен `libcurl4` (`sudo apt install libcurl4` в Debian и Ubuntu). Без него всё остальное работает. Серверы на ARM не поддерживаются.

1. Остановите сервер.
2. Распакуйте `PalDefender_Linux.zip` и положите `PalDefender.so` в `Pal/Binaries/Linux`.
3. Убедитесь, что пользователь, от имени которого работает сервер, может записывать в эту папку.
4. Запустите сервер так, чтобы PalDefender загружался первым. Путь должен быть полным:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

С systemd добавьте это в раздел `[Service]` юнита:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Если сервер запускает shell-скрипт, запускайте его через `exec`. Только тогда `docker stop` доходит до сервера, и PalDefender сохраняет мир перед завершением.

## Сервер для Windows на Linux {#windows-server-on-linux}

Версия для Windows работает и через Wine или Proton. Следуйте шагам для Windows. Настроить Wine или Proton нужно самостоятельно.

## Работает ли он? {#is-it-running}

Консоль сообщает об этом при запуске сервера:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` чаще всего значит, что он не смог создать свою папку. Проверьте, может ли сервер записывать рядом с файлом. По умолчанию сервер в этом случае останавливается, чтобы никогда не работать без защиты.

## Обновление {#update}

1. Прочитайте заметки к новой версии. Для перехода с версии 1 прочитайте [эту страницу](upgrade.md).
2. Остановите сервер и сделайте копию папки `PalDefender`.
3. Замените файлы новыми и запустите сервер.

Обновление никогда не меняет заданные вами настройки. Новые настройки добавляются со значением по умолчанию.

## Убрать {#remove}

Остановите сервер и удалите `PalDefender.dll` и `d3d9.dll` или уберите `LD_PRELOAD`. В папке `PalDefender` лежат ваши настройки, баны и история. Удаляйте её, только если они вам больше не нужны.
