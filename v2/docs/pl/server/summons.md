# Przywołania

Przywołanie to boss z miejscem, specjalnymi mocami i nagrodami. PalDefender liczy, kto zadaje ile obrażeń, i daje najlepszym w walce to, co im obiecasz.

![Przywołanie z pliku](../../assets/client/summon.mp4)

## W trzech krokach {#steps}

1. Utwórz [szablon](pal-templates.md) bossa w `PalDefender/Pals/Templates`.
2. Zapisz przywołanie w `PalDefender/Pals/Summons`, na przykład jako `ArenaBoss.json`.
3. Uruchom je przez `/summon ArenaBoss`, na stronie *Kreatywne > Przywołania* w oknie albo przez [wydarzenie](events.md).

```json
{
    "PalTemplate": "ArenaAnubis",
    "BossBattleName": "Arena Anubis",
    "X": 230,
    "Y": -486,
    "Z": 4097,
    "SpawnScale": 1.5,
    "DamageTakenMultiplier": 0.75,
    "DisableStatuses": ["Poison", "Burn", "Freeze"],
    "Rewards": {
        "1": { "Drops": [ { "ItemID": "Money", "Count": 50000 }, { "AncientTechnologyPoints": 3 } ] },
        "2": { "Drops": [ { "EXP": { "Min": 10000, "Max": 20000 } } ] },
        "Default": { "Drops": [ { "ItemID": "Money", "Count": 1000, "Chance": 75 } ] }
    }
}
```

`/getpos` pokazuje współrzędne miejsca, w którym stoisz.

## Boss {#boss}

| Pole | Domyślnie | Co robi |
| --- | --- | --- |
| `PalTemplate` | wymagane | Szablon bossa. Jego `HP` to zdrowie bossa. |
| `X`, `Y`, `Z` | wymagane | Gdzie się pojawia |
| `BossBattleName` | Pal | Jego nazwa w wiadomościach, w logu i na Discord |
| `Uncapturable` | `false` | Nikt nie może go złapać. |
| `CapturableAtHealthPercent` | `15` | Można go złapać dopiero przy tej części zdrowia lub mniejszej. |
| `DisableAI` | `false` | Stoi w miejscu. |
| `SpawnScale` | `1` | Jego rozmiar |
| `DamageTakenMultiplier` | `1` | Ile obrażeń otrzymuje. `0.5` to połowa. |
| `DamageDealtMultiplier` | `1` | Ile obrażeń zadaje |
| `DisableStatuses` | brak | Efekty, które na niego nie działają, na przykład `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Nie liczy obrażeń. `Default` trafia wtedy do wszystkich online. |
| `Rewards` | brak | Co dostają gracze |

## Nagrody {#rewards}

Gdy boss zginie lub zostanie złapany, każdy gracz, który zadał obrażenia, zajmuje miejsce w rankingu. PalDefender szuka nagrody dla tego miejsca, na przykład `"1"`, a jeśli jej nie ma, bierze `"Default"`. Kto do tego czasu wyszedł, nie dostaje nic.

![Zaczyna się walka z bossem](../../assets/client/boss-battle.mp4)

Jeden wpis daje dokładnie jedną rzecz:

| Wpis | Przykład |
| --- | --- |
| Przedmiot | `{ "ItemID": "Money", "Count": 5000 }` |
| Jajo | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Doświadczenie | `{ "EXP": 15000 }` |
| Punkty Technologii | `{ "TechnologyPoints": 2 }` |
| Punkty Starożytnej Technologii | `{ "AncientTechnologyPoints": 1 }` |

- Zamiast liczby działa też zakres: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` daje wpis w 30 na 100 przypadków, losowane osobno dla każdego gracza.

## Losowe łupy {#pools}

`Drops` losuje każdy wpis osobno. Dzięki `Pools` nagroda może też wybierać z grupy:

```json
"1": {
    "Drops": [ { "ItemID": "Money", "Count": 10000 } ],
    "Pools": [
        {
            "Mode": "OneOf",
            "Chance": 35,
            "Entries": [
                { "ItemID": "AncientArmor", "Weight": 5 },
                { "ItemID": "AncientHelmet", "Weight": 5 },
                { "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Weight": 1 }
            ]
        },
        {
            "Mode": "Pick",
            "Rolls": 2,
            "Unique": false,
            "Entries": [
                { "ItemID": "Money", "Count": 5000, "Weight": 3 },
                { "ItemID": "AssaultRifleBullet", "Count": 100, "Weight": 1 }
            ]
        }
    ]
}
```

| `Mode` | Co daje |
| --- | --- |
| `OneOf` | Jeden wpis. `Weight` mówi, jak prawdopodobny jest każdy z nich: 5 wypada pięć razy częściej niż 1. |
| `Pick` | Tyle wpisów, ile podaje `Rolls`, według `Weight`. Z `"Unique": false` ten sam może wypaść więcej niż raz. |
| `All` | Każdy wpis |
| `Independent` | Każdy wpis według własnego `Chance` |

`Chance` grupy mówi, jak często grupa w ogóle coś daje. Bez tego zawsze. Wpis może też mieć własne `Unique`, na przykład dla pieniędzy, które mogą wypaść dwa razy w grupie, gdzie nic innego się nie powtarza.

## Sprawdź to {#check}

- Najpierw wypróbuj szablon: `/givemepal_j ArenaAnubis`
- Log podaje błędy, a także pola, które w danym miejscu nic nie robią, na przykład `Weight` w `Drops`.
- `HealthMultiplier` i `HPMultiplier` już nie istnieją. Ustaw `HP` w szablonie.
- Boss pada zbyt szybko? Najpierw zwiększ `HP`, potem zmniejsz `DamageTakenMultiplier`.
