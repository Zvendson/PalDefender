# Servidor

PalDefender se ejecuta dentro de tu servidor dedicado. Mira cada petición que envía el juego de un jugador y detiene lo que el propio juego dejaría pasar. Los jugadores no necesitan nada para ello.

- ¿Es tu primera vez? [Instala PalDefender](installation.md) y luego sigue los [primeros pasos](first-steps.md).
- ¿Vienes de la versión 1? Lee [qué cambia con la 2.0](upgrade.md).

## Lo que les pasa a los tramposos {#what-happens-to-cheaters}

PalDefender bloquea la trampa y la escribe en el registro. Lo que pase además depende de ti: una advertencia, una expulsión, un baneo o un baneo de IP. Lo deciden los [ajustes](settings.md#punishments); por defecto, a un tramposo se le advierte y se le expulsa, pero no se le banea.

- Cada comprobación tiene su propio interruptor. Al principio están todas activadas.
- Algunas comprobaciones solo bloquean y registran, porque el lag puede parecer una trampa: aguante, daño por encima de lo posible, pesca, Pals de otros, nombres falsificados, peticiones mal formadas, recompensas y habilidades de ataque.
- A los admins nunca se les expulsa ni banea por una trampa. Aun así se bloquea, y se avisa a los demás admins. Un rol puede permitir trampas concretas, consulta [trampas de los admins](roles.md#cheats).
- *Jugadores sospechosos*, en la ventana, muestra a quién se ha pillado y con qué.

![Jugadores sospechosos en la ventana de administración](../../assets/client/suspects.png)

## Qué comprueba PalDefender {#what-paldefender-checks}

| Área | Qué detiene |
| --- | --- |
| Objetos | Crear objetos de la nada, duplicarlos, cogerlos del inventario o de los cofres de otros |
| Pals | Estadísticas y habilidades imposibles, hacer aparecer Pals, llevarse o vender los de otros, Esferas Pal prohibidas |
| Daño | Daño y muertes falsificados, munición imposible, golpes a jugadores sin PvP |
| Movimiento | Volar sin un Pal, aguante infinito, recoger cosas desde muy lejos |
| Construcción | Desmontar las construcciones de otros, construir en el borde de una base para duplicar objetos |
| Progreso | Tecnologías sin puntos, recetas sin desbloquear, cirugía sin el médico |
| Mercado | Comprar con los objetos de otros, modificar el mercado de otro gremio |
| Identidad | Peticiones en nombre de otro jugador, cambiar el nombre a otros, entrar dos veces con una cuenta |
| Estabilidad | Peticiones con valores que hacen caer el servidor |

Los [ajustes](settings.md#checks) recogen cada comprobación con su interruptor.

## Qué más hace {#what-else-it-does}

- [Comandos](commands.md) en el chat y por RCON
- [Roles](roles.md) que dicen lo que puede hacer cada admin
- [Baneos con final, advertencias, denuncias, lista blanca y nombres](moderation.md)
- [Zonas y reglas para jugadores](zones-and-rules.md)
- [Eventos](events.md) que se ejecutan solos
- [Bases guardadas](bases.md) y una lista de las inactivas
- [Plantillas de Pals](pal-templates.md) e [invocaciones](summons.md) con recompensas para los mejores luchadores
- [Registros, historial y Discord](logs-and-discord.md)
- Guardar el mundo antes de que el servidor se detenga, también con `Ctrl+C`, `docker stop` y `systemctl stop`

## Qué envía PalDefender {#privacy}

Cada 10 segundos, PalDefender comunica a `pallink.net` que el servidor está en marcha: el id del mundo, el país del idioma del sistema, las versiones de PalDefender y de Palworld, la plataforma, el tiempo en marcha cuántos jugadores están conectados, cuántos pueden entrar como máximo y cuántos conoce. Nunca envía nombres, ids ni direcciones IP de jugadores, ni el chat ni partidas guardadas.

Los webhooks de Discord solo se usan si los configuras. Los informes de cierres inesperados se quedan en tu servidor.
