# Шаблоны Палов

Шаблон описывает одного Пала в файле: вид, уровень, навыки, пассивные навыки и другое. По нему можно выдать Пала, создать его, поместить в яйцо или сделать боссом [призыва](summons.md).

!!! tip "Проще, чем вручную"
    [paldeck.cc/creator](https://paldeck.cc/creator) создаёт эти файлы за вас. В окне то же самое делает диалог *Выдать Пала*, вообще без файла.

## Как использовать {#use}

1. Сохраните файл в `PalDefender/Pals/Templates`, например как `ArenaAnubis.json`. Вложенные папки тоже работают.
2. Проверьте его: `/givemepal_j ArenaAnubis`
3. Используйте его: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, призыв или [REST API](../api/index.md).

`/exportpals <player>` сохраняет Палов игрока как шаблоны: хорошая основа для ваших собственных.

## Небольшой пример {#example}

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

Обязателен только `PalID`. Всё, что вы не указали, берётся из игры по умолчанию.

## Все поля {#fields}

| Поле | Что это |
| --- | --- |
| `PalID` | [Id этого Пала](https://paldeck.cc/pals). Он часто отличается от имени. |
| `UniqueNPCID` | Id NPC, если нужно создать NPC |
| `Nickname` | Собственное имя |
| `SkinId` | Скин. Список показывает `/getskinids`. |
| `Gender` | `Male`, `Female` или `None` |
| `Level`, `Exp` | Уровень и опыт |
| `Shiny` | `true` делает его Палом удачи |
| `PartnerSkillLevel` | Уровень навыка напарника, не меньше 1 |
| `CondensedPals` | Сколько Палов в него уплотнили |
| `FriendshipPoints` | Его доверие |
| `HP`, `SP`, `MP`, `Shield` | Здоровье, выносливость, мана и щит. `HP` — это и максимальное здоровье созданного Пала. |
| `Hunger`, `MaxHunger`, `SAN` | Сытость и рассудок |
| `CraftSpeed`, `Support` | Скорость работы и поддержка |
| `PalSouls` | Души: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Таланты: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | [Навыки](https://paldeck.cc/skills), которые он использует |
| `LearntSkills` | Другие навыки, которые он знает |
| `Passives` | Его [пассивные навыки](https://paldeck.cc/passives), в обычной игре четыре |
| `ExtraWorkSuitabilities` | Дополнительные уровни работы, например `"Mining": 2` |
| `DisableWorkPreferences` | Список работ, которые он не выполняет |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Виды работ: `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Не работает? {#help}

- Файл должен быть правильным JSON: без комментариев и без запятой после последней записи.
- Проверьте id буква за буквой.
- Что не так с файлом, сказано в логе.
