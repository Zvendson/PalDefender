# Lager

PalDefender kann ein ganzes Lager sichern und später zurücksetzen. Das rettet dich, wenn ein Lager aus Versehen zerstört wurde.

![Ein Lager wird zerstört und zurückgesetzt](../../assets/client/undo-base.mp4)

## Gesicherte Lager {#stored}

Bevor ein Admin ein Lager zerstört, egal auf welchem Weg, sichert PalDefender es. Du kannst auch jederzeit selbst eins sichern. Ein gesichertes Lager enthält seine Gebäude, den Inhalt seiner Truhen und Maschinen und die Pals, die dort arbeiten. Die Gildentruhe gehört nicht zu einem Lager.

![Die gesicherten Lager](../../assets/client/stored-bases.png)

Lager, die Spieler abbauen oder Überfälle zerstören, werden **nicht** gesichert.

### Zurücksetzen {#put-back}

*Zurücksetzen* unter *Gilden > Gesicherte Lager*, oder `/putbackbase last`. Der Server läuft dabei weiter, und niemand aus der Gilde muss online sein.

- Nichts entsteht doppelt: Pals, Waffen und Rüstungen, die inzwischen woanders sind, bleiben dort.
- Gewöhnliche Gegenstände, die jemand vor der Zerstörung des Lagers herausgenommen hat, kommen trotzdem zurück.
- Es wird abgelehnt, solange das Lager noch steht, wenn es die Gilde nicht mehr gibt oder sie schon alle erlaubten Lager hat, und wenn ein anderes Lager zu nah ist.

### Eine Kopie aufstellen {#copy}

*Kopieren* stellt dieselben Gebäude an einem anderen Ort auf, für eine beliebige Gilde. Das ist gut für Startlager und Event-Orte. Es klappt auch in einer anderen Welt: Kopiere die Datei aus `PalDefender/StoredBases` dorthin.

![Ein Lager für eine andere Gilde kopieren](../../assets/client/copy-base.png)

- Du wählst Ort und Richtung. Der Boden wird nicht geprüft: Ein Lager von einem Hang passt nur an einen ähnlichen Hang.
- Pals werden nie kopiert. Der Inhalt der Truhen kommt nur mit, wenn du es anhakst, und ist dann doppelt vorhanden.
- Die Lager-Limits der Gilde und der Welt gelten auch für Kopien.

### Wie lange sie aufbewahrt werden {#kept}

Was PalDefender von selbst gesichert hat, verschwindet nach 90 Tagen oder sobald es 200 neuere gibt. Was du selbst gesichert hast, bleibt, bis du es löschst.

## Inaktive Lager {#inactive}

*Gilden > Inaktive Lager* listet die Lager von Gilden auf, von denen eine bestimmte Zahl von Tagen niemand online war. Hak die an, die du entfernen möchtest. PalDefender zerstört nie von selbst ein Lager.

- Vor jedem Lager prüft PalDefender noch einmal, ob inzwischen jemand aus der Gilde online war.
- Jedes wird vorher gesichert, du kannst es also zurücksetzen.
- Weiß PalDefender nicht von jedem Mitglied, wann es zuletzt online war, lässt sich das Lager nicht anhaken.
