# Karte

Die ganze Welt mit allen Spielern und allen Lagern, live. Klick etwas an, um Details zu sehen. Klick mit der rechten Maustaste auf einen Ort, um dich dorthin zu teleportieren, etwas erscheinen zu lassen, die Gebäude ringsum aufzulisten oder die Koordinaten zu kopieren.

![Die ganze Karte](../../assets/client/map-whole.png)

![Das Menü eines Ortes](../../assets/client/map-menu.png)

![Von der Karte aus teleportieren](../../assets/client/map-teleport.mp4)

!!! tip "Teleportiere dich an Land"
    Auf offenem Wasser landest du auf dem Meeresgrund.

## Lager und Gebäude {#bases}

Ein Klick auf ein Lager listet seine Gebäude mit Alter, Zustand und Erbauer auf. Du kannst ein einzelnes Gebäude oder das ganze Lager zerstören. PalDefender sichert ein Lager vorher, damit du es [zurücksetzen](../server/bases.md) kannst.

![Ein Lager und seine Gebäude](../../assets/client/map-base.png)

Das Alter ist in Spielzeit angegeben, nicht in echter Zeit: Eine durchgeschlafene Nacht zählt als mehrere Stunden.

## Zonen {#zones}

*Neue Zone* über der Karte zeichnet eine:

1. *Kreis zeichnen*: Drück die Maustaste in der Mitte und zieh. *Fläche mit Ecken zeichnen*: Klick eine Ecke nach der anderen an und schließ die Fläche mit einem Doppelklick.
2. Zieh am Rand oder an den Ecken, bis es passt, oder im Inneren, um die Zone zu verschieben.
3. Gib ihr einen Namen, eine Farbe und [Regeln](../server/zones-and-rules.md), und drück *Speichern*. Vorher ändert sich auf dem Server nichts.

![Eine Zone und ihre Regeln](../../assets/client/zones.png)

## Spuren {#trails}

*Die Spur dieses Spielers anzeigen* im Menü eines Spielers zeichnet, wo er in der letzten Stunde, am letzten Tag oder in der letzten Woche war, auch wenn er offline ist. Halt die Maus darüber, um die Uhrzeit zu sehen, oder folge ihm mit dem Schieberegler.

## Heatmap {#heatmap}

*Heatmap* zeigt, wo Spieler ihre Zeit verbringen oder wo etwas passiert ist: Tode, Fänge, Bauten und mehr. Das hilft dir, einen guten Platz für einen Markt oder eine Arena zu finden.

![Wo Spieler ihre Zeit verbracht haben](../../assets/client/map-heat.png)

Spuren und die Heatmap brauchen `recordPositions` in den [Einstellungen](../server/settings.md#history).
