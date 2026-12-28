# Primeros pasos

PalDefender protege tu servidor desde el primer inicio. Estos pasos toman unos diez minutos y te dan el control.

## 1. Conviértete en el dueño {#1-become-the-owner}

Mientras el servidor no tenga dueño, cada inicio muestra una contraseña de un solo uso en la consola:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

También está en el archivo `PalDefender/AdminClientOwnerPassword.txt`.

1. [Instala el PalDefender Client](../client/installation.md) en tu juego.
2. Entra a tu servidor y presiona `Insert`.
3. Escribe la contraseña. Ahora eres el dueño, y a partir de ahí tu sesión se inicia sola cuando entras.

!!! warning "No se la des a nadie"
    El primero que escriba esta contraseña se convierte en el dueño. Deja de funcionar una vez usada, y hasta entonces cada inicio crea una nueva.

¿No quieres la ventana? Inicia sesión con el `/AdminPassword` del propio juego y usa los [comandos](commands.md) en el chat. Antes agrega tu dirección IP a `adminIPs`, consulta el paso siguiente.

## 2. Revisa los ajustes {#2-look-at-the-settings}

Abre *Ajustes del servidor* en la ventana, o `PalDefender/Config.json` en un editor. Mira estos primero:

| Opción | Por qué |
| --- | --- |
| `language` | El idioma en el que PalDefender habla a tus jugadores |
| `MOTD` | Lo que leen los jugadores cuando entran |
| `shouldKickCheaters`, `shouldBanCheaters` | Lo que les pasa a los tramposos |
| `useWhitelist` | Si solo pueden entrar los jugadores de una lista |
| `adminIPs`, `useAdminWhitelist` | Desde qué direcciones IP funciona la contraseña de administrador del juego |
| `PalWebhooks` | En qué lugar de tu Discord se puede seguir lo que pasa |

La ventana guarda un cambio de inmediato. Después de un cambio en el archivo, escribe `/reloadcfg`.

![Los ajustes del servidor en la ventana](../../assets/client/server-settings.png)

## 3. Suma a tu equipo {#3-bring-in-your-staff}

En la página *Admins*, *Invitar a alguien* crea una contraseña de un solo uso para un rol. Los moderadores y los observadores tienen sus propios roles, y puedes cambiarlos o crear otros. Consulta [roles](roles.md).

## 4. Dale forma a tu mundo {#4-shape-your-world}

- Protege el punto de aparición o un mercado con una [zona](zones-and-rules.md).
- Prohíbe armas, construcciones o tecnologías con una [regla para jugadores](zones-and-rules.md#player-rules).
- Programa un jefe para el fin de semana con un [evento](events.md).
- Informa a tu Discord de lo que pasa con [webhooks](logs-and-discord.md#discord).

## 5. Aprende a dar marcha atrás {#5-know-how-to-go-back}

- Lo que los admins dan y eliminan se puede [deshacer](../client/moderation.md#undo).
- Una base que destruye un admin se puede [restaurar](bases.md).
- PalDefender no reemplaza las copias de seguridad de tu mundo. Conserva las del juego o las de tu proveedor de hosting.
