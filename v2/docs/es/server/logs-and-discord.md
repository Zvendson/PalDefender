# Registros, historial y Discord

## Archivos de registro {#logs}

PalDefender escribe en `PalDefender/Logs`. Los [ajustes](settings.md#logs) que empiezan por `log` dicen qué. Los golpes a Pals invocados van a `Logs/SummonDamage`.

## El historial {#history}

El historial guarda lo que han hecho los jugadores: entradas, chat, comandos, capturas, fabricación, construcción, muertes, comercio y lo que han hecho los admins. Léelo en la página *Historial* de la ventana. Está en `PalDefender/History.db`, una base de datos SQLite.

![El historial de un jugador](../../assets/client/history.png)

| Ajuste | Qué hace |
| --- | --- |
| `keepHistory` | Guarda el historial. |
| `keepHistoryDays` | Cuántos días. `0` es para siempre. |
| `recordPositions` | Guarda también dónde han estado los jugadores, para los recorridos y el mapa de calor. |
| `keepPositionsDays` | Cuántos días de eso. 32 jugadores en movimiento todo el día ocupan unos 6 MB al día. |

Las contraseñas se quitan de los comandos antes de escribirlos.

## Discord {#discord}

PalDefender puede escribir en canales de tu Discord.

1. En Discord, abre los ajustes del canal, luego *Integrations* («Integraciones») y *Webhooks*, y crea uno nuevo.
2. Copia su dirección.
3. Ponla en `PalWebhooks` en `Config.json`, o en *Ajustes del servidor > Webhooks de Discord* en la ventana.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Qué necesita |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` o `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

Los [demás](settings.md#webhooks) no necesitan nada más. ¿No llega nada? El registro dice por qué Discord ha rechazado un mensaje.

!!! warning "Trata la dirección como una contraseña"
    Quien la tenga puede escribir en tu canal. La ventana nunca la muestra, solo indica si está configurada.

## Cuando el servidor se cierra inesperadamente {#crashes}

PalDefender escribe una carpeta en `PalDefender/Crashes` con un `Report.txt`: qué ha fallado, las versiones, los mods cargados y las últimas líneas del registro. No incluye ids de jugadores, direcciones IP ni contraseñas.

Si necesitas ayuda, envía `Report.txt` en [Discord](https://discord.gg/bdTxPbwSEW) o [GitHub](https://github.com/Ultimeit/PalDefender/issues). `Dump.dmp` es un trozo de la memoria del servidor. Envíalo solo a personas de confianza.
