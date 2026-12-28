# Jugadores y moderación

Baneos, advertencias, reportes, la lista blanca, los nombres y el chat. Todo funciona en la [ventana](../client/moderation.md), con [comandos](commands.md) y por la [REST API](../api/index.md).

## Baneos {#bans}

![Quién está baneado y hasta cuándo](../../assets/client/bans.png)

- Un baneo es para siempre, o termina después del tiempo que elijas: `/tempban <player> 7d Griefing`
- El jugador lee el motivo y cuándo termina al intentar entrar.
- Un baneo de IP también deja fuera a todos los demás que usan la misma dirección, como una familia. Es mejor banear la cuenta.
- Los baneos están en `PalDefender/Banlist.json`. Un baneo que venció se queda ahí como inactivo.

## Advertencias y notas {#warnings}

Una advertencia se le muestra al jugador, de inmediato o la próxima vez que entre. Una nota es solo para los admins. Ambas se quedan en el perfil del jugador.

Un servidor puede actuar por sí solo después de cierto número de advertencias:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Aquí la segunda advertencia expulsa, y la tercera banea por un día. `0` lo desactiva. Una advertencia que retiras ya no cuenta.

## Reportes {#reports}

Cualquier jugador puede escribir `/report <player> <reason>` en el chat: una vez por minuto, y con tres reportes abiertos como máximo. Los admins los ven en *Moderación* y reciben un aviso. `allowPlayerReports` lo desactiva.

![El reporte de un jugador](../../assets/client/moderation.png)

## Lista blanca {#whitelist}

Con `useWhitelist` activado, solo pueden entrar los jugadores de la lista. Una entrada es un UserId, una dirección IP o un rango como `192.0.2.*`. `whitelistMessage` es lo que leen los demás: pon ahí tu Discord.

![La lista blanca](../../assets/client/whitelist.png)

!!! tip "No te quedes fuera"
    Ponte en la lista antes de activarla.

## Nombres {#names}

| Opción | Qué hace |
| --- | --- |
| `bannedNames` | Los jugadores con un texto así en su nombre no pueden entrar. |
| `reservedNames` | Nombres que nadie puede tener, como `Admin` o `Moderator`. También cuentan los parecidos, como `Adm1n`. `*` representa cualquier cosa. Los admins con un rol pueden usarlos. |
| `uniquePlayerNames` | No hay dos jugadores con el mismo nombre. El segundo recibe un número. |

A nadie se le impide entrar por un nombre reservado: se le llama `Player` y un número. Los nombres `PalDefender` y `SYSTEM` siempre están ocupados.

## Chat {#chat}

- **Mensajes privados**: `/w <player> <message>` y `/r <message>`. Los admins pueden leerlos en el historial. `allowWhispers` los desactiva.
- **Quién recibe una línea**: Palworld envía cada línea a todos los juegos y solo la oculta ahí. Con `hideChatFromOthers`, el chat de gremio, el chat cercano y los mensajes privados solo llegan a sus destinatarios.
- **Palabras**: un mensaje con una de las `bannedChatWords` no se envía.
- **El nombre de PalDefender**: `chatSenderName` es el nombre con el que escribe.
- **El chat en la ventana**: `shareChatHistory` permite que cualquier jugador que tenga el cliente lea los mensajes anteriores del chat global.

## ¿Expulsado sin motivo? {#false}

El lag y otros mods pueden parecer trampas. Si se detecta a un jugador una y otra vez aunque juegue limpio:

1. Mira en *Jugadores sospechosos* o en el registro qué comprobación fue.
2. Busca su interruptor en los [ajustes](settings.md#checks) y desactívala, o haz menos estricto su límite.
3. Cuéntanoslo en [Discord](https://discord.gg/bdTxPbwSEW), con las líneas del registro.
