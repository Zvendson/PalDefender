# Anmelden

Tritt dem Server bei und drück `Insert`, oder halt auf einem Controller `LS` und drück Menü.

## Beim ersten Mal {#first}

- **Es ist dein eigener Server**: Er zeigt beim Start ein Einmalpasswort in seiner Konsole. Gib es ein, und du bist der Besitzer. Siehe [Erste Schritte](../server/first-steps.md).
- **Der Server gehört jemand anderem**: Bitte einen Admin um ein Einmalpasswort und gib es unter *Admin werden* ein.
- **Ein Admin hat deinem Steam-Account eine Rolle gegeben**: Du musst nichts tun.

Von da an bist du bei jedem Beitritt angemeldet.

![Die Tour durch das Fenster](../../assets/client/tour.png)

## Wenn die Rolle ein Passwort verlangt {#password}

Manche Rollen verlangen bei jedem Beitritt ein eigenes Passwort. Beim ersten Mal legst du es fest. Es ist nicht das Passwort des Servers, und kein Admin kann es lesen. Vergessen? Ein Admin kann es zurücksetzen.

## Die Taste tut nichts? {#no-window}

`Insert` öffnet das Fenster nur dort, wo es etwas zu sehen gibt. Prüfe Folgendes:

1. Läuft auf dem Server PalDefender 2.0?
2. Hast du dort eine Rolle? Ohne Rolle siehst du höchstens den Chat, und auch den nur, wenn der Server ihn freigibt.
3. Ist der Client gestartet? Das steht in `PalDefenderClient.log` neben dem Spiel. Nach einem Update des Spiels brauchst du vielleicht eine neue Version.
4. Hast du ein anderes Tastenkürzel gewählt? Es steht in `PalDefenderClient.json`.

## Der Server hat jetzt einen anderen Schlüssel {#pin}

Das Fenster merkt sich den Schlüssel jedes Servers. Ändert er sich, warnt es dich, bevor es dich anmeldet. Das ist normal, wenn der Server neu aufgesetzt wurde. Weißt du nicht, warum er sich geändert hat, dann frag den Besitzer, bevor du weitermachst.
