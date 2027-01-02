# Zainstaluj PalDefender

Potrzebujesz dedykowanego serwera Palworld w systemie Windows lub 64-bitowym Linux. Jeśli dopiero go szukasz, zobacz naszego [partnera](../partnerships.md).

!!! warning "Wersja 2 jest w fazie beta"
    Może jeszcze zawierać błędy. Najpierw wypróbuj ją na kopii swojego serwera i napisz nam, co nie działa. Wersja stabilna to 1.10.2 i ma [własną wiki](https://zvendson.github.io/PalDefender/).

Pobierz najnowszą betę wersji 2 z [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).

## Windows {#windows}

1. Zatrzymaj serwer.
2. Rozpakuj `PalDefender_Windows.zip`. Zawiera `PalDefender.dll` i `d3d9.dll`.
3. Umieść oba pliki w `Pal/Binaries/Win64`, obok `PalServer-Win64-Shipping.exe`.
4. Uruchom serwer jak zawsze.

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

Do Discord i sygnału aktywności potrzebujesz `libcurl4` (`sudo apt install libcurl4` w Debian i Ubuntu). Bez tego cała reszta nadal działa. Serwery ARM nie są obsługiwane.

1. Zatrzymaj serwer.
2. Rozpakuj `PalDefender_Linux.zip` i umieść `PalDefender.so` w `Pal/Binaries/Linux`.
3. Upewnij się, że użytkownik, który uruchamia serwer, może zapisywać w tym folderze.
4. Uruchom serwer tak, aby PalDefender wczytał się jako pierwszy. Ścieżka musi być pełna:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Jeśli używasz systemd, dodaj to do sekcji `[Service]` jednostki:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Jeśli serwer uruchamia skrypt powłoki, użyj w nim `exec`. Tylko wtedy `docker stop` dociera do serwera, a PalDefender zapisuje świat, zanim serwer się zakończy.

## Serwer Windows w systemie Linux {#windows-server-on-linux}

Wersja dla Windows działa też przez Wine lub Proton. Wykonaj kroki dla Windows. Konfiguracja Wine lub Proton należy do ciebie.

## Czy działa? {#is-it-running}

Konsola informuje o tym przy starcie serwera:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` oznacza najczęściej, że nie udało się utworzyć folderu. Sprawdź, czy serwer może zapisywać obok pliku. Domyślnie serwer się wtedy zatrzymuje, aby nigdy nie działał bez ochrony.

## Aktualizacja {#update}

1. Przeczytaj informacje o nowej wersji. Jeśli przechodzisz z wersji 1, przeczytaj [tę stronę](upgrade.md).
2. Zatrzymaj serwer i zrób kopię folderu `PalDefender`.
3. Zamień pliki na nowe i uruchom serwer.

Aktualizacja nigdy nie zmienia twoich ustawień. Nowe ustawienia są dodawane z wartością domyślną.

## Usuń {#remove}

Zatrzymaj serwer i usuń `PalDefender.dll` oraz `d3d9.dll` albo usuń wpis `LD_PRELOAD`. Folder `PalDefender` zawiera twoje ustawienia, bany i historię. Usuń go tylko wtedy, gdy już ich nie potrzebujesz.
