# Erste Schritte

PalDefender schützt deinen Server vom ersten Start an. Diese Schritte dauern etwa zehn Minuten und geben dir die Kontrolle darüber.

## 1. Werde der Besitzer {#1-become-the-owner}

Solange der Server keinen Besitzer hat, zeigt jeder Start ein Einmalpasswort in der Konsole:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Es steht auch in der Datei `PalDefender/AdminClientOwnerPassword.txt`.

1. [Installiere den PalDefender Client](../client/installation.md) in deinem Spiel.
2. Tritt deinem Server bei und drück `Insert`.
3. Gib das Passwort ein. Jetzt bist du der Besitzer, und von da an bist du bei jedem Beitritt angemeldet.

!!! warning "Behalte es für dich"
    Wer dieses Passwort zuerst eingibt, wird der Besitzer. Sobald es benutzt wurde, gilt es nicht mehr. Bis dahin erzeugt jeder Start ein neues.

Du möchtest das Fenster nicht? Melde dich mit `/AdminPassword` aus dem Spiel an und nutze die [Befehle](commands.md) im Chat. Trag vorher deine IP-Adresse in `adminIPs` ein, siehe den nächsten Schritt.

## 2. Sieh dir die Einstellungen an {#2-look-at-the-settings}

Öffne *Servereinstellungen* im Fenster oder `PalDefender/Config.json` in einem Editor. Sieh dir zuerst diese an:

| Einstellung | Warum |
| --- | --- |
| `language` | Die Sprache, in der PalDefender mit deinen Spielern spricht |
| `MOTD` | Was Spieler lesen, wenn sie beitreten |
| `shouldKickCheaters`, `shouldBanCheaters` | Was mit Cheatern passiert |
| `useWhitelist` | Ob nur Spieler auf einer Liste beitreten dürfen |
| `adminIPs`, `useAdminWhitelist` | Von welchen IP-Adressen das Admin-Passwort des Spiels gilt |
| `PalWebhooks` | Wo dein Discord mitliest |

Das Fenster speichert eine Änderung sofort. Nach einer Änderung in der Datei schreibst du `/reloadcfg`.

![Die Einstellungen des Servers im Fenster](../../assets/client/server-settings.png)

## 3. Hol dein Team dazu {#3-bring-in-your-staff}

Auf der Seite *Admins* erstellt *Jemanden einladen* ein Einmalpasswort für eine Rolle. Für Moderatoren und Viewer gibt es eigene Rollen, und du kannst sie ändern oder neue erstellen. Siehe [Rollen](roles.md).

## 4. Gestalte deine Welt {#4-shape-your-world}

- Schütze den Startpunkt oder einen Markt mit einer [Zone](zones-and-rules.md).
- Verbiete Waffen, Gebäude oder Technologien mit einer [Spielerregel](zones-and-rules.md#player-rules).
- Plane mit einem [Event](events.md) einen Boss für das Wochenende.
- Lass Discord mit [Webhooks](logs-and-discord.md#discord) wissen, was passiert.

## 5. Lerne, wie du etwas zurücknimmst {#5-know-how-to-go-back}

- Was Admins geben und löschen, lässt sich [rückgängig machen](../client/moderation.md#undo).
- Ein Lager, das ein Admin zerstört, lässt sich [zurücksetzen](bases.md).
- PalDefender ersetzt keine Backups deiner Welt. Behalte die des Spiels oder deines Hosters.
