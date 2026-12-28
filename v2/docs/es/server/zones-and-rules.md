# Zonas y reglas para jugadores

Una **zona** es una parte del mapa con sus propias reglas. Una **regla para jugadores** les prohíbe ciertas cosas, en todas partes o en algunas zonas. La forma más fácil de crear ambas es la ventana. Los archivos son para quienes prefieren editar a mano.

## Zonas {#zones}

![Una zona y sus reglas](../../assets/client/zones.png)

| Regla | Qué hace |
| --- | --- |
| *Nadie puede construir* | Lo que ya está construido allí se queda. |
| *Proteger las construcciones de los demás* | Los jugadores no pueden dañar las construcciones de otros gremios. |
| PvP | Como en el resto del servidor, prohibido aquí o permitido solo aquí. Solo importa en un servidor con PvP activado. |
| Quién puede entrar | Nadie, o solo jugadores de ciertos niveles. A los demás se les advierte, y después pierden salud o se les teletransporta fuera. |
| Mensajes | Lo que leen los jugadores al entrar y al salir. |

Cómo dibujar una se explica en la página del [mapa](../client/map.md#zones). Un servidor puede tener 100 zonas como máximo. Los jugadores que están en mazmorras o en combates de arena quedan excluidos.

Algunas ideas:

- **Un punto de aparición seguro**: nadie puede construir, PvP prohibido.
- **Una arena**: PvP solo aquí.
- **Un lugar para principiantes**: solo hasta el nivel 20.
- **Un área de eventos cerrada**: cerrada hasta que desactives la zona.

??? note "El archivo Zones.json"
    PalDefender lo vuelve a leer pocos segundos después de un cambio. Las coordenadas son las del mapa del juego. Un área con esquinas tiene `"Corners": [[x, y], [x, y], [x, y]]` en lugar de `Center` y `Radius`.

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

    - `Pvp` es `AsServer`, `Forbidden` u `OnlyHere`.
    - `Penalty` es `Damage` (quita `Percent` de la salud cada `EverySeconds`), `SendOut` (los teletransporta fuera) o `Warn`. Empieza después de `GraceSeconds`.

## Reglas para jugadores {#player-rules}

![Una regla sobre armas](../../assets/client/player-rules.png)

Una regla prohíbe una de estas cosas:

| Qué | Conviene saber |
| --- | --- |
| Construcción | Lo que los jugadores construyeron antes se queda. |
| Aprender tecnologías | Si quieres, los jugadores también pierden lo que aprendieron antes. No lo recuperan cuando desaparece la regla. |
| Luchar con armas | El arma se puede seguir disparando, pero no hace daño. |
| Sacrificar Pals | |
| Cambiar su propio nombre | |
| Cambiar el nombre de los Pals | |

En las tres primeras eliges las cosas de una lista o lo prohíbes todo. Una regla puede valer solo en algunas zonas, salvo para tecnologías y nombres. También puede excluir roles: crea un rol sin ningún permiso, solo para que algunos jugadores puedan hacer más que otros.

??? note "El archivo PlayerRules.json"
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

    - `Forbids` es `Build`, `Learn`, `Attack`, `Butcher`, `Rename` o `RenamePals`.
    - `Things` son ids, y `*` representa cualquier serie de letras. Un arma tiene un id para cada una de sus calidades.
    - `Zones` son los números de las zonas. Vacío significa en todas partes.
    - `"AlsoLearned": true` también quita las tecnologías que los jugadores aprendieron antes. Una regla así tiene que nombrar sus tecnologías.

## Reglas y admins {#bypass}

Las reglas también valen para los admins. Con `Zones.Bypass` o `Rules.Bypass`, un admin las desactiva para sí mismo con `/bypass` en el chat, y las vuelve a activar de la misma forma. Cada vez que entra, vuelven a estar activadas.
