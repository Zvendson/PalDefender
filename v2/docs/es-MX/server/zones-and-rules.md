# Zonas y reglas para jugadores

Una **zona** es una parte del mapa con sus propias reglas. Una **regla para jugadores** les prohíbe ciertas cosas a los jugadores, en todas partes o en algunas zonas. La forma más fácil de crear ambas es la ventana. Los archivos son para quienes prefieren editar a mano.

## Zonas {#zones}

![Una zona y sus reglas](../../assets/client/zones.png)

| Regla | Qué hace |
| --- | --- |
| *Nadie puede construir* | Lo que ya está ahí se queda. |
| *Proteger las construcciones de los demás* | Los jugadores no pueden dañar las construcciones de otros gremios. |
| PvP | Como en el resto del servidor, prohibido aquí o permitido solo aquí. Solo importa en un servidor con PvP activado. |
| Quién puede entrar | Nadie, o solo jugadores de ciertos niveles. A los demás se les advierte, y luego pierden salud o se les teletransporta afuera. |
| Mensajes | Lo que leen los jugadores al entrar y al salir. |

La página sobre el [mapa](../client/map.md#zones) explica cómo dibujar una. Un servidor tiene 100 zonas como máximo. No se aplican a los jugadores en mazmorras y combates de arena.

Algunas ideas:

- **Un punto de aparición seguro**: nadie puede construir, PvP prohibido.
- **Una arena**: PvP solo aquí.
- **Un lugar para principiantes**: solo hasta el nivel 20.
- **Un área de eventos cerrada**: cerrada hasta que desactives la zona.

??? note "El archivo Zones.json"
    PalDefender lo vuelve a leer unos segundos después de un cambio. Las coordenadas son las del mapa del juego. Un área con esquinas tiene `"Corners": [[x, y], [x, y], [x, y]]` en lugar de `Center` y `Radius`.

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
    - `Penalty` es `Damage` (quita `Percent` de la salud cada `EverySeconds`), `SendOut` (teletransporta afuera) o `Warn`. Empieza después de `GraceSeconds`.

## Reglas para jugadores {#player-rules}

![Una regla sobre armas](../../assets/client/player-rules.png)

Una regla prohíbe una de estas cosas:

| Qué | Es bueno saberlo |
| --- | --- |
| Construcción | Lo que los jugadores construyeron antes se queda. |
| Aprender tecnologías | Si quieres, los jugadores también pierden lo que aprendieron antes. No lo recuperan cuando se quita la regla. |
| Pelear con armas | El arma todavía se puede disparar, pero no hace daño. |
| Sacrificar Pals | |
| Cambiar su propio nombre | |
| Cambiar el nombre de los Pals | |

Para las tres primeras eliges las cosas de una lista, o prohíbes todo. Una regla puede valer solo en algunas zonas, excepto para tecnologías y nombres. También puede excluir roles: crea un rol sin ningún permiso, solo para que algunos jugadores puedan hacer más que otros.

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
    - `Things` son ID, y `*` representa cualquier serie de letras. Un arma tiene un ID para cada una de sus calidades.
    - `Zones` son los números de las zonas. Vacío significa en todas partes.
    - `"AlsoLearned": true` también quita las tecnologías que los jugadores aprendieron antes. Una regla así tiene que nombrar sus tecnologías.

## Reglas y admins {#bypass}

Las reglas también valen para los admins. Con `Zones.Bypass` o `Rules.Bypass`, un admin las desactiva para sí mismo con `/bypass` en el chat, y las vuelve a activar de la misma manera. Cada vez que entra, vuelven a estar activadas.
