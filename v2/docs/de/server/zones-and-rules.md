# Zonen und Spielerregeln

Eine **Zone** ist ein Teil der Karte mit eigenen Regeln. Eine **Spielerregel** verbietet Spielern bestimmte Dinge, überall oder in manchen Zonen. Am einfachsten erstellst du beides im Fenster. Die Dateien sind für alle, die gern von Hand bearbeiten.

## Zonen {#zones}

![Eine Zone und ihre Regeln](../../assets/client/zones.png)

| Regel | Was es tut |
| --- | --- |
| *Niemand kann bauen* | Was dort schon steht, bleibt. |
| *Gebäude anderer schützen* | Spieler können die Gebäude anderer Gilden nicht beschädigen. |
| PvP | Wie auf dem übrigen Server, hier verboten oder nur hier erlaubt. Das spielt nur auf einem Server mit eingeschaltetem PvP eine Rolle. |
| Wer hinein darf | Niemand, oder nur Spieler mit bestimmten Leveln. Andere werden gewarnt und verlieren dann Lebenspunkte oder werden hinausteleportiert. |
| Nachrichten | Was Spieler beim Betreten und Verlassen lesen. |

Wie du eine zeichnest, steht auf der Seite über die [Karte](../client/map.md#zones). Ein Server hat höchstens 100 Zonen. Spieler in Dungeons und Arenakämpfen sind ausgenommen.

Ein paar Ideen:

- **Ein sicherer Startpunkt**: Niemand kann bauen, PvP ist verboten.
- **Eine Arena**: PvP nur hier.
- **Ein Ort für Anfänger**: nur bis Level 20.
- **Ein gesperrter Event-Bereich**: gesperrt, bis du die Zone ausschaltest.

??? note "Die Datei Zones.json"
    PalDefender liest sie wenige Sekunden nach einer Änderung neu ein. Die Koordinaten sind die der Karte im Spiel. Eine Fläche mit Ecken hat `"Corners": [[x, y], [x, y], [x, y]]` statt `Center` und `Radius`.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` ist `AsServer`, `Forbidden` oder `OnlyHere`.
    - `Penalty` ist `Damage` (nimmt alle `EverySeconds` Sekunden `Percent` Prozent der Lebenspunkte), `SendOut` (teleportiert hinaus) oder `Warn`. Die Strafe beginnt nach `GraceSeconds` Sekunden.

## Spielerregeln {#player-rules}

![Eine Regel für Waffen](../../assets/client/player-rules.png)

Eine Regel verbietet eins davon:

| Was | Gut zu wissen |
| --- | --- |
| Bau | Was Spieler vorher gebaut haben, bleibt. |
| Technologien lernen | Wenn du möchtest, verlieren Spieler auch, was sie vorher gelernt haben. Sie bekommen es nicht zurück, wenn die Regel wegfällt. |
| Kämpfen mit Waffen | Die Waffe lässt sich weiter abfeuern, macht aber keinen Schaden. |
| Pals schlachten | |
| Den eigenen Namen ändern | |
| Pals umbenennen | |

Bei den ersten drei wählst du die Dinge aus einer Liste oder verbietest alles. Eine Regel kann nur in manchen Zonen gelten, außer bei Technologien und Namen. Sie kann auch Rollen ausnehmen: Erstelle eine Rolle ganz ohne Berechtigungen, nur damit manche Spieler mehr dürfen als andere.

??? note "Die Datei PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` ist `Build`, `Learn`, `Attack`, `Butcher`, `Rename` oder `RenamePals`.
    - `Things` sind IDs, und `*` steht für beliebige Buchstaben. Eine Waffe hat für jede ihrer Qualitätsstufen eine eigene ID.
    - `Zones` sind die Nummern der Zonen. Leer heißt überall.
    - `"AlsoLearned": true` nimmt auch Technologien weg, die Spieler vorher gelernt haben. Eine solche Regel muss ihre Technologien nennen.

## Regeln und Admins {#bypass}

Die Regeln gelten auch für Admins. Mit `Zones.Bypass` oder `Rules.Bypass` schaltet ein Admin sie mit `/bypass` im Chat für sich aus und genauso wieder ein. Nach jedem Beitritt gelten sie wieder für ihn.
