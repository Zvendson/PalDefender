# Призывы

Призыв — это босс с местом появления, особыми способностями и наградами. PalDefender считает, кто сколько урона нанёс, и даёт лучшим бойцам то, что вы им обещали.

![Призыв из файла](../../assets/client/summon.mp4)

## В три шага {#steps}

1. Создайте [шаблон](pal-templates.md) для босса в `PalDefender/Pals/Templates`.
2. Сохраните призыв в `PalDefender/Pals/Summons`, например как `ArenaBoss.json`.
3. Запустите его командой `/summon ArenaBoss`, на странице *Творчество > Призывы* в окне или через [событие](events.md).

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

`/getpos` показывает координаты места, где вы стоите.

## Босс {#boss}

| Поле | По умолчанию | Что делает |
| --- | --- | --- |
| `PalTemplate` | нужно | Шаблон босса. `HP` из него — это здоровье босса. |
| `X`, `Y`, `Z` | нужно | Где он появляется |
| `BossBattleName` | имя Пала | Его имя в сообщениях, логе и Discord |
| `Uncapturable` | `false` | Никто не может его поймать. |
| `CapturableAtHealthPercent` | `15` | Его можно поймать, только когда у него осталось не больше этого процента здоровья. |
| `DisableAI` | `false` | Он стоит на месте. |
| `SpawnScale` | `1` | Его размер |
| `DamageTakenMultiplier` | `1` | Сколько урона он получает. `0.5` — половина. |
| `DamageDealtMultiplier` | `1` | Сколько урона он наносит |
| `DisableStatuses` | нет | Эффекты, которые на него не действуют, например `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Не считает урон. Тогда `Default` получают все, кто в сети. |
| `Rewards` | нет | Что получают игроки |

## Награды {#rewards}

Когда босс убит или пойман, каждый игрок, который нанёс урон, получает место в рейтинге. PalDefender ищет награду за это место, например `"1"`, а если её нет, берёт `"Default"`. Тот, кто к этому времени вышел, ничего не получает.

![Начинается битва с боссом](../../assets/client/boss-battle.mp4)

Одна запись даёт ровно что-то одно:

| Запись | Пример |
| --- | --- |
| Предмет | `{ "ItemID": "Money", "Count": 5000 }` |
| Яйцо | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Опыт | `{ "EXP": 15000 }` |
| Очки технологий | `{ "TechnologyPoints": 2 }` |
| Очки древних технологий | `{ "AncientTechnologyPoints": 1 }` |

- Вместо числа можно указать диапазон: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` выдаёт запись в 30 случаях из 100, отдельно для каждого игрока.

## Случайная добыча {#pools}

`Drops` разыгрывает каждую запись отдельно. С `Pools` награда может ещё и выбирать из группы:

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

| `Mode` | Что даёт |
| --- | --- |
| `OneOf` | Одну запись. `Weight` задаёт вероятность каждой: 5 выпадает в пять раз чаще, чем 1. |
| `Pick` | Столько записей, сколько указано в `Rolls`, с учётом `Weight`. С `"Unique": false` одна и та же может выпасть несколько раз. |
| `All` | Все записи |
| `Independent` | Каждую запись с её собственным `Chance` |

`Chance` группы определяет, как часто она вообще что-то даёт. Без него — всегда. У записи может быть и свой `Unique`, например для денег, которые могут выпасть дважды в группе, где больше ничего не повторяется.

## Проверка {#check}

- Сначала проверьте шаблон: `/givemepal_j ArenaAnubis`
- Лог называет ошибки, а также поля, которые на своём месте ничего не делают, например `Weight` в `Drops`.
- `HealthMultiplier` и `HPMultiplier` больше нет. Задайте `HP` в шаблоне.
- Босса побеждают слишком быстро? Сначала увеличьте `HP`, затем уменьшите `DamageTakenMultiplier`.
