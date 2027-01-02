# FAQ

## Ogólne {#general}

??? question "Czy moi gracze muszą coś instalować?"
    Nie. PalDefender działa na serwerze. Gracze dołączają jak zawsze, na Steam, Xbox, PlayStation i Mac. Klienta instalują tylko admini, którzy chcą mieć okno.

??? question "Wersja 1.10.2 czy wersja 2?"
    Wybierz 1.10.2, jeśli twój serwer ma po prostu działać. Wybierz wersję 2, jeśli chcesz mieć okno admina, role lub wydarzenia i nie przeszkadzają ci błędy.

??? question "Ile to kosztuje?"
    Nic. Jeśli ci się podoba, możesz nas wesprzeć na [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "Czy działa z crossplayem?"
    Tak. PalDefender traktuje graczy ze wszystkich platform tak samo. Jedyna różnica: rolę można nadać kontu tylko w przypadku graczy Steam. Wszyscy inni używają hasła jednorazowego albo własnego hasła.

??? question "Czy działa w grze jednoosobowej albo gdy hostuję z poziomu gry?"
    Nie. Potrzebuje serwera dedykowanego.

??? question "Czy spowalnia serwer?"
    Nie powinno się tego zauważyć. Historia i pliki są zapisywane obok gry, więc serwer nie czeka na dysk. Tylko szczegółowe logi, takie jak `logAllDamage`, zapisują dużo.

??? question "Czy działa z UE4SS i innymi modami?"
    Tak, w systemie Windows PalDefender działa obok UE4SS. Jeśli coś się psuje, uruchom serwer najpierw z samym PalDefender, a potem dodawaj mody jeden po drugim.

??? question "Czy PalDefender zbiera dane?"
    Informuje nas, że serwer działa, wraz z wersjami i liczbą graczy. Nigdy nie wysyła nazw, id, adresów IP ani czatu. Zobacz, [co wysyła](server/index.md#privacy).

## Instalacja {#installing}

??? question "Skąd mam wiedzieć, że działa?"
    Konsola pokazuje `PalDefender Anti Cheat v2.0.0 loaded!`, a obok programu serwera jest folder `PalDefender`.

??? question "Nie ma folderu PalDefender."
    W systemie Windows sprawdź, czy oba pliki, `PalDefender.dll` i `d3d9.dll`, są w `Pal/Binaries/Win64` i czy nie przeniósł ich program antywirusowy. W systemie Linux sprawdź pełną ścieżkę w `LD_PRELOAD` i to, czy serwer może zapisywać w `Pal/Binaries/Linux`.

??? question "Serwer ulega awarii przy starcie."
    1. Usuń wszystkie inne mody i spróbuj ponownie.
    2. Sprawdź, czy PalDefender jest w najnowszej wersji i pasuje do wersji gry.
    3. W systemie Windows zainstaluj [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Zmień nazwę folderu `PalDefender` i uruchom serwer ponownie. Jeśli teraz działa, przyczyną był jeden z twoich plików.
    5. Zapytaj na [Discord](https://discord.gg/bdTxPbwSEW) i dołącz `Report.txt` z `PalDefender/Crashes`.

??? question "Palworld dostał aktualizację. Co teraz?"
    Zanim zaktualizujesz serwer, poszukaj nowej wersji PalDefender. Stara wersja może nie uruchomić się z nową grą, a wtedy serwer domyślnie się zatrzymuje, zamiast działać bez ochrony. Klient też potrzebuje nowej wersji.

??? question "Mój hosting nie pozwala mi wgrywać plików DLL."
    Zapytaj obsługę, czy dopuszcza mody. U naszego [partnera](partnerships.md) masz dostęp do wszystkich plików swojego serwera.

## Admini i role {#admins}

??? question "Nie mam już pierwszego hasła właściciela."
    Dopóki serwer nie ma właściciela, każdy start tworzy nowe. Zajrzyj do konsoli, do logu albo do `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Ktoś inny został właścicielem albo nie mam już swojego klucza."
    Zatrzymaj serwer, usuń niewłaściwego lub starego właściciela w `Admins` w pliku `PalDefender/AdminClient.json` i uruchom serwer. Bez właściciela serwer tworzy nowe hasło jednorazowe.

??? question "Moje komendy admina są odrzucane z powodu białej listy."
    Hasło admina z gry działa tylko z adresów w `adminIPs`. Dodaj swój w `Config.json` i wpisz `/reloadcfg` przez RCON albo uruchom serwer ponownie. Możesz też wyłączyć `useAdminWhitelist`, ale wtedy każdy, kto pozna hasło, jest adminem. Lepiej nadaj sobie [rolę](server/roles.md).

??? question "Czy admin bez klienta może używać komend?"
    Tak. Mając rolę, wpisuje komendy na czacie. Jeśli rola wymaga hasła, loguje się przez `/login`.

??? question "Dlaczego komenda mówi, że moja rola na to nie pozwala?"
    Każda komenda wymaga uprawnienia. [Lista komend](server/commands.md) mówi jakiego, a właściciel może je zaznaczyć w twojej roli.

??? question "Jakiego id używać dla gracza?"
    UserId, na przykład `steam_76561190000000000`. `/iwantplayerlist` pokazuje id na liście graczy w grze. W oknie wystarczy kliknąć nazwę.

## Oszustwa i bany {#cheats}

??? question "Ktoś dostał ode mnie bana przez pomyłkę."
    Zdejmij go na stronie *Bany* albo wpisz `/unban <player>`. W przypadku bana na IP wpisz `/unbanip <address>`.

??? question "Mam bana od samego siebie."
    Zdejmij go przez RCON albo zatrzymaj serwer i usuń swój wpis w `PalDefender/Banlist.json`.

??? question "Uczciwy gracz został wyrzucony."
    Lagi i mody mogą wyglądać jak oszustwo. Sprawdź, co zostało zauważone, i wyłącz tę kontrolę albo ją poluzuj, zobacz [wyrzucenie bez powodu](server/moderation.md#false). Daj nam o tym znać.

??? question "Jak tylko obserwować, nikogo nie karząc?"
    Wyłącz `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` i `shouldIPBanCheaters`. PalDefender nadal blokuje oszustwa i zapisuje je w logu.

??? question "Jak to wypróbować?"
    Wpisz `/imcheater`. Zobaczysz, co twój serwer robi z oszustem. Jako admin dostajesz tylko informację o tym.

??? question "Czy admini też są wykrywani?"
    Oszustwo zostaje zatrzymane, ale kontrole nigdy nie wyrzucają ani nie banują adminów. Inni admini dostają informację. Roli można zezwolić na pojedyncze oszustwa, zobacz [oszustwa adminów](server/roles.md#cheats).

## Świat {#world}

??? question "Baza została zniszczona. Czy mogę ją odzyskać?"
    Jeśli zniszczył ją admin: tak, [jednym kliknięciem](server/bases.md#put-back). Jeśli zrobił to najazd albo sami gracze: tylko wtedy, gdy ktoś ją wcześniej zachował. W innym razie potrzebujesz kopii zapasowej świata.

??? question "Czy mogę przenieść bazę?"
    Tak. Zachowaj ją, postaw [kopię](server/bases.md#copy) w nowym miejscu i zniszcz starą. Pale nie przechodzą razem z kopią.

??? question "Jak zabronić technologii lub broni?"
    Za pomocą [zasady dla graczy](server/zones-and-rules.md#player-rules).

??? question "Dlaczego moje wydarzenie się nie uruchamia?"
    Spójrz na listę na stronie *Wydarzenia*: mówi, kiedy będzie następne uruchomienie i co wynikło z ostatniego. Często online jest za mało graczy albo wydarzenie już się skończyło. *Uruchom teraz* pozwala je wypróbować.

??? question "Godzina mojego wydarzenia się nie zgadza."
    W oknie wpisujesz czas własnego komputera. W pliku `Events.json` codzienna godzina jest według zegara serwera, a to często UTC.

??? question "Mój szablon lub przywołanie nie działa."
    Plik musi być poprawnym JSON i leżeć we właściwym folderze, a id muszą się dokładnie zgadzać. Log mówi, co jest nie tak. Zobacz [szablony](server/pal-templates.md#help) i [przywołania](server/summons.md#check).

## Okno {#client}

??? question "Skrót klawiszowy nie działa. Dlaczego?"
    Okno otwiera się na serwerach, na których działa PalDefender z włączonym klientem admina, i tylko wtedy, gdy masz tam rolę admina albo serwer przyjmuje hasło. Wszędzie indziej klawisz należy do gry. Zobacz [logowanie](client/sign-in.md#no-window).

??? question "Czy za każdym razem wpisuję hasło?"
    Nie. Klient tworzy własny klucz na tym PC, a serwer go zapamiętuje. Potem logujesz się przy dołączaniu.

??? question "Gram w wersję ze Steam i z aplikacji Xbox."
    Klient działa na obu. Dla serwera są to dwa konta, więc każde ma własny klucz i wymaga własnego zaproszenia.

??? question "Czy gracze widzą, że go używam?"
    Okno rysuje się tylko na twoim PC. To, co nim robisz, wykonuje serwer, a PalDefender zapisuje to w historii, gdzie inni admini mogą to czytać.

??? question "Gra się zaktualizowała i okno zniknęło."
    Klient uruchamia się tylko w znanych mu wersjach gry. Pobierz najnowszą wersję; PalDefenderClient.log obok gry podaje, które wersje zna.

??? question "Czy mogę używać kontrolera?"
    Tak, zobacz [kontroler](client/settings.md#controller).

??? question "Czy jest okno na konsole PlayStation lub Xbox?"
    Nie, na konsolach nie działają mody. Admini używają tam komend na czacie.

??? question "Gdzie są moje ustawienia?"
    W PalDefenderClient.json, obok PalDefenderClient.dll. Usuń ten plik, aby zacząć od nowa.

## Programy {#programs}

??? question "REST API odpowiada 401 lub 403."
    `401`: token jest nieznany. Sprawdź wiersz `Authorization: Bearer <token>` i to, czy plik nie nazywa się `TokenExample.json`. `403`: token nie ma uprawnienia, a odpowiedź podaje, którego potrzebuje.

??? question "Mój program przestał działać z wersją 2.0."
    Adresy się zmieniły. Zobacz [przejście z wersji 1](api/moving.md).

??? question "Litery przychodzą przez RCON uszkodzone."
    Wyślij komendę jako Base64, zobacz [RCON](server/rcon.md#base64), albo użyj [REST API](api/index.md).

??? question "Na Discord nic nie dociera."
    Sprawdź adres webhooka i to, czy włączone jest ogłoszenie, którego on potrzebuje. Zobacz [Discord](server/logs-and-discord.md#discord). Log mówi, dlaczego Discord odrzucił wiadomość.

## Pomoc {#help}

??? question "Gdzie dostanę pomoc?"
    Na naszym [Discord](https://discord.gg/bdTxPbwSEW). Podaj wersje PalDefender i gry, napisz, co robisz i co się dzieje, i dołącz najnowszy plik z `PalDefender/Logs`.

??? question "Gdzie zgłosić błąd lub nowe oszustwo?"
    Na [GitHub](https://github.com/Ultimeit/PalDefender/issues). Jeśli inni mogliby to wykorzystać, napisz zamiast tego prywatnie do moderatora na Discord.
