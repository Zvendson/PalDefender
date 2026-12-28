# Iniciar sesión

Entra al servidor y presiona `Insert`, o mantén presionado `LS` y presiona Menú en un control.

## La primera vez {#first}

- **Es tu propio servidor**: al iniciar muestra en su consola una contraseña de un solo uso. Escríbela y eres el dueño. Consulta [primeros pasos](../server/first-steps.md).
- **Es el servidor de otra persona**: pide a un admin una contraseña de un solo uso y escríbela en *Hazte admin*.
- **Un admin le dio un rol a tu cuenta de Steam**: no tienes que hacer nada.

A partir de ahí, tu sesión se inicia sola cada vez que entras.

![El recorrido por la ventana](../../assets/client/tour.png)

## Si el rol pide una contraseña {#password}

Algunos roles te piden una contraseña propia cada vez que entras. La primera vez la eliges tú. No es la contraseña del servidor, y ningún admin puede leerla. ¿La olvidaste? Un admin puede restablecerla.

## ¿La tecla no hace nada? {#no-window}

`Insert` abre la ventana solo donde hay algo que ver. Revisa lo siguiente:

1. ¿El servidor usa PalDefender 2.0?
2. ¿Tienes un rol ahí? Sin un rol ves el chat como mucho, y solo si el servidor lo comparte.
3. ¿Se inició el cliente? `PalDefenderClient.log`, junto al juego, lo indica. Después de una actualización del juego puede que necesites una versión nueva.
4. ¿Elegiste otro atajo de teclado? Está en `PalDefenderClient.json`.

## El servidor ahora tiene otra clave {#pin}

La ventana recuerda la clave de cada servidor. Si cambia, la ventana te avisa antes de iniciar sesión. Es normal cuando el servidor se instaló desde cero. Si no sabes por qué cambió, pregunta al dueño antes de continuar.
