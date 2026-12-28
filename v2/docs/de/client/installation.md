# Den Client installieren

Der Client besteht aus zwei Dateien für dein eigenes Spiel. Der Server braucht PalDefender 2.0.

1. Lade `PalDefenderClient.zip` von [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases) herunter.
2. Schließ das Spiel.
3. Leg `d3d9.dll` und `PalDefenderClient.dll` in den Ordner des Spiels:

| Spiel | Ordner |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, neben `Palworld-Win64-Shipping.exe` |
| Xbox-App | `Pal/Binaries/WinGDK`, neben `Palworld-WinGDK-Shipping.exe` |

4. Starte das Spiel. Ein Fenster begrüßt dich.

![Das Willkommensfenster](../../assets/client/welcome.png)

!!! tip "Den Ordner finden"
    **Steam**: Klick mit der rechten Maustaste auf Palworld, dann auf „Verwalten“ und „Lokale Dateien durchsuchen“. **Xbox-App**: Klick auf die drei Punkte neben dem Spiel, dann auf „Verwalten“, „Dateien“ und „Durchsuchen“.

!!! warning "Zwei verschiedene Dateien mit demselben Namen"
    Auch der Server hat eine `d3d9.dll`, aber eine andere. Nimm die aus `PalDefenderClient.zip` für dein Spiel und die aus `PalDefender_Windows.zip` für den Server.

## Deine Einrichtung {#setup}

Das Willkommensfenster fragt nach Tastenkürzel, Controller, Sprache und Aussehen. Alles davon kannst du später unter *Einstellungen* ändern.

![Tastenkürzel, Controller und Aussehen wählen](../../assets/client/welcome-setup.png)

## Im Spiel der Xbox-App {#xbox}

Dort funktionieren dieselben zwei Dateien. Für einen Server sind dein Steam-Spiel und dein Xbox-Spiel zwei Accounts, also braucht jedes eine eigene Einladung.

![Das Fenster im Spiel der Xbox-App](../../assets/client/xbox.png)

## Nach einem Update des Spiels {#update}

Der Client kennt bestimmte Versionen des Spiels. In einer neuen bleibt er aus, bis es einen neuen Client gibt, und `PalDefenderClient.log` neben dem Spiel weist darauf hin. Das Spiel selbst läuft wie immer. Lade die neue Version herunter und ersetze beide Dateien.

## Entfernen {#remove}

Lösche `d3d9.dll` und `PalDefenderClient.dll`. Deine Einstellungen stehen daneben in `PalDefenderClient.json`.
