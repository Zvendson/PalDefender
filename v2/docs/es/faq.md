# Preguntas frecuentes

## General {#general}

??? question "¿Mis jugadores tienen que instalar algo?"
    No. PalDefender se ejecuta en el servidor. Los jugadores entran como siempre, en Steam, Xbox, PlayStation y Mac. Solo instalan el cliente los admins que quieren la ventana.

??? question "¿Versión 1.10.2 o versión 2?"
    Usa la 1.10.2 si tu servidor simplemente tiene que funcionar. Usa la versión 2 si quieres la ventana de administración, los roles o los eventos y puedes convivir con errores.

??? question "¿Cuánto cuesta?"
    Nada. Si te gusta, puedes apoyarnos en [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "¿Funciona con el juego cruzado?"
    Sí. PalDefender trata igual a los jugadores de todas las plataformas. La única diferencia: solo se puede dar un rol a una cuenta si el jugador es de Steam. Los demás usan una contraseña de un solo uso o una propia.

??? question "¿Funciona en solitario, o si alojo la partida desde el juego?"
    No. Necesita un servidor dedicado.

??? question "¿Hace más lento el servidor?"
    No deberías notarlo. El historial y los archivos se escriben en paralelo al juego, así que el servidor no espera al disco. Solo los registros detallados, como `logAllDamage`, escriben mucho.

??? question "¿Funciona con UE4SS y otros mods?"
    Sí, PalDefender funciona junto a UE4SS en Windows. Si algo falla, prueba primero el servidor solo con PalDefender y luego añade los mods uno a uno.

??? question "¿PalDefender recopila datos?"
    Nos indica que hay un servidor en marcha, con sus versiones y el número de jugadores. Nunca envía nombres, ids, direcciones IP ni el chat. Consulta [qué envía](server/index.md#privacy).

## Instalación {#installing}

??? question "¿Cómo sé que funciona?"
    La consola muestra `PalDefender Anti Cheat v2.0.0 loaded!`, y hay una carpeta `PalDefender` junto al programa del servidor.

??? question "La carpeta PalDefender no está."
    En Windows, comprueba que los dos archivos, `PalDefender.dll` y `d3d9.dll`, están en `Pal/Binaries/Win64` y que ningún antivirus los ha apartado. En Linux, comprueba la ruta completa en `LD_PRELOAD` y que el servidor puede escribir en `Pal/Binaries/Linux`.

??? question "El servidor se cierra con un error al iniciarse."
    1. Quita todos los demás mods y vuelve a intentarlo.
    2. Comprueba que PalDefender está en la última versión y que es adecuada para la versión del juego.
    3. En Windows, instala el [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Cambia el nombre de la carpeta `PalDefender` y vuelve a iniciar. Si ahora funciona, la causa era uno de tus archivos.
    5. Pregunta en [Discord](https://discord.gg/bdTxPbwSEW) y adjunta `Report.txt` de `PalDefender/Crashes`.

??? question "Palworld se ha actualizado. ¿Y ahora qué?"
    Busca una nueva versión de PalDefender antes de actualizar el servidor. Una versión antigua puede no iniciarse con un juego nuevo, y en ese caso el servidor, por defecto, se detiene en lugar de funcionar sin protección. El cliente también necesita una nueva versión.

??? question "Mi proveedor no me deja subir archivos DLL."
    Pregunta a su soporte si permiten mods. Con nuestro [socio](partnerships.md) puedes acceder a todos los archivos de tu servidor.

## Admins y roles {#admins}

??? question "He perdido la primera contraseña del propietario."
    Mientras el servidor no tiene propietario, crea una nueva en cada inicio. Mira en la consola, en el registro o en `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Otra persona se ha convertido en propietario, o he perdido mi clave."
    Detén el servidor, elimina al propietario equivocado o antiguo en `Admins` de `PalDefender/AdminClient.json` e inícialo. Sin propietario, el servidor crea una nueva contraseña de un solo uso.

??? question "Mis comandos de admin se rechazan por una lista blanca."
    La contraseña de admin del juego solo funciona desde las direcciones de `adminIPs`. Añade la tuya en `Config.json` y escribe `/reloadcfg` por RCON, o reinicia. También puedes desactivar `useAdminWhitelist`, pero entonces cualquiera que descubra la contraseña será admin. Es mejor que te des un [rol](server/roles.md).

??? question "¿Puede usar comandos un admin que no tiene el cliente?"
    Sí. Con un rol, escribe los comandos en el chat. Si el rol pide una contraseña, inicia sesión con `/login`.

??? question "¿Por qué dice un comando que mi rol no lo permite?"
    Cada comando necesita un permiso. La [lista de comandos](server/commands.md) dice cuál, y el propietario puede marcarlo en tu rol.

??? question "¿Qué id uso para un jugador?"
    El UserId, como `steam_76561190000000000`. `/iwantplayerlist` muestra los ids en la lista de jugadores del juego. En la ventana basta con hacer clic en el nombre.

## Trampas y baneos {#cheats}

??? question "He baneado a alguien por error."
    Retira el baneo en la página *Baneos* o escribe `/unban <player>`. Si es un baneo de IP, escribe `/unbanip <address>`.

??? question "Me he baneado a mí mismo."
    Retira el baneo por RCON, o detén el servidor y elimina tu entrada en `PalDefender/Banlist.json`.

??? question "Se ha expulsado a un jugador honrado."
    El lag y los mods pueden parecer trampas. Mira qué se ha detectado y desactiva esa comprobación o hazla menos estricta; consulta [expulsado sin motivo](server/moderation.md#false). Y cuéntanoslo, por favor.

??? question "¿Cómo hago para solo observar, sin castigar a nadie?"
    Desactiva `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` y `shouldIPBanCheaters`. PalDefender sigue bloqueando las trampas y las escribe en el registro.

??? question "¿Cómo lo pruebo?"
    Escribe `/imcheater`. Muestra lo que hace tu servidor con un tramposo. Si eres admin, solo te lo cuenta.

??? question "¿También se pilla a los admins?"
    La trampa se bloquea, pero las comprobaciones nunca expulsan ni banean a los admins. Se avisa a los demás admins. A un rol se le pueden permitir trampas concretas; consulta [trampas de los admins](server/roles.md#cheats).

## El mundo {#world}

??? question "Se ha destruido una base. ¿Puedo recuperarla?"
    Si la destruyó un admin: sí, con [un clic](server/bases.md#put-back). Si fue una incursión o los propios jugadores: solo si alguien la había guardado antes. Si no, necesitas una copia de seguridad del mundo.

??? question "¿Puedo mover una base?"
    Sí. Guárdala, coloca una [copia](server/bases.md#copy) en el nuevo lugar y destruye la antigua. Los Pals no van incluidos en una copia.

??? question "¿Cómo prohíbo una tecnología o un arma?"
    Con una [regla para jugadores](server/zones-and-rules.md#player-rules).

??? question "¿Por qué no se ejecuta mi evento?"
    Mira la lista de la página *Eventos*: dice cuándo se ejecuta la próxima vez y qué pasó en la última ejecución. A menudo había muy pocos jugadores conectados, o el evento ha terminado. *Ejecutar ahora* sirve para probarlo.

??? question "La hora de mi evento no es correcta."
    En la ventana escribes la hora de tu propio PC. En el archivo `Events.json`, una hora diaria sigue el reloj del servidor, que a menudo es UTC.

??? question "Mi plantilla de Pal o mi invocación no funciona."
    El archivo tiene que ser JSON válido y estar en la carpeta correcta, y los ids tienen que ser exactos. El registro dice qué está mal. Consulta [plantillas de Pals](server/pal-templates.md#help) e [invocaciones](server/summons.md#check).

## La ventana {#client}

??? question "El atajo no hace nada. ¿Por qué?"
    La ventana se abre en servidores que usan PalDefender con el cliente de administración activado, y solo si eres admin en ellos o el servidor acepta una contraseña. En cualquier otro sitio, la tecla sigue siendo del juego. Consulta [iniciar sesión](client/sign-in.md#no-window).

??? question "¿Tengo que poner la contraseña cada vez?"
    No. El cliente crea su propia clave en este PC y el servidor la recuerda. Después inicias sesión al entrar.

??? question "Uso el juego de Steam y el de la app de Xbox."
    El cliente funciona en ambos. Para un servidor son dos cuentas, así que cada una tiene su propia clave y necesita su propia invitación.

??? question "¿Los jugadores pueden ver que lo uso?"
    La ventana se dibuja solo en tu PC. Lo que hagas con ella lo ejecuta el servidor, y PalDefender lo escribe en su historial, donde otros admins pueden leerlo.

??? question "El juego se ha actualizado y la ventana ha desaparecido."
    El cliente solo se inicia en versiones del juego que conoce. Descarga su versión más reciente; PalDefenderClient.log, junto al juego, indica cuáles conoce.

??? question "¿Puedo usarlo con mando?"
    Sí, consulta [mando](client/settings.md#controller).

??? question "¿Hay una ventana para las consolas PlayStation o Xbox?"
    No, en las consolas no funcionan los mods. Allí los admins usan los comandos en el chat.

??? question "¿Dónde están mis ajustes?"
    En PalDefenderClient.json, junto a PalDefenderClient.dll. Elimina ese archivo para empezar de cero.

## Programas {#programs}

??? question "La REST API responde 401 o 403."
    `401`: el token es desconocido. Comprueba la línea `Authorization: Bearer <token>` y que el archivo no se llama `TokenExample.json`. `403`: el token no tiene el permiso, y la respuesta dice cuál necesita.

??? question "Mi programa ha dejado de funcionar con la versión 2.0."
    Las direcciones han cambiado. Consulta [pasar de la versión 1](api/moving.md).

??? question "Las letras llegan mal por RCON."
    Envía el comando en Base64, consulta [RCON](server/rcon.md#base64), o usa la [REST API](api/index.md).

??? question "No llega nada a Discord."
    Comprueba la dirección del webhook y si está activado el anuncio que necesita. Consulta [Discord](server/logs-and-discord.md#discord). El registro dice por qué Discord ha rechazado un mensaje.

## Ayuda {#help}

??? question "¿Dónde consigo ayuda?"
    En nuestro [Discord](https://discord.gg/bdTxPbwSEW). Dinos las versiones de PalDefender y del juego, qué has hecho y qué ha pasado, y adjunta el archivo más reciente de `PalDefender/Logs`.

??? question "¿Dónde informo de un error o de una trampa nueva?"
    En [GitHub](https://github.com/Zvendson/PalDefender/issues). Si otros pudieran aprovecharse, escribe mejor en privado a un moderador en Discord.
