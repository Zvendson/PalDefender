# Servidor

PalDefender funciona dentro de tu servidor dedicado. Mira cada solicitud que envía el juego de un jugador y detiene lo que el propio juego dejaría pasar. Los jugadores no necesitan nada para ello.

- ¿Es tu primera vez? [Instala PalDefender](installation.md) y luego sigue los [primeros pasos](first-steps.md).
- ¿Vienes de la versión 1? Lee [lo que cambia con la 2.0](upgrade.md).

## Lo que les pasa a los tramposos {#what-happens-to-cheaters}

PalDefender bloquea la trampa y la escribe en el registro. Qué más pasa depende de ti: una advertencia, una expulsión, un baneo o un baneo de IP. Los [ajustes](settings.md#punishments) lo deciden, y de forma predeterminada a un tramposo se le advierte y se le expulsa, pero no se le banea.

- Cada comprobación tiene su propio interruptor. Al principio todas están activadas.
- Algunas comprobaciones solo bloquean y registran, porque el lag puede parecer una trampa: energía, daño por encima de lo posible, pesca, Pals de otros, nombres falsificados, solicitudes mal formadas, recompensas y habilidades de ataque.
- A los admins nunca se les expulsa ni se les banea por una trampa. Aun así se detiene, y se avisa a los demás admins. Un rol puede permitir trampas específicas, consulta [trampas de los admins](roles.md#cheats).
- *Jugadores sospechosos* en la ventana muestra a quién se descubrió y con qué.

![Jugadores sospechosos en la ventana de administración](../../assets/client/suspects.png)

## Lo que comprueba PalDefender {#what-paldefender-checks}

| Área | Qué detiene |
| --- | --- |
| Objetos | Crear objetos de la nada, duplicarlos, sacarlos del inventario o de los cofres de otros |
| Pals | Estadísticas y habilidades imposibles, hacer aparecer Pals, tomar o vender los de otros, Pal Spheres prohibidas |
| Daño | Daño y muertes falsificados, munición imposible, golpes a jugadores sin PvP |
| Movimiento | Volar sin un Pal, energía infinita, recoger cosas desde muy lejos |
| Construcción | Desmontar las construcciones de otros, construir en el borde de una base para duplicar objetos |
| Progreso | Tecnologías sin puntos, recetas que no están desbloqueadas, cirugía sin el médico |
| Mercado | Comprar con los objetos de otros, cambiar el mercado de otro gremio |
| Identidad | Solicitudes en nombre de otro jugador, cambiar el nombre de otros, entrar dos veces con una cuenta |
| Estabilidad | Solicitudes con valores que hacen caer el servidor |

Los [ajustes](settings.md#checks) muestran cada comprobación con su interruptor.

## Qué más hace {#what-else-it-does}

- [Comandos](commands.md) en el chat y por RCON
- [Roles](roles.md) que dicen lo que puede hacer cada admin
- [Baneos con fecha de fin, advertencias, reportes, lista blanca y nombres](moderation.md)
- [Zonas y reglas para jugadores](zones-and-rules.md)
- [Eventos](events.md) que se ejecutan solos
- [Bases guardadas](bases.md) y una lista de las inactivas
- [Plantillas de Pal](pal-templates.md) e [invocaciones](summons.md) con recompensas para los mejores luchadores
- [Registros, historial y Discord](logs-and-discord.md)
- Guardar el mundo antes de que se detenga el servidor, también con `Ctrl+C`, `docker stop` y `systemctl stop`

## Lo que PalDefender envía hacia afuera {#privacy}

Cada 10 segundos, PalDefender le informa a `pallink.net` que el servidor está en funcionamiento: el ID del mundo, el país del idioma del sistema, las versiones de PalDefender y de Palworld, la plataforma, el tiempo en funcionamiento, cuántos jugadores están en línea, cuántos pueden entrar como máximo y cuántos conoce. Nunca envía nombres, ID ni direcciones IP de jugadores, ni el chat ni las partidas guardadas.

Los webhooks de Discord solo se usan cuando los configuras. Los informes de caídas se quedan en tu servidor.
