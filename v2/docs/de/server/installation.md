# PalDefender installieren

Du brauchst einen dedizierten Palworld-Server unter Windows oder 64-Bit-Linux. Suchst du noch einen, dann sieh dir unseren [Partner](../partnerships.md) an.

!!! warning "Version 2 ist in der Beta"
    Sie kann noch Fehler haben. Probiere sie zuerst mit einer Kopie deines Servers aus und sag uns, was nicht funktioniert. Die stabile Version ist 1.10.2, und sie hat [ihr eigenes Wiki](https://zvendson.github.io/PalDefender/).

Lade die neueste Beta von Version 2 von [GitHub Releases](https://github.com/Zvendson/PalDefender/releases) herunter.

## Windows {#windows}

1. Halte den Server an.
2. Entpacke `PalDefender_Windows.zip`. Darin sind `PalDefender.dll` und `d3d9.dll`.
3. Leg beide Dateien in `Pal/Binaries/Win64`, neben `PalServer-Win64-Shipping.exe`.
4. Starte den Server wie immer.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Du brauchst `libcurl4` für Discord und die regelmäßige Meldung an uns (`sudo apt install libcurl4` unter Debian und Ubuntu). Ohne funktioniert alles andere trotzdem. ARM-Server werden nicht unterstützt.

1. Halte den Server an.
2. Entpacke `PalDefender_Linux.zip` und leg `PalDefender.so` in `Pal/Binaries/Linux`.
3. Stell sicher, dass der Benutzer, unter dem der Server läuft, in diesen Ordner schreiben darf.
4. Starte den Server so, dass PalDefender zuerst geladen wird. Der Pfad muss vollständig sein:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Mit systemd fügst du das in den Abschnitt `[Service]` der Unit ein:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Startet ein Shell-Skript den Server, dann starte ihn mit `exec`. Nur dann erreicht `docker stop` den Server, und PalDefender speichert die Welt, bevor er sich beendet.

## Windows-Server unter Linux {#windows-server-on-linux}

Die Windows-Version läuft auch mit Wine oder Proton. Folge den Schritten für Windows. Wine oder Proton musst du selbst einrichten.

## Läuft es? {#is-it-running}

Das steht in der Konsole, wenn der Server startet:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` bedeutet meistens, dass es seinen Ordner nicht anlegen konnte. Prüfe, ob der Server neben der Datei schreiben darf. Standardmäßig hält der Server dann an, damit er nie ohne Schutz läuft.

## Update {#update}

1. Lies die Hinweise zur neuen Version. Für den Umstieg von Version 1 lies [diese Seite](upgrade.md).
2. Halte den Server an und mach eine Kopie des Ordners `PalDefender`.
3. Ersetze die Dateien durch die neuen und starte den Server.

Ein Update ändert nie die Einstellungen, die du gemacht hast. Neue Einstellungen kommen mit ihrem Standardwert dazu.

## Entfernen {#remove}

Halte den Server an und lösche `PalDefender.dll` und `d3d9.dll`, oder nimm `LD_PRELOAD` wieder heraus. Der Ordner `PalDefender` enthält deine Einstellungen, Banns und den Verlauf. Lösche ihn nur, wenn du sie nicht mehr brauchst.
