# RCON

PalDefender agrega sus [comandos](commands.md) al RCON del juego. Funciona cualquier programa de RCON.

## Actívala {#turn-it-on}

RCON es parte del propio Palworld. En `PalWorldSettings.ini`, pon `RCONEnabled=True`, elige un `AdminPassword` y reinicia el servidor. El puerto es `25575`, a menos que cambies `RCONPort`.

!!! danger "Nunca abras el puerto RCON a internet"
    RCON no está cifrado, y quien conozca la contraseña puede hacer todo. Úsalo en la propia máquina, en tu red doméstica o por medio de una VPN.

## Úsalo {#use-it}

- Envía los comandos sin la barra diagonal: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` muestra todos los comandos y cuántas palabras necesita cada uno.
- Cada comando envía exactamente una respuesta. `version` y algunos otros responden en JSON.
- RCON puede hacer todo. Los roles solo cuentan en el chat, la ventana y la REST API.

## Letras que llegan dañadas {#base64}

Algunos programas de RCON dañan letras como `ä`, `я` o `漢`. Envía esos comandos como Base64. PalDefender lo reconoce solo y también responde en Base64. Los comandos normales siguen funcionando al mismo tiempo.

`RCONbase64` casi nunca hace falta: es para programas que envían en Base64 textos muy cortos que no son comandos.

## Mejor: la REST API {#better-the-rest-api}

Para tus propias herramientas, la [REST API](../api/index.md) es la mejor opción. Tiene un token para cada programa, permisos y respuestas que un programa puede leer.
