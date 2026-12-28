# Logs, Verlauf und Discord

## Logdateien {#logs}

PalDefender schreibt in `PalDefender/Logs`. Was genau, bestimmen die [Einstellungen](settings.md#logs), die mit `log` beginnen. Treffer auf beschworene Pals stehen in `Logs/SummonDamage`.

## Der Verlauf {#history}

Der Verlauf hält fest, was Spieler getan haben: Beitritte, Chat, Befehle, Fänge, Herstellung, Bauten, Tode, Handel und was Admins getan haben. Du liest ihn auf der Seite *Verlauf* des Fensters. Er liegt in `PalDefender/History.db`, einer SQLite-Datenbank.

![Der Verlauf eines Spielers](../../assets/client/history.png)

| Einstellung | Was es tut |
| --- | --- |
| `keepHistory` | Speichert den Verlauf. |
| `keepHistoryDays` | Wie viele Tage lang. `0` heißt für immer. |
| `recordPositions` | Speichert auch, wo Spieler waren, für Spuren und die Heatmap. |
| `keepPositionsDays` | Wie viele Tage davon. 32 Spieler, die den ganzen Tag unterwegs sind, brauchen etwa 6 MB am Tag. |

Passwörter werden aus Befehlen entfernt, bevor sie gespeichert werden.

## Discord {#discord}

PalDefender kann in Kanäle deines Discord-Servers schreiben.

1. Öffne in Discord die Einstellungen des Kanals, dann *Integrations* (auf Deutsch „Integrationen“) und *Webhooks*, und erstelle einen neuen.
2. Kopiere seine Adresse.
3. Trag sie in `PalWebhooks` in `Config.json` ein oder im Fenster unter *Servereinstellungen > Discord-Webhooks*.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Was er braucht |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` oder `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

Die [anderen](settings.md#webhooks) brauchen sonst nichts. Es kommt nichts an? Im Log steht, warum Discord eine Nachricht abgelehnt hat.

!!! warning "Behandle die Adresse wie ein Passwort"
    Wer sie hat, kann in deinen Kanal schreiben. Das Fenster zeigt sie nie, nur ob sie gesetzt ist.

## Wenn der Server abstürzt {#crashes}

PalDefender legt in `PalDefender/Crashes` einen Ordner mit einer `Report.txt` an: was abgestürzt ist, die Versionen, die geladenen Mods und die letzten Zeilen des Logs. IDs von Spielern, IP-Adressen und Passwörter sind nicht enthalten.

Wenn du Hilfe brauchst, schick uns die `Report.txt` auf [Discord](https://discord.gg/bdTxPbwSEW) oder [GitHub](https://github.com/Ultimeit/PalDefender/issues). `Dump.dmp` ist ein Stück vom Arbeitsspeicher des Servers. Schick diese Datei nur an Leute, denen du vertraust.
