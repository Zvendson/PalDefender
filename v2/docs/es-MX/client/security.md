# ¿Qué tan segura es?

La ventana es solo una vista. Todo lo que hace es una solicitud, y el servidor solo responde lo que tu rol permite.

- **El servidor revisa cada solicitud.** Un cliente modificado no obtiene nada más que uno legítimo.
- **Los ID se quedan en el servidor.** Sin `Players.ViewIdentity`, PalDefender omite los UserId, los PlayerUId y las direcciones IP. Nunca llegan al cliente.
- **Se te reconoce por una clave, no por un nombre.** El cliente crea un par de claves la primera vez que se inicia. El servidor solo conoce la pública.
- **La clave está ligada a ti.** Está en `%LOCALAPPDATA%\PalDefenderClient`, cifrada por Windows para tu cuenta. Una copia en otra PC no sirve de nada. El servidor también comprueba que pertenezca a tu cuenta de Steam o de Xbox.
- **También se reconoce al servidor.** Si su clave cambia, la ventana te avisa.
- **La conexión está cifrada**: X25519, XChaCha20-Poly1305 y Ed25519. Las contraseñas de un solo uso nunca se envían, el cliente solo demuestra que las conoce.
- **Todo queda registrado.** Lo que hacen los admins está en el historial, donde otros admins pueden leerlo.

## Qué puedes hacer {#you}

- Dale a cada quien solo el rol que necesita. [Roles](../server/roles.md)
- Nunca publiques una contraseña de un solo uso en un canal público.
- Quita el rol en la página *Admins* en cuanto alguien deje tu equipo.
- Nunca compartas `AdminClient.json` del servidor ni `Identity.key` de tu PC.

## ¿PC nueva? {#new-pc}

La clave no se puede trasladar. Pide una invitación nueva a un admin. Si eres el único dueño, elimina tu entrada en `Admins` dentro de `AdminClient.json` con el servidor apagado: en el siguiente inicio, el servidor no tiene dueño y muestra una nueva contraseña de un solo uso.
