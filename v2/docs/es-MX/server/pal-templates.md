# Plantillas de Pal

Una plantilla describe un Pal en un archivo: su especie, nivel, habilidades, habilidades pasivas y más. Úsala para darlo, hacerlo aparecer, ponerlo en un huevo o como jefe de una [invocación](summons.md).

!!! tip "Más fácil que a mano"
    [paldeck.cc/creator](https://paldeck.cc/creator) crea estos archivos por ti. En la ventana, el diálogo *Dar un Pal* hace lo mismo sin ningún archivo.

## Cómo usarla {#use}

1. Guarda el archivo en `PalDefender/Pals/Templates`, por ejemplo como `ArenaAnubis.json`. También funcionan las subcarpetas.
2. Pruébala: `/givemepal_j ArenaAnubis`
3. Úsala: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, una invocación o la [REST API](../api/index.md).

`/exportpals <player>` guarda los Pals de un jugador como plantillas, un buen comienzo para las tuyas.

## Un ejemplo pequeño {#example}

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

Solo se necesita `PalID`. Todo lo que omitas recibe el valor predeterminado del juego.

## Todos los campos {#fields}

| Campo | Qué es |
| --- | --- |
| `PalID` | El [ID del Pal](https://paldeck.cc/pals). A menudo es distinto de su nombre. |
| `UniqueNPCID` | El ID de un NPC, para hacer aparecer uno |
| `Nickname` | Un nombre propio |
| `SkinId` | Un aspecto. `/getskinids` los muestra. |
| `Gender` | `Male`, `Female` o `None` |
| `Level`, `Exp` | Nivel y experiencia |
| `Shiny` | `true` lo convierte en un Pal raro |
| `PartnerSkillLevel` | Nivel de la habilidad de compañero, al menos 1 |
| `CondensedPals` | Cuántos Pals se condensaron en él |
| `FriendshipPoints` | Su confianza |
| `HP`, `SP`, `MP`, `Shield` | Salud, energía, maná y escudo. `HP` también es la salud máxima de un Pal que haces aparecer. |
| `Hunger`, `MaxHunger`, `SAN` | Comida y cordura |
| `CraftSpeed`, `Support` | Velocidad de trabajo y apoyo |
| `PalSouls` | Almas: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talentos: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | Las [habilidades](https://paldeck.cc/skills) que usa |
| `LearntSkills` | Otras habilidades que conoce |
| `Passives` | Sus [habilidades pasivas](https://paldeck.cc/passives), cuatro en el juego normal |
| `ExtraWorkSuitabilities` | Niveles de trabajo adicionales, como `"Mining": 2` |
| `DisableWorkPreferences` | Una lista de trabajos que no hace |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Los tipos de trabajo son `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## ¿No funciona? {#help}

- El archivo debe ser JSON válido: sin comentarios y sin coma después de la última entrada.
- Revisa los ID letra por letra.
- El registro dice qué está mal en el archivo.
