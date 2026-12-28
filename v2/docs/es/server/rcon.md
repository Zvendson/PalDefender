# RCON

PalDefender añade sus [comandos](commands.md) al RCON del juego. Sirve cualquier programa de RCON.

## Actívala {#turn-it-on}

RCON es parte del propio Palworld. En `PalWorldSettings.ini`, pon `RCONEnabled=True`, elige un `AdminPassword` y reinicia el servidor. El puerto es `25575`, salvo que cambies `RCONPort`.

!!! danger "No abras nunca el puerto de RCON a internet"
    RCON no está cifrado, y quien sabe la contraseña puede hacerlo todo. Úsalo en la propia máquina, en tu red doméstica o a través de una VPN.

## Úsalo {#use-it}

- Envía los comandos sin la barra: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` muestra todos los comandos y cuántas palabras necesita cada uno.
- Cada comando envía exactamente una respuesta. `version` y algunos otros responden en JSON.
- RCON puede hacerlo todo. Los roles solo cuentan en el chat, la ventana y la REST API.

## Letras que llegan mal {#base64}

Algunos programas de RCON estropean letras como `ä`, `я` o `漢`. Envía esos comandos en Base64. PalDefender lo reconoce por sí solo y también responde en Base64. Los comandos normales siguen funcionando al mismo tiempo.

`RCONbase64` casi nunca hace falta: es para programas que envían en Base64 textos muy cortos que no son comandos.

## Mejor: la REST API {#better-the-rest-api}

Para tus propias herramientas, la [REST API](../api/index.md) es la mejor opción. Tiene un token para cada programa, permisos y respuestas que un programa puede leer.
