# Preguntas frecuentes

## General {#general}

??? question "¿Mis jugadores tienen que instalar algo?"
    No. PalDefender funciona en el servidor. Los jugadores entran como siempre, en Steam, Xbox, PlayStation y Mac. Solo los admins que quieren la ventana instalan el cliente.

??? question "¿Versión 1.10.2 o versión 2?"
    Usa la 1.10.2 si tu servidor simplemente tiene que funcionar. Usa la versión 2 si quieres la ventana de administración, los roles o los eventos y no te molestan los errores.

??? question "¿Cuánto cuesta?"
    Nada. Si te gusta, puedes apoyarnos en [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "¿Funciona con el juego cruzado?"
    Sí. PalDefender trata igual a los jugadores de todas las plataformas. La única diferencia: solo se puede dar un rol a una cuenta si el jugador es de Steam. Todos los demás usan una contraseña de un solo uso o una contraseña propia.

??? question "¿Funciona en el modo de un jugador, o cuando soy anfitrión desde el juego?"
    No. Necesita un servidor dedicado.

??? question "¿Hace más lento el servidor?"
    No deberías notarlo. El historial y los archivos se escriben en paralelo al juego, así que el servidor no espera al disco. Solo los registros detallados, como `logAllDamage`, escriben mucho.

??? question "¿Funciona con UE4SS y otros mods?"
    Sí, PalDefender funciona junto con UE4SS en Windows. Si algo falla, primero ejecuta el servidor solo con PalDefender y luego agrega los mods uno por uno.

??? question "¿PalDefender recopila datos?"
    Nos informa que un servidor está en funcionamiento, con sus versiones y el número de jugadores. Nunca envía nombres, ID, direcciones IP ni chat. Consulta [lo que envía](server/index.md#privacy).

## Instalación {#installing}

??? question "¿Cómo sé que está funcionando?"
    La consola muestra `PalDefender Anti Cheat v2.0.0 loaded!`, y hay una carpeta `PalDefender` junto al programa del servidor.

??? question "La carpeta PalDefender no está."
    En Windows, revisa que ambos archivos, `PalDefender.dll` y `d3d9.dll`, estén en `Pal/Binaries/Win64` y que ningún antivirus los haya quitado. En Linux, revisa la ruta completa en `LD_PRELOAD` y que el servidor pueda escribir en `Pal/Binaries/Linux`.

??? question "El servidor se cae al iniciar."
    1. Quita todos los demás mods y vuelve a intentarlo.
    2. Revisa que PalDefender sea la versión más reciente y que corresponda a la versión del juego.
    3. En Windows, instala el [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Cambia el nombre de la carpeta `PalDefender` e inicia de nuevo. Si ahora funciona, el motivo era uno de tus archivos.
    5. Pregunta en [Discord](https://discord.gg/bdTxPbwSEW), con `Report.txt` de `PalDefender/Crashes`.

??? question "Palworld se actualizó. ¿Y ahora qué?"
    Busca una versión nueva de PalDefender antes de actualizar el servidor. Una versión vieja puede no iniciar con un juego nuevo, y de forma predeterminada el servidor entonces se detiene en lugar de funcionar sin protección. El cliente también necesita una versión nueva.

??? question "Mi proveedor de hosting no me deja subir archivos DLL."
    Pregunta a su soporte si permiten mods. Con nuestro [socio](partnerships.md) puedes acceder a todos los archivos de tu servidor.

## Admins y roles {#admins}

??? question "Perdí la primera contraseña del dueño."
    Mientras el servidor no tenga dueño, cada inicio crea una nueva. Mira en la consola, en el registro o en `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Otra persona se convirtió en dueño, o perdí mi clave."
    Detén el servidor, elimina al dueño equivocado o anterior en `Admins` dentro de `PalDefender/AdminClient.json` e inícialo. Sin dueño, el servidor crea una nueva contraseña de un solo uso.

??? question "Mis comandos de admin se rechazan por una lista blanca."
    La contraseña de administrador del juego solo funciona desde las direcciones de `adminIPs`. Agrega la tuya en `Config.json` y escribe `/reloadcfg` por RCON, o reinicia. También puedes desactivar `useAdminWhitelist`, pero entonces cualquiera que descubra la contraseña es admin. Es mejor que te des un [rol](server/roles.md).

??? question "¿Un admin que no tiene el cliente puede usar comandos?"
    Sí. Con un rol, escribe comandos en el chat. Si el rol pide una contraseña, inicia sesión con `/login`.

??? question "¿Por qué un comando dice que mi rol no lo permite?"
    Cada comando necesita un permiso. La [lista de comandos](server/commands.md) dice cuál, y el dueño puede marcarlo en tu rol.

??? question "¿Qué ID uso para un jugador?"
    El UserId, como `steam_76561190000000000`. `/iwantplayerlist` muestra los ID en la lista de jugadores del juego. En la ventana solo haces clic en el nombre.

## Trampas y baneos {#cheats}

??? question "Baneé a alguien por error."
    Quita el baneo en la página *Baneos*, o escribe `/unban <player>`. Para un baneo de IP, escribe `/unbanip <address>`.

??? question "Me baneé a mí mismo."
    Quita el baneo por RCON, o detén el servidor y elimina tu entrada en `PalDefender/Banlist.json`.

??? question "Se expulsó a un jugador honesto."
    El lag y los mods pueden parecer trampas. Mira qué se detectó, y desactiva esa comprobación o hazla menos estricta, consulta [expulsado sin motivo](server/moderation.md#false). Por favor, cuéntanos lo que pasó.

??? question "¿Cómo hago para solo vigilar, sin castigar a nadie?"
    Desactiva `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` y `shouldIPBanCheaters`. PalDefender sigue bloqueando las trampas y las escribe en el registro.

??? question "¿Cómo lo pruebo?"
    Escribe `/imcheater`. Muestra lo que tu servidor hace con un tramposo. Si eres admin, solo recibes un aviso.

??? question "¿También se detecta a los admins?"
    La trampa se detiene, pero las comprobaciones nunca expulsan ni banean a los admins. Se avisa a los demás admins. A un rol se le pueden permitir trampas específicas, consulta [trampas de los admins](server/roles.md#cheats).

## El mundo {#world}

??? question "Se destruyó una base. ¿Puedo recuperarla?"
    Si la destruyó un admin: sí, con [un clic](server/bases.md#put-back). Si fue una invasión o los propios jugadores: solo si alguien la había guardado antes. De lo contrario, necesitas una copia de seguridad del mundo.

??? question "¿Puedo mover una base?"
    Sí. Guárdala, coloca una [copia](server/bases.md#copy) en el lugar nuevo y destruye la anterior. Los Pals no vienen con una copia.

??? question "¿Cómo prohíbo una tecnología o un arma?"
    Con una [regla para jugadores](server/zones-and-rules.md#player-rules).

??? question "¿Por qué no se ejecuta mi evento?"
    Mira la lista en la página *Eventos*: dice cuándo se ejecuta la próxima vez y qué resultó de la última. Muchas veces había muy pocos jugadores en línea, o el evento ya terminó. *Ejecutar ahora* lo prueba.

??? question "La hora de mi evento está mal."
    En la ventana escribes la hora de tu propia PC. En el archivo `Events.json`, una hora diaria sigue el reloj del servidor, que a menudo está en UTC.

??? question "Mi plantilla de Pal o mi invocación no funciona."
    El archivo debe ser JSON válido, estar en la carpeta correcta, y los ID deben ser exactos. El registro dice qué está mal. Consulta [plantillas de Pal](server/pal-templates.md#help) e [invocaciones](server/summons.md#check).

## La ventana {#client}

??? question "El atajo no hace nada. ¿Por qué?"
    La ventana se abre en servidores que usan PalDefender con el cliente de administración activado, y solo si eres admin ahí o si el servidor acepta una contraseña. En cualquier otro lugar, la tecla sigue siendo del juego. Consulta [iniciar sesión](client/sign-in.md#no-window).

??? question "¿Tengo que escribir una contraseña cada vez?"
    No. El cliente crea su propia clave en esta PC y el servidor la recuerda. Después inicias sesión al entrar.

??? question "Uso el juego de Steam y el de la app de Xbox."
    El cliente funciona en ambos. Para un servidor son dos cuentas, así que cada una tiene su clave y necesita su propia invitación.

??? question "¿Los jugadores ven que lo uso?"
    La ventana solo se dibuja en tu PC. Lo que haces con ella lo hace el servidor, y PalDefender lo guarda en su historial, donde otros admins pueden leerlo.

??? question "El juego se actualizó y la ventana desapareció."
    El cliente solo arranca en las versiones del juego que conoce. Consigue su versión más reciente; PalDefenderClient.log, junto al juego, dice cuáles conoce.

??? question "¿Puedo usarlo con un control?"
    Sí, consulta [control](client/settings.md#controller).

??? question "¿Hay una ventana para consolas PlayStation o Xbox?"
    No, las consolas no ejecutan mods. Ahí los admins usan los comandos en el chat.

??? question "¿Dónde está mi configuración?"
    En PalDefenderClient.json, junto a PalDefenderClient.dll. Elimina ese archivo para empezar de nuevo.

## Programas {#programs}

??? question "La REST API responde 401 o 403."
    `401`: el token es desconocido. Revisa la línea `Authorization: Bearer <token>`, y que el archivo no se llame `TokenExample.json`. `403`: el token no tiene el permiso, y la respuesta dice cuál necesita.

??? question "Mi programa dejó de funcionar con la versión 2.0."
    Las direcciones cambiaron. Consulta [pasar desde la versión 1](api/moving.md).

??? question "Las letras llegan dañadas por RCON."
    Envía el comando como Base64, consulta [RCON](server/rcon.md#base64), o usa la [REST API](api/index.md).

??? question "No llega nada a Discord."
    Revisa la dirección del webhook, y si el anuncio que necesita está activado. Consulta [Discord](server/logs-and-discord.md#discord). El registro dice por qué Discord rechazó un mensaje.

## Ayuda {#help}

??? question "¿Dónde consigo ayuda?"
    En nuestro [Discord](https://discord.gg/bdTxPbwSEW). Dinos las versiones de PalDefender y del juego, qué hiciste y qué pasó, y agrega el archivo más reciente de `PalDefender/Logs`.

??? question "¿Dónde reporto un error o una trampa nueva?"
    En [GitHub](https://github.com/Ultimeit/PalDefender/issues). Si otros podrían aprovecharse de ello, mejor escribe en privado a un moderador en Discord.
