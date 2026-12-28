# RCON

PalDefender dodaje swoje [komendy](commands.md) do RCON gry. Działa każdy program RCON.

## Włącz je {#turn-it-on}

RCON należy do samego Palworld. W `PalWorldSettings.ini` ustaw `RCONEnabled=True`, wybierz `AdminPassword` i uruchom serwer ponownie. Port to `25575`, chyba że zmienisz `RCONPort`.

!!! danger "Nigdy nie otwieraj portu RCON na internet"
    RCON nie jest szyfrowany, a każdy, kto zna hasło, może zrobić wszystko. Używaj go na tym samym komputerze, w sieci domowej albo przez VPN.

## Użyj go {#use-it}

- Wysyłaj komendy bez ukośnika: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` wyświetla wszystkie komendy i to, ilu słów potrzebuje każda z nich.
- Każda komenda wysyła dokładnie jedną odpowiedź. `version` i kilka innych odpowiada w formacie JSON.
- RCON może wszystko. Role liczą się tylko na czacie, w oknie i w REST API.

## Litery, które przychodzą uszkodzone {#base64}

Niektóre programy RCON psują litery takie jak `ä`, `я` lub `漢`. Wyślij taką komendę jako Base64. PalDefender sam to rozpozna i odpowie również w Base64. Zwykłe komendy nadal działają równolegle.

`RCONbase64` prawie nigdy nie jest potrzebne: służy programom, które wysyłają w Base64 bardzo krótkie teksty niebędące komendami.

## Lepiej: REST API {#better-the-rest-api}

Do własnych narzędzi lepszym wyborem jest [REST API](../api/index.md). Ma osobny token dla każdego programu, uprawnienia i odpowiedzi, które program potrafi odczytać.
