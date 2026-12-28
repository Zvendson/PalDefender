# Events

Ein Event tut etwas von selbst zu der Zeit, die du wählst, auch wenn kein Admin online ist: jeden Abend ein Boss, jede Stunde eine Nachricht, Geschenke an einem Feiertag.

![Die Events eines Servers](../../assets/client/events.png)

## Ein Event erstellen {#make}

Öffne *Events* im Fenster und drück *Neues Event*. Es fragt nach drei Dingen:

1. **Ein Name.**
2. **Wann es läuft**: einmal, immer wieder oder zu einer Uhrzeit an bestimmten Wochentagen. Jede Zeit gilt auf die Sekunde genau. Was sich wiederholt, kann einen ersten Lauf und ein Ende haben.
3. **Was es tut**: bis zu 10 Schritte, zum Beispiel in den Chat schreiben, einen Hinweis zeigen, eine [Beschwörung](summons.md) ausführen, einen Pal erscheinen lassen oder allen, die online sind, Gegenstände, Pals oder ein Kit geben.

![Ein Boss für die Wochenenden im Januar](../../assets/client/event-form.png)

*Jetzt ausführen* probiert ein Event sofort aus.

!!! tip "Wessen Uhr gilt?"
    Du gibst die Zeiten deines eigenen PCs ein. Steht der Server in einer anderen Zeitzone, rechnet das Fenster sie um und zeigt, was die Uhr des Servers dann anzeigt.

## Gut zu wissen {#rules}

- Ein Event kann voraussetzen, dass genug Spieler online sind. Sind es zu wenige, fällt dieser Lauf aus.
- Ein Event, das etwas erscheinen lässt, läuft höchstens alle 10 Minuten und braucht mindestens einen Spieler online, damit sich keine Pals ansammeln.
- War der Server aus, wird ein Lauf nachgeholt, wenn er weniger als 10 Minuten zu spät ist.
- Du kannst nur Events erstellen, die tun, was deine eigene Rolle erlaubt. Zum Erstellen brauchst du `Events.Manage`, zum Ansehen `Events.View`.
- Ein Server hat höchstens 50 Events.

## Ideen {#ideas}

| Event | Wann | Schritte |
| --- | --- | --- |
| Boss des Abends | Jeden Tag um 20:00 Uhr | Ein Hinweis, dann eine Beschwörung |
| Warnung vor dem Neustart | Jeden Tag, 10 Minuten vor deinem Neustart | Ein Hinweis |
| Regeln | Alle 2 Stunden | Eine Zeile im Chat |
| Wintergeschenk | Einmal, am 24. Dezember | Ein Kit für alle, die online sind |
| Doppeltes Wochenende | Alle 30 Minuten, von Freitag bis Sonntag | Erfahrung für alle, die online sind |

??? note "Die Datei Events.json"
    PalDefender liest sie innerhalb von Sekunden neu ein. `Schedule` hat einen `Rhythm`:

    | `Rhythm` | Weitere Felder |
    | --- | --- |
    | `Once` | `At`: Sekunden seit 1970 |
    | `Every` | `Minutes` und `Seconds` zwischen zwei Läufen, zusammen mindestens 10 Sekunden |
    | `Daily` | `MinuteOfDay` und `Seconds` nach der Uhr des Servers (`1200` ist 20:00 Uhr), und `Days`: 1 für Sonntag, 2 für Montag, 4 für Dienstag und so weiter, zusammengezählt. 127 ist jeder Tag. |

    `Every` und `Daily` können `From` und `Until` haben, beide in Sekunden seit 1970. Bei `Every` ist `From` der erste Lauf.
