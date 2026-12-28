# Gracze i moderacja

Bany, ostrzeżenia, zgłoszenia, biała lista, nazwy i czat. Wszystko to działa w [oknie](../client/moderation.md), za pomocą [komend](commands.md) i przez [REST API](../api/index.md).

## Bany {#bans}

![Kto ma bana i do kiedy](../../assets/client/bans.png)

- Ban jest na stałe albo kończy się po wybranym czasie: `/tempban <player> 7d Griefing`
- Gracz widzi powód i datę końca, gdy próbuje dołączyć.
- Ban na IP zatrzymuje też wszystkich innych za tym samym adresem, na przykład rodzinę. Lepiej banuj konto.
- Bany są w `PalDefender/Banlist.json`. Ban, który wygasł, zostaje tam jako nieaktywny.

## Ostrzeżenia i notatki {#warnings}

Ostrzeżenie jest pokazywane graczowi od razu albo przy następnym dołączeniu. Notatka jest tylko dla adminów. Jedno i drugie zostaje w profilu gracza.

Serwer może sam zareagować po określonej liczbie ostrzeżeń:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Tutaj drugie ostrzeżenie wyrzuca, a trzecie banuje na jeden dzień. `0` to wyłącza. Cofnięte ostrzeżenie już się nie liczy.

## Zgłoszenia {#reports}

Każdy gracz może wpisać na czacie `/report <player> <reason>`: raz na minutę i najwyżej trzy otwarte zgłoszenia na osobę. Admini widzą je na stronie *Moderacja* i dostają powiadomienie. `allowPlayerReports` to wyłącza.

![Zgłoszenie gracza](../../assets/client/moderation.png)

## Biała lista {#whitelist}

Gdy `useWhitelist` jest włączone, dołączać mogą tylko gracze z listy. Wpis to UserId, adres IP albo zakres, na przykład `192.0.2.*`. `whitelistMessage` to tekst, który widzą pozostali: wpisz tam adres swojego Discord.

![Biała lista](../../assets/client/whitelist.png)

!!! tip "Nie odetnij sobie dostępu"
    Zanim włączysz listę, dodaj do niej siebie.

## Nazwy {#names}

| Ustawienie | Co robi |
| --- | --- |
| `bannedNames` | Gracze z takim tekstem w nazwie nie mogą dołączyć. |
| `reservedNames` | Nazwy, których nikt nie może mieć, na przykład `Admin` lub `Moderator`. Liczą się też podobne, takie jak `Adm1n`. `*` zastępuje dowolny tekst. Admini z rolą mogą ich używać. |
| `uniquePlayerNames` | Żadnych dwóch graczy nie ma tej samej nazwy. Drugi dostaje numer. |

Zastrzeżona nazwa nikomu nie blokuje dołączenia: taki gracz nazywa się `Player` z numerem. Nazwy `PalDefender` i `SYSTEM` są zawsze zajęte.

## Czat {#chat}

- **Wiadomości prywatne**: `/w <player> <message>` i `/r <message>`. Admini mogą je czytać w historii. `allowWhispers` je wyłącza.
- **Kto dostaje wiadomość**: Palworld wysyła każdą wiadomość do każdej gry i dopiero tam ją ukrywa. Z `hideChatFromOthers` czat gildii, czat w pobliżu i wiadomości prywatne trafiają tylko do tych, dla których są przeznaczone.
- **Słowa**: wiadomość z którymś z `bannedChatWords` nie jest wysyłana.
- **Nazwa PalDefender**: `chatSenderName` to nazwa, pod którą pisze.
- **Czat w oknie**: `shareChatHistory` pozwala każdemu graczowi z klientem czytać wcześniejszy czat globalny.

## Wyrzucenie bez powodu? {#false}

Lagi i inne mody mogą wyglądać jak oszustwo. Jeśli gracz jest ciągle wykrywany, choć gra uczciwie:

1. Sprawdź na liście *Podejrzani gracze* lub w logu, która to była kontrola.
2. Znajdź jej przełącznik w [ustawieniach](settings.md#checks), wyłącz ją albo poluzuj jej limit.
3. Napisz nam na [Discord](https://discord.gg/bdTxPbwSEW) i dołącz wiersze z logu.
