# Server

PalDefender läuft in deinem dedizierten Server. Es sieht sich jede Anfrage an, die das Spiel eines Spielers sendet, und stoppt, was das Spiel selbst durchlassen würde. Spieler brauchen dafür nichts.

- Neu hier? [Installiere PalDefender](installation.md) und folge dann den [ersten Schritten](first-steps.md).
- Du kommst von Version 1? Lies, [was sich mit 2.0 ändert](upgrade.md).

## Was mit Cheatern passiert {#what-happens-to-cheaters}

PalDefender blockiert den Cheat und schreibt ihn ins Log. Was sonst noch passiert, liegt bei dir: eine Verwarnung, ein Kick, ein Bann oder ein IP-Bann. Das bestimmen die [Einstellungen](settings.md#punishments). Standardmäßig wird ein Cheater verwarnt und gekickt, nicht gebannt.

- Jede Prüfung hat ihren eigenen Schalter. Anfangs sind alle an.
- Manche Prüfungen blockieren und protokollieren nur, weil Lag wie ein Cheat aussehen kann: Ausdauer, Schaden über dem Möglichen, Angeln, fremde Pals, gefälschte Namen, fehlerhafte Anfragen, Belohnungen und Angriffsfähigkeiten.
- Admins werden für einen Cheat nie gekickt oder gebannt. Er wird trotzdem verhindert, und die anderen Admins erfahren davon. Eine Rolle kann einzelne Cheats erlauben, siehe [Cheats von Admins](roles.md#cheats).
- *Verdächtige Spieler* im Fenster listet auf, wer erwischt wurde und womit.

![Verdächtige Spieler im Admin-Fenster](../../assets/client/suspects.png)

## Was PalDefender prüft {#what-paldefender-checks}

| Bereich | Was es verhindert |
| --- | --- |
| Gegenstände | Gegenstände aus dem Nichts erschaffen, sie vervielfältigen, sie aus dem Inventar oder den Truhen anderer nehmen |
| Pals | Unmögliche Werte und Fähigkeiten, Pals herbeicheaten, fremde Pals nehmen oder verkaufen, verbotene Pal-Sphären |
| Schaden | Gefälschter Schaden und gefälschte Tötungen, unmögliche Munition, Treffer auf Spieler ohne PvP |
| Bewegung | Fliegen ohne Pal, endlose Ausdauer, Dinge aus großer Entfernung aufheben |
| Bau | Gebäude anderer abbauen, am Rand eines Lagers bauen, um Gegenstände zu vervielfältigen |
| Fortschritt | Technologien ohne Punkte, nicht freigeschaltete Rezepte, Operationen ohne den Arzt |
| Markt | Mit fremden Gegenständen kaufen, den Markt einer anderen Gilde verändern |
| Identität | Anfragen im Namen eines anderen Spielers, andere umbenennen, mit einem Account doppelt beitreten |
| Stabilität | Anfragen mit Werten, die den Server abstürzen lassen |

In den [Einstellungen](settings.md#checks) steht jede Prüfung mit ihrem Schalter.

## Was es sonst noch kann {#what-else-it-does}

- [Befehle](commands.md) im Chat und über RCON
- [Rollen](roles.md), die festlegen, was jeder Admin darf
- [Befristete Banns, Verwarnungen, Meldungen, Whitelist und Namen](moderation.md)
- [Zonen und Spielerregeln](zones-and-rules.md)
- [Events](events.md), die von selbst laufen
- [Gesicherte Lager](bases.md) und eine Liste der inaktiven
- [Pal-Vorlagen](pal-templates.md) und [Beschwörungen](summons.md) mit Belohnungen für die besten Kämpfer
- [Logs, Verlauf und Discord](logs-and-discord.md)
- Die Welt speichern, bevor der Server anhält, auch bei `Ctrl+C`, `docker stop` und `systemctl stop`

## Was PalDefender nach außen sendet {#privacy}

Alle 10 Sekunden meldet PalDefender `pallink.net`, dass der Server läuft: die ID der Welt, das Land der Systemsprache, die Versionen von PalDefender und Palworld, die Plattform, die Laufzeit, wie viele Spieler online sind, wie viele höchstens beitreten können und wie viele es kennt. Namen, IDs oder IP-Adressen von Spielern, Chat oder Spielstände sendet es nie.

Discord-Webhooks werden nur benutzt, wenn du sie einträgst. Absturzberichte bleiben auf deinem Server.
