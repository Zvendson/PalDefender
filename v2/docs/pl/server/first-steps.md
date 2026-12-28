# Pierwsze kroki

PalDefender chroni twój serwer już od pierwszego uruchomienia. Te kroki zajmują około dziesięciu minut i dają ci nad nim kontrolę.

## 1. Zostań właścicielem {#1-become-the-owner}

Dopóki serwer nie ma właściciela, przy każdym starcie pokazuje w konsoli hasło jednorazowe:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Jest ono też w pliku `PalDefender/AdminClientOwnerPassword.txt`.

1. [Zainstaluj PalDefender Client](../client/installation.md) w swojej grze.
2. Dołącz do swojego serwera i naciśnij `Insert`.
3. Wpisz hasło. Jesteś teraz właścicielem i od tej pory logujesz się automatycznie przy dołączaniu.

!!! warning "Zachowaj je dla siebie"
    Kto pierwszy wpisze to hasło, zostaje właścicielem. Po użyciu przestaje ono działać, a do tego czasu każdy start tworzy nowe.

Nie chcesz okna? Zaloguj się przez `/AdminPassword` z samej gry i używaj [komend](commands.md) na czacie. Najpierw dodaj swój adres IP do `adminIPs`, zobacz następny krok.

## 2. Przejrzyj ustawienia {#2-look-at-the-settings}

Otwórz *Ustawienia serwera* w oknie albo `PalDefender/Config.json` w edytorze. Najpierw przejrzyj te:

| Ustawienie | Dlaczego |
| --- | --- |
| `language` | Język, w którym PalDefender mówi do twoich graczy |
| `MOTD` | Co czytają gracze, gdy dołączają |
| `shouldKickCheaters`, `shouldBanCheaters` | Co spotyka oszustów |
| `useWhitelist` | Czy dołączać mogą tylko gracze z listy |
| `adminIPs`, `useAdminWhitelist` | Z jakich adresów IP działa hasło admina z gry |
| `PalWebhooks` | Co na bieżąco trafia na twój Discord |

Okno zapisuje zmianę od razu. Po zmianie w pliku wpisz `/reloadcfg`.

![Ustawienia serwera w oknie](../../assets/client/server-settings.png)

## 3. Zaproś swoją ekipę {#3-bring-in-your-staff}

Na stronie *Admini* przycisk *Zaproś kogoś* tworzy hasło jednorazowe do danej roli. Moderatorzy i obserwatorzy mają własne role, a ty możesz je zmieniać lub tworzyć nowe. Zobacz [role](roles.md).

## 4. Ukształtuj swój świat {#4-shape-your-world}

- Chroń miejsce startu lub targ za pomocą [strefy](zones-and-rules.md).
- Zabroń broni, budowli lub technologii za pomocą [zasady dla graczy](zones-and-rules.md#player-rules).
- Zaplanuj bossa na weekend za pomocą [wydarzenia](events.md).
- Informuj Discord o tym, co się dzieje, za pomocą [webhooków](logs-and-discord.md#discord).

## 5. Wiedz, jak się cofnąć {#5-know-how-to-go-back}

- To, co admini dają i usuwają, można [cofnąć](../client/moderation.md#undo).
- Bazę zniszczoną przez admina można [przywrócić](bases.md).
- PalDefender nie zastępuje kopii zapasowych świata. Zachowuj te, które tworzy gra lub twój hosting.
