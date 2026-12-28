# Strefy i zasady dla graczy

**Strefa** to część mapy z własnymi zasadami. **Zasada dla graczy** zabrania graczom określonych rzeczy, wszędzie lub w niektórych strefach. Jedno i drugie najłatwiej utworzysz w oknie. Pliki są dla tych, którzy lubią edytować ręcznie.

## Strefy {#zones}

![Strefa i jej zasady](../../assets/client/zones.png)

| Zasada | Co robi |
| --- | --- |
| *Nikt nie może budować* | To, co już tam stoi, zostaje. |
| *Chroń budowle innych* | Gracze nie mogą uszkadzać budowli innych gildii. |
| PvP | Tak jak na reszcie serwera, tutaj zabronione albo dozwolone tylko tutaj. Ma znaczenie tylko na serwerze z włączonym PvP. |
| Kto może wejść | Nikt albo tylko gracze na określonych poziomach. Pozostali dostają ostrzeżenie, a potem tracą zdrowie lub są teleportowani na zewnątrz. |
| Wiadomości | Co czytają gracze, gdy wchodzą i wychodzą. |

Jak narysować strefę, opisuje strona o [mapie](../client/map.md#zones). Serwer ma najwyżej 100 stref. Gracze w lochach i walkach na arenie są pomijani.

Kilka pomysłów:

- **Bezpieczne miejsce startu**: nikt nie może budować, PvP zabronione.
- **Arena**: PvP tylko tutaj.
- **Miejsce dla początkujących**: tylko do poziomu 20.
- **Zamknięty teren wydarzenia**: zamknięty, dopóki nie wyłączysz strefy.

??? note "Plik Zones.json"
    PalDefender wczytuje go ponownie w ciągu kilku sekund po zmianie. Współrzędne są takie jak na mapie gry. Obszar z narożnikami ma `"Corners": [[x, y], [x, y], [x, y]]` zamiast `Center` i `Radius`.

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

    - `Pvp` to `AsServer`, `Forbidden` lub `OnlyHere`.
    - `Penalty` to `Damage` (odbiera `Percent` zdrowia co `EverySeconds`), `SendOut` (teleportuje na zewnątrz) lub `Warn`. Zaczyna działać po `GraceSeconds`.

## Zasady dla graczy {#player-rules}

![Zasada dotycząca broni](../../assets/client/player-rules.png)

Zasada zabrania jednej z tych rzeczy:

| Co | Warto wiedzieć |
| --- | --- |
| Budowanie | To, co gracze zbudowali wcześniej, zostaje. |
| Poznawanie technologii | Jeśli chcesz, gracze tracą też to, czego nauczyli się wcześniej. Nie odzyskują tego, gdy zasada zniknie. |
| Walka bronią | Z broni nadal można strzelać, ale nie zadaje ona obrażeń. |
| Ubój Pali | |
| Zmiana własnej nazwy | |
| Zmiana nazw Pali | |

Przy pierwszych trzech wybierasz rzeczy z listy albo zabraniasz wszystkiego. Zasada może obowiązywać tylko w niektórych strefach, z wyjątkiem technologii i nazw. Może też pomijać role: utwórz rolę bez żadnych uprawnień, tylko po to, by niektórym graczom było wolno więcej niż innym.

??? note "Plik PlayerRules.json"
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

    - `Forbids` to `Build`, `Learn`, `Attack`, `Butcher`, `Rename` lub `RenamePals`.
    - `Things` to id, a `*` zastępuje dowolne litery. Broń ma osobne id dla każdej jakości.
    - `Zones` to numery stref. Puste oznacza wszędzie.
    - `"AlsoLearned": true` zabiera także technologie, których gracze nauczyli się wcześniej. Taka zasada musi podawać konkretne technologie.

## Zasady a admini {#bypass}

Zasady obowiązują także adminów. Z `Zones.Bypass` lub `Rules.Bypass` admin wyłącza je dla siebie, wpisując na czacie `/bypass`, i w ten sam sposób włącza je ponownie. Po każdym dołączeniu zasady znów obowiązują.
