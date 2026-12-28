# Eventos

Un evento hace algo por sí solo a la hora que elijas, también cuando no hay ningún admin conectado: un jefe cada noche, un mensaje cada hora, regalos en un día festivo.

![Los eventos de un servidor](../../assets/client/events.png)

## Crear uno {#make}

Abre *Eventos* en la ventana y pulsa *Nuevo evento*. Te pide tres cosas:

1. **Un nombre.**
2. **Cuándo se ejecuta**: una vez, de forma repetida o a una hora en determinados días de la semana. Todas las horas son exactas al segundo. Lo que se repite puede tener una primera ejecución y un final.
3. **Qué hace**: hasta 10 pasos, como escribir en el chat, mostrar un aviso, ejecutar una [invocación](summons.md), hacer aparecer un Pal o dar objetos, Pals o un kit a todos los conectados.

![Un jefe para los fines de semana de enero](../../assets/client/event-form.png)

*Ejecutar ahora* prueba un evento al momento.

!!! tip "¿El reloj de quién?"
    Escribes las horas de tu propio PC. Si el servidor está en otra zona horaria, la ventana las convierte y muestra lo que marcará el reloj del servidor.

## Conviene saber {#rules}

- Un evento puede esperar a que haya suficientes jugadores conectados. Si hay muy pocos, esa ejecución se omite.
- Un evento que hace aparecer algo se ejecuta como mucho cada 10 minutos y necesita al menos un jugador conectado, para que no se acumulen los Pals.
- Si el servidor estaba apagado, una ejecución se recupera si lleva menos de 10 minutos de retraso.
- Solo puedes crear eventos que hagan lo que permite tu propio rol. Para crearlos hace falta `Events.Manage`; para verlos, `Events.View`.
- Un servidor puede tener 50 eventos como máximo.

## Ideas {#ideas}

| Evento | Cuándo | Pasos |
| --- | --- | --- |
| El jefe de la noche | Cada día a las 20:00 | Un aviso y luego una invocación |
| Aviso de reinicio | Cada día, 10 minutos antes de tu reinicio | Un aviso |
| Reglas | Cada 2 horas | Una línea en el chat |
| Regalo de invierno | Una vez, el 24 de diciembre | Un kit para todos los conectados |
| Fin de semana doble | Cada 30 minutos, de viernes a domingo | Experiencia para todos los conectados |

??? note "El archivo Events.json"
    PalDefender lo vuelve a leer en unos segundos. `Schedule` tiene un `Rhythm`:

    | `Rhythm` | Otros campos |
    | --- | --- |
    | `Once` | `At`: segundos desde 1970 |
    | `Every` | `Minutes` y `Seconds` entre dos ejecuciones, al menos 10 segundos en total |
    | `Daily` | `MinuteOfDay` y `Seconds` según el reloj del servidor (`1200` son las 20:00), y `Days`: 1 para el domingo, 2 para el lunes, 4 para el martes y así sucesivamente, sumados. 127 es todos los días. |

    `Every` y `Daily` pueden tener `From` y `Until`, ambos en segundos desde 1970. En `Every`, `From` es la primera ejecución.
