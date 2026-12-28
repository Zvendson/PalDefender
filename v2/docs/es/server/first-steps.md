# Primeros pasos

PalDefender protege tu servidor desde el primer inicio. Estos pasos llevan unos diez minutos y te dan el control.

## 1. Hazte propietario {#1-become-the-owner}

Mientras el servidor no tiene propietario, en cada inicio muestra una contraseña de un solo uso en la consola:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

También está en el archivo `PalDefender/AdminClientOwnerPassword.txt`.

1. [Instala el PalDefender Client](../client/installation.md) en tu juego.
2. Entra en tu servidor y pulsa `Insert`.
3. Introduce la contraseña. Ahora eres el propietario y, a partir de entonces, tu sesión se inicia sola al entrar.

!!! warning "No se la des a nadie"
    El primero que introduce esta contraseña se convierte en propietario. Deja de valer en cuanto se usa; hasta entonces, cada inicio crea una nueva.

¿No quieres la ventana? Inicia sesión con el propio `/AdminPassword` del juego y usa los [comandos](commands.md) en el chat. Añade antes tu dirección IP a `adminIPs`, como se explica en el siguiente paso.

## 2. Revisa los ajustes {#2-look-at-the-settings}

Abre *Ajustes del servidor* en la ventana, o `PalDefender/Config.json` en un editor. Mira primero estos:

| Ajuste | Por qué |
| --- | --- |
| `language` | El idioma en el que PalDefender habla a tus jugadores |
| `MOTD` | Lo que leen los jugadores al entrar |
| `shouldKickCheaters`, `shouldBanCheaters` | Lo que les pasa a los tramposos |
| `useWhitelist` | Si solo pueden entrar los jugadores de una lista |
| `adminIPs`, `useAdminWhitelist` | Desde qué direcciones IP funciona la contraseña de admin del juego |
| `PalWebhooks` | Qué canales de Discord reciben los mensajes |

La ventana guarda los cambios al momento. Después de un cambio en el archivo, escribe `/reloadcfg`.

![Los ajustes del servidor en la ventana](../../assets/client/server-settings.png)

## 3. Incorpora a tu equipo {#3-bring-in-your-staff}

En la página *Admins*, *Invitar a alguien* crea una contraseña de un solo uso para un rol. Los moderadores y los observadores tienen sus propios roles, y puedes cambiarlos o crear otros nuevos. Consulta [roles](roles.md).

## 4. Da forma a tu mundo {#4-shape-your-world}

- Protege el punto de aparición o un mercado con una [zona](zones-and-rules.md).
- Prohíbe armas, construcciones o tecnologías con una [regla para jugadores](zones-and-rules.md#player-rules).
- Planea un jefe para el fin de semana con un [evento](events.md).
- Haz que Discord se entere de lo que pasa con [webhooks](logs-and-discord.md#discord).

## 5. Aprende a dar marcha atrás {#5-know-how-to-go-back}

- Lo que los admins dan y eliminan se puede [deshacer](../client/moderation.md#undo).
- Una base destruida por un admin se puede [restaurar](bases.md).
- PalDefender no sustituye a las copias de seguridad de tu mundo. Conserva las del juego o las de tu proveedor.
