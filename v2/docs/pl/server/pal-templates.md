# Szablony Pali

Szablon opisuje jednego Pala w pliku: gatunek, poziom, umiejętności, umiejętności pasywne i inne. Możesz dać takiego Pala, przywołać go, włożyć do jaja albo użyć jako bossa w [przywołaniu](summons.md).

!!! tip "Łatwiej niż ręcznie"
    [paldeck.cc/creator](https://paldeck.cc/creator) tworzy te pliki za ciebie. W oknie to samo, bez żadnego pliku, robi okno dialogowe *Daj Pala*.

## Jak go używać {#use}

1. Zapisz plik w `PalDefender/Pals/Templates`, na przykład jako `ArenaAnubis.json`. Podfoldery też działają.
2. Wypróbuj go: `/givemepal_j ArenaAnubis`
3. Użyj go: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, przywołanie albo [REST API](../api/index.md).

`/exportpals <player>` zapisuje Pale gracza jako szablony. To dobry początek dla twoich własnych.

## Mały przykład {#example}

```json
{
    "PalID": "Anubis",
    "Nickname": "Arena Anubis",
    "Level": 50,
    "PartnerSkillLevel": 1,
    "HP": 3500,
    "SAN": 100,
    "PalSouls": { "Health": 10, "Attack": 10, "Defense": 10, "CraftSpeed": 0 },
    "IVs": { "Health": 80, "AttackMelee": 80, "AttackShot": 80, "Defense": 80 },
    "ActiveSkills": ["SandTornado", "Unique_Anubis_GroundPunch", "RockLance"],
    "Passives": ["Legend", "CraftSpeed_up3"],
    "ExtraWorkSuitabilities": { "Mining": 2 }
}
```

Wymagane jest tylko `PalID`. Wszystko, co pominiesz, dostaje wartość domyślną z gry.

## Wszystkie pola {#fields}

| Pole | Co to jest |
| --- | --- |
| `PalID` | [Id Pala](https://paldeck.cc/pals). Często różni się od jego nazwy. |
| `UniqueNPCID` | Id NPC, jeśli chcesz go przywołać |
| `Nickname` | Własny przydomek |
| `SkinId` | Skórka. `/getskinids` wyświetla ich listę. |
| `Gender` | `Male`, `Female` lub `None` |
| `Level`, `Exp` | Poziom i doświadczenie |
| `Shiny` | `true` czyni go rzadkim |
| `PartnerSkillLevel` | Poziom umiejętności partnera, co najmniej 1 |
| `CondensedPals` | Ile Pali w nim skondensowano |
| `FriendshipPoints` | Jego zaufanie |
| `HP`, `SP`, `MP`, `Shield` | Zdrowie, wytrzymałość, mana i tarcza. `HP` to też maksymalne zdrowie przywołanego Pala. |
| `Hunger`, `MaxHunger`, `SAN` | Jedzenie i poczytalność |
| `CraftSpeed`, `Support` | Szybkość pracy i wsparcie |
| `PalSouls` | Dusze: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talenty: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | [Umiejętności](https://paldeck.cc/skills), których używa |
| `LearntSkills` | Inne umiejętności, które zna |
| `Passives` | Jego [umiejętności pasywne](https://paldeck.cc/passives), w zwykłej grze cztery |
| `ExtraWorkSuitabilities` | Dodatkowe poziomy pracy, na przykład `"Mining": 2` |
| `DisableWorkPreferences` | Lista prac, których nie wykonuje |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Rodzaje pracy to `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Nie działa? {#help}

- Plik musi być poprawnym JSON: bez komentarzy i bez przecinka po ostatnim wpisie.
- Sprawdź id litera po literze.
- Log mówi, co jest nie tak z plikiem.
