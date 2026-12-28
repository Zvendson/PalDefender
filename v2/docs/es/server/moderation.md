# Jugadores y moderación

Baneos, advertencias, denuncias, la lista blanca, los nombres y el chat. Todo funciona en la [ventana](../client/moderation.md), con [comandos](commands.md) y a través de la [REST API](../api/index.md).

## Baneos {#bans}

![Quién está baneado y hasta cuándo](../../assets/client/bans.png)

- Un baneo es para siempre o termina después del tiempo que elijas: `/tempban <player> 7d Griefing`
- El jugador lee el motivo y el final cuando intenta entrar.
- Un baneo de IP también deja fuera a todos los que comparten esa dirección, como una familia. Es preferible banear la cuenta.
- Los baneos están en `PalDefender/Banlist.json`. Un baneo caducado se queda ahí como inactivo.

## Advertencias y notas {#warnings}

Una advertencia se muestra al jugador, al momento o la próxima vez que entre. Una nota es solo para los admins. Ambas se quedan en el perfil del jugador.

Un servidor puede actuar por su cuenta tras cierto número de advertencias:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Aquí la segunda advertencia expulsa y la tercera banea durante un día. `0` lo desactiva. Una advertencia que retiras deja de contar.

## Reportes {#reports}

Cualquier jugador puede escribir `/report <player> <reason>` en el chat: una vez por minuto y con tres denuncias abiertas como máximo. Los admins las ven en *Moderación* y reciben un aviso. `allowPlayerReports` lo desactiva.

![La denuncia de un jugador](../../assets/client/moderation.png)

## Lista blanca {#whitelist}

Con `useWhitelist` activado, solo pueden entrar los jugadores de la lista. Una entrada es un UserId, una dirección IP o un rango como `192.0.2.*`. `whitelistMessage` es lo que leen los demás: pon ahí tu Discord.

![La lista blanca](../../assets/client/whitelist.png)

!!! tip "No te quedes fuera"
    Añádete a la lista antes de activarla.

## Nombres {#names}

| Ajuste | Qué hace |
| --- | --- |
| `bannedNames` | Los jugadores que tienen uno de estos textos en su nombre no pueden entrar. |
| `reservedNames` | Nombres que nadie puede tener, como `Admin` o `Moderator`. También cuentan los parecidos, como `Adm1n`. `*` representa cualquier cosa. Los admins con un rol pueden usarlos. |
| `uniquePlayerNames` | No hay dos jugadores con el mismo nombre. El segundo recibe un número. |

A nadie se le impide entrar por un nombre reservado: pasa a llamarse `Player` y un número. Los nombres `PalDefender` y `SYSTEM` siempre están ocupados.

## Chat {#chat}

- **Mensajes privados**: `/w <player> <message>` y `/r <message>`. Los admins pueden leerlos en el historial. `allowWhispers` los desactiva.
- **Quién recibe una línea**: Palworld envía cada línea a todos los juegos y solo la oculta allí. Con `hideChatFromOthers`, el chat del gremio, el chat cercano y los mensajes privados llegan solo a sus destinatarios.
- **Palabras**: un mensaje con una de las `bannedChatWords` no se envía.
- **El nombre de PalDefender**: `chatSenderName` es el nombre con el que escribe.
- **El chat en la ventana**: `shareChatHistory` permite a todos los jugadores que tienen el cliente leer el chat global anterior.

## ¿Expulsado sin motivo? {#false}

El lag y otros mods pueden parecer trampas. Si se pilla a un jugador una y otra vez aunque juega limpio:

1. Mira en *Jugadores sospechosos* o en el registro qué comprobación ha sido.
2. Busca su interruptor en los [ajustes](settings.md#checks) y desactívala, o haz menos estricto su límite.
3. Cuéntanoslo en [Discord](https://discord.gg/bdTxPbwSEW), con las líneas del registro.
