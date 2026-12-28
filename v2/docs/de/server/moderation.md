# Spieler und Moderation

Banns, Verwarnungen, Meldungen, die Whitelist, Namen und der Chat. Alles davon geht im [Fenster](../client/moderation.md), mit [Befehlen](commands.md) und über die [REST API](../api/index.md).

## Banns {#bans}

![Wer gebannt ist, und bis wann](../../assets/client/bans.png)

- Ein Bann gilt dauerhaft oder endet nach der Zeit, die du wählst: `/tempban <player> 7d Griefing`
- Der Spieler liest den Grund und das Ende, wenn er beizutreten versucht.
- Ein IP-Bann sperrt auch alle anderen hinter derselben Adresse aus, zum Beispiel eine Familie. Banne lieber den Account.
- Banns stehen in `PalDefender/Banlist.json`. Ein abgelaufener Bann bleibt dort als inaktiv stehen.

## Verwarnungen und Notizen {#warnings}

Eine Verwarnung sieht der Spieler sofort oder beim nächsten Beitritt. Eine Notiz ist nur für Admins. Beides bleibt im Profil des Spielers.

Ein Server kann nach einer bestimmten Zahl von Verwarnungen von selbst handeln:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Hier führt die zweite Verwarnung zum Kick und die dritte zu einem Bann für einen Tag. `0` schaltet das aus. Eine zurückgenommene Verwarnung zählt nicht mehr.

## Meldungen {#reports}

Jeder Spieler kann `/report <player> <reason>` in den Chat schreiben: einmal pro Minute, und mit höchstens drei offenen Meldungen. Admins sehen sie unter *Moderation* und bekommen einen Hinweis. `allowPlayerReports` schaltet das aus.

![Eine Meldung über einen Spieler](../../assets/client/moderation.png)

## Whitelist {#whitelist}

Ist `useWhitelist` an, dürfen nur Spieler auf der Liste beitreten. Ein Eintrag ist eine UserId, eine IP-Adresse oder ein Bereich wie `192.0.2.*`. `whitelistMessage` ist das, was die anderen lesen: Schreib dort deinen Discord-Server hinein.

![Die Whitelist](../../assets/client/whitelist.png)

!!! tip "Sperr dich nicht selbst aus"
    Setz dich auf die Liste, bevor du sie einschaltest.

## Namen {#names}

| Einstellung | Was es tut |
| --- | --- |
| `bannedNames` | Spieler mit einem solchen Text im Namen können nicht beitreten. |
| `reservedNames` | Namen, die niemand haben darf, zum Beispiel `Admin` oder `Moderator`. Auch ähnliche wie `Adm1n` zählen. `*` steht für beliebigen Text. Admins mit einer Rolle dürfen sie benutzen. |
| `uniquePlayerNames` | Keine zwei Spieler haben denselben Namen. Der zweite bekommt eine Nummer. |

Ein reservierter Name hindert niemanden am Beitreten: Der Spieler heißt dann `Player` und eine Nummer. Die Namen `PalDefender` und `SYSTEM` sind immer vergeben.

## Chat {#chat}

- **Private Nachrichten**: `/w <player> <message>` und `/r <message>`. Admins können sie im Verlauf lesen. `allowWhispers` schaltet sie aus.
- **Wer eine Zeile bekommt**: Palworld sendet jede Zeile an jedes Spiel und blendet sie erst dort aus. Mit `hideChatFromOthers` gehen Gildenchat, Chat in der Nähe und private Nachrichten nur an die, für die sie bestimmt sind.
- **Wörter**: Eine Nachricht mit einem der `bannedChatWords` wird nicht gesendet.
- **Der Name von PalDefender**: `chatSenderName` ist der Name, unter dem es schreibt.
- **Der Chat im Fenster**: Mit `shareChatHistory` kann jeder Spieler, der den Client hat, den bisherigen globalen Chat lesen.

## Grundlos gekickt? {#false}

Lag und andere Mods können wie Cheaten aussehen. Wenn ein Spieler immer wieder erwischt wird, obwohl er fair spielt:

1. Sieh unter *Verdächtige Spieler* oder im Log nach, welche Prüfung es war.
2. Such ihren Schalter in den [Einstellungen](settings.md#checks), schalte sie aus oder lockere ihre Grenze.
3. Sag uns auf [Discord](https://discord.gg/bdTxPbwSEW) Bescheid, mit den Zeilen aus dem Log.
