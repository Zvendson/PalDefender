# Registros, historial y Discord

## Archivos de registro {#logs}

PalDefender escribe en `PalDefender/Logs`. Los [ajustes](settings.md#logs) que empiezan con `log` dicen qué. Los golpes a Pals invocados van a `Logs/SummonDamage`.

## El historial {#history}

El historial guarda lo que hicieron los jugadores: entradas, chat, comandos, capturas, fabricación, construcción, muertes, intercambios y lo que hicieron los admins. Léelo en la página *Historial* de la ventana. Está en `PalDefender/History.db`, una base de datos SQLite.

![El historial de un jugador](../../assets/client/history.png)

| Opción | Qué hace |
| --- | --- |
| `keepHistory` | Guarda el historial. |
| `keepHistoryDays` | Cuántos días. `0` es para siempre. |
| `recordPositions` | También guarda dónde estuvieron los jugadores, para los recorridos y el mapa de calor. |
| `keepPositionsDays` | Cuántos días de eso. 32 jugadores en movimiento todo el día ocupan unos 6 MB por día. |

Las contraseñas se quitan de los comandos antes de escribirlos.

## Discord {#discord}

PalDefender puede escribir en canales de tu Discord.

1. En Discord, abre los ajustes del canal, luego *Integraciones* (en inglés, *Integrations*) y *Webhooks*, y crea uno nuevo.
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

Los [demás](settings.md#webhooks) no necesitan nada más. ¿No llega nada? El registro dice por qué Discord rechazó un mensaje.

!!! warning "Trata la dirección como una contraseña"
    Quien la tenga puede escribir en tu canal. La ventana nunca la muestra, solo indica si está configurada.

## Cuando el servidor se cae {#crashes}

PalDefender escribe una carpeta en `PalDefender/Crashes` con un `Report.txt`: qué falló, las versiones, los mods cargados y las últimas líneas del registro. Se omiten los ID de los jugadores, las direcciones IP y las contraseñas.

Para recibir ayuda, envía `Report.txt` en [Discord](https://discord.gg/bdTxPbwSEW) o [GitHub](https://github.com/Ultimeit/PalDefender/issues). `Dump.dmp` es una parte de la memoria del servidor. Envíalo solo a personas en las que confíes.
