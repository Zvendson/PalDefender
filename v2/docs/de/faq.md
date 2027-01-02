# FAQ

## Allgemein {#general}

??? question "Müssen meine Spieler etwas installieren?"
    Nein. PalDefender läuft auf dem Server. Spieler treten bei wie immer, auf Steam, Xbox, PlayStation und Mac. Nur Admins, die das Fenster möchten, installieren den Client.

??? question "Version 1.10.2 oder Version 2?"
    Nimm 1.10.2, wenn dein Server einfach laufen muss. Nimm Version 2, wenn du das Admin-Fenster, Rollen oder Events willst und mit Fehlern leben kannst.

??? question "Was kostet es?"
    Nichts. Wenn es dir gefällt, kannst du uns auf [Ko-fi](https://ko-fi.com/T6T014OZZB) unterstützen.

??? question "Funktioniert es mit Crossplay?"
    Ja. PalDefender behandelt Spieler aller Plattformen gleich. Der einzige Unterschied: Eine Rolle für einen Account geht nur bei Steam-Spielern. Alle anderen nutzen ein Einmalpasswort oder ein eigenes Passwort.

??? question "Funktioniert es im Einzelspieler, oder wenn ich aus dem Spiel heraus hoste?"
    Nein. Es braucht einen dedizierten Server.

??? question "Macht es den Server langsamer?"
    Du solltest nichts davon merken. Verlauf und Dateien werden neben dem Spiel geschrieben, der Server wartet also nicht auf die Festplatte. Nur die ausführlichen Logs wie `logAllDamage` schreiben viel.

??? question "Funktioniert es mit UE4SS und anderen Mods?"
    Ja, PalDefender läuft unter Windows neben UE4SS. Wenn etwas nicht funktioniert, starte den Server erst nur mit PalDefender und füge die Mods dann einzeln hinzu.

??? question "Sammelt PalDefender Daten?"
    Es meldet uns, dass ein Server läuft, mit seinen Versionen und der Zahl der Spieler. Namen, IDs, IP-Adressen oder Chat sendet es nie. Siehe [was es sendet](server/index.md#privacy).

## Installation {#installing}

??? question "Woran erkenne ich, dass es läuft?"
    In der Konsole steht `PalDefender Anti Cheat v2.0.0 loaded!`, und neben dem Programm des Servers gibt es einen Ordner `PalDefender`.

??? question "Der Ordner PalDefender ist nicht da."
    Prüfe unter Windows, ob beide Dateien, `PalDefender.dll` und `d3d9.dll`, in `Pal/Binaries/Win64` liegen und ob kein Antivirenprogramm sie verschoben hat. Prüfe unter Linux den vollständigen Pfad in `LD_PRELOAD` und ob der Server in `Pal/Binaries/Linux` schreiben darf.

??? question "Der Server stürzt beim Start ab."
    1. Nimm alle anderen Mods heraus und versuch es noch einmal.
    2. Prüfe, ob PalDefender auf dem neuesten Stand ist und zur Version des Spiels passt.
    3. Installiere unter Windows das [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Benenne den Ordner `PalDefender` um und starte neu. Klappt es jetzt, dann lag es an einer deiner Dateien.
    5. Frag auf [Discord](https://discord.gg/bdTxPbwSEW) nach, mit der `Report.txt` aus `PalDefender/Crashes`.

??? question "Palworld wurde aktualisiert. Was nun?"
    Such nach einer neuen Version von PalDefender, bevor du den Server aktualisierst. Eine alte Version startet mit einem neuen Spiel vielleicht nicht, und der Server hält dann standardmäßig an, statt ohne Schutz zu laufen. Auch der Client braucht eine neue Version.

??? question "Bei meinem Hoster kann ich keine DLL-Dateien hochladen."
    Frag den Support, ob Mods erlaubt sind. Bei unserem [Partner](partnerships.md) erreichst du alle Dateien deines Servers.

## Admins und Rollen {#admins}

??? question "Ich habe das erste Passwort des Besitzers verloren."
    Solange der Server keinen Besitzer hat, erzeugt jeder Start ein neues. Sieh in der Konsole, im Log oder in `PalDefender/AdminClientOwnerPassword.txt` nach.

??? question "Jemand anderes ist Besitzer geworden, oder ich habe meinen Schlüssel verloren."
    Halte den Server an, lösche den falschen oder alten Besitzer unter `Admins` in `PalDefender/AdminClient.json` und starte ihn. Ohne Besitzer erzeugt der Server ein neues Einmalpasswort.

??? question "Meine Admin-Befehle werden wegen einer Whitelist abgelehnt."
    Das Admin-Passwort des Spiels gilt nur von den Adressen in `adminIPs`. Trag deine in `Config.json` ein und schreib `/reloadcfg` über RCON, oder starte neu. Du kannst auch `useAdminWhitelist` ausschalten, aber dann ist jeder Admin, der das Passwort erfährt. Gib dir lieber eine [Rolle](server/roles.md).

??? question "Kann ein Admin ohne Client Befehle nutzen?"
    Ja. Mit einer Rolle schreibt er Befehle in den Chat. Verlangt die Rolle ein Passwort, meldet er sich mit `/login` an.

??? question "Warum sagt ein Befehl, dass meine Rolle ihn nicht erlaubt?"
    Jeder Befehl braucht eine Berechtigung. In der [Liste der Befehle](server/commands.md) steht, welche, und der Besitzer kann sie in deiner Rolle anhaken.

??? question "Welche ID nehme ich für einen Spieler?"
    Die UserId, zum Beispiel `steam_76561190000000000`. `/iwantplayerlist` zeigt die IDs in der Spielerliste des Spiels. Im Fenster klickst du einfach auf den Namen.

## Cheats und Banns {#cheats}

??? question "Ich habe jemanden aus Versehen gebannt."
    Heb den Bann auf der Seite *Banns* auf oder schreib `/unban <player>`. Bei einem IP-Bann schreibst du `/unbanip <address>`.

??? question "Ich habe mich selbst gebannt."
    Heb den Bann über RCON auf, oder halte den Server an und lösche deinen Eintrag in `PalDefender/Banlist.json`.

??? question "Ein ehrlicher Spieler wurde gekickt."
    Lag und Mods können wie Cheaten aussehen. Sieh dir an, was aufgefallen ist, und schalte diese Prüfung aus oder stell sie lockerer ein, siehe [grundlos gekickt](server/moderation.md#false). Sag uns bitte Bescheid.

??? question "Wie kann ich nur beobachten, ohne jemanden zu bestrafen?"
    Schalte `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` und `shouldIPBanCheaters` aus. PalDefender blockiert die Cheats weiterhin und schreibt sie ins Log.

??? question "Wie probiere ich es aus?"
    Schreib `/imcheater`. Das zeigt, was dein Server mit einem Cheater macht. Als Admin bekommst du nur eine Meldung darüber.

??? question "Werden auch Admins erwischt?"
    Der Cheat wird verhindert, aber die Prüfungen kicken oder bannen Admins nie. Andere Admins erfahren davon. Eine Rolle kann einzelne Cheats erlauben, siehe [Cheats von Admins](server/roles.md#cheats).

## Die Welt {#world}

??? question "Ein Lager wurde zerstört. Bekomme ich es zurück?"
    Hat ein Admin es zerstört: ja, mit [einem Klick](server/bases.md#put-back). War es ein Überfall oder waren es die Spieler selbst: nur, wenn jemand es vorher gesichert hat. Sonst brauchst du ein Backup der Welt.

??? question "Kann ich ein Lager umziehen?"
    Ja. Sichere es, stell am neuen Ort eine [Kopie](server/bases.md#copy) auf und zerstöre das alte. Pals kommen bei einer Kopie nicht mit.

??? question "Wie verbiete ich eine Technologie oder eine Waffe?"
    Mit einer [Spielerregel](server/zones-and-rules.md#player-rules).

??? question "Warum läuft mein Event nicht?"
    Sieh dir die Liste auf der Seite *Events* an: Dort steht, wann es das nächste Mal läuft und was beim letzten Mal herauskam. Oft waren zu wenige Spieler online, oder das Event ist abgelaufen. *Jetzt ausführen* probiert es aus.

??? question "Die Uhrzeit meines Events stimmt nicht."
    Im Fenster gibst du die Zeit deines eigenen PCs ein. In der Datei `Events.json` richtet sich eine tägliche Uhrzeit nach der Uhr des Servers, und die steht oft auf UTC.

??? question "Meine Vorlage oder Beschwörung funktioniert nicht."
    Die Datei muss gültiges JSON sein und im richtigen Ordner liegen, und die IDs müssen genau stimmen. Im Log steht, was falsch ist. Siehe [Vorlagen](server/pal-templates.md#help) und [Beschwörungen](server/summons.md#check).

## Das Fenster {#client}

??? question "Das Tastenkürzel tut nichts. Warum?"
    Das Fenster öffnet sich auf Servern, auf denen PalDefender mit eingeschaltetem Admin-Client läuft, und nur, wenn du dort Admin bist oder der Server ein Passwort annimmt. Überall sonst gehört die Taste dem Spiel. Siehe [Anmelden](client/sign-in.md#no-window).

??? question "Muss ich jedes Mal ein Passwort eingeben?"
    Nein. Der Client erzeugt auf diesem PC einen eigenen Schlüssel, und der Server merkt ihn sich. Danach bist du beim Beitreten angemeldet.

??? question "Ich nutze das Steam-Spiel und das Spiel der Xbox-App."
    Der Client läuft in beiden. Für einen Server sind das zwei Konten, also hat jedes seinen eigenen Schlüssel und braucht seine eigene Einladung.

??? question "Sehen Spieler, dass ich ihn benutze?"
    Das Fenster wird nur auf deinem PC gezeichnet. Was du damit tust, erledigt der Server, und PalDefender schreibt es in seinen Verlauf, wo andere Admins es lesen können.

??? question "Das Spiel wurde aktualisiert und das Fenster ist weg."
    Der Client startet nur in Spielversionen, die er kennt. Hol dir seine neueste Version; PalDefenderClient.log neben dem Spiel nennt, welche er kennt.

??? question "Kann ich ihn mit einem Controller benutzen?"
    Ja, siehe [Controller](client/settings.md#controller).

??? question "Gibt es ein Fenster für PlayStation- oder Xbox-Konsolen?"
    Nein, auf Konsolen laufen keine Mods. Admins nutzen dort die Befehle im Chat.

??? question "Wo sind meine Einstellungen?"
    In PalDefenderClient.json, neben PalDefenderClient.dll. Lösche diese Datei, um von vorn anzufangen.

## Programme {#programs}

??? question "Die REST API antwortet mit 401 oder 403."
    `401`: Das Token ist unbekannt. Prüfe die Zeile `Authorization: Bearer <token>`, und ob die Datei nicht `TokenExample.json` heißt. `403`: Dem Token fehlt die Berechtigung, und die Antwort nennt die, die es braucht.

??? question "Mein Programm funktioniert seit Version 2.0 nicht mehr."
    Die Adressen haben sich geändert. Siehe [Umstieg von Version 1](api/moving.md).

??? question "Buchstaben kommen über RCON kaputt an."
    Sende den Befehl als Base64, siehe [RCON](server/rcon.md#base64), oder nutze die [REST API](api/index.md).

??? question "In Discord kommt nichts an."
    Prüfe die Adresse des Webhooks und ob die Durchsage, die er braucht, eingeschaltet ist. Siehe [Discord](server/logs-and-discord.md#discord). Im Log steht, warum Discord eine Nachricht abgelehnt hat.

## Hilfe {#help}

??? question "Wo bekomme ich Hilfe?"
    Auf unserem [Discord](https://discord.gg/bdTxPbwSEW). Nenn uns die Versionen von PalDefender und vom Spiel, was du getan hast und was passiert ist, und häng die neueste Datei aus `PalDefender/Logs` an.

??? question "Wo melde ich einen Fehler oder einen neuen Cheat?"
    Auf [GitHub](https://github.com/Ultimeit/PalDefender/issues). Wenn andere es ausnutzen könnten, schreib stattdessen privat einem Moderator auf Discord.
