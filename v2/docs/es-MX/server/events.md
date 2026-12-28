# Eventos

Un evento hace algo por sí solo a la hora que elijas, también cuando no hay ningún admin en línea: un jefe cada noche, un mensaje cada hora, regalos en un día festivo.

![Los eventos de un servidor](../../assets/client/events.png)

## Crear uno {#make}

Abre *Eventos* en la ventana y presiona *Nuevo evento*. Te pide tres cosas:

1. **Un nombre.**
2. **Cuándo se ejecuta**: una vez, una y otra vez, o a una hora en ciertos días de la semana. Todas las horas son exactas al segundo. Lo que se repite puede tener una primera ejecución y un final.
3. **Qué hace**: hasta 10 pasos, como escribir en el chat, mostrar un aviso, ejecutar una [invocación](summons.md), hacer aparecer un Pal, o dar objetos, Pals o un kit a todos los que están en línea.

![Un jefe para los fines de semana de enero](../../assets/client/event-form.png)

*Ejecutar ahora* prueba un evento de inmediato.

!!! tip "¿Con qué reloj?"
    Escribes las horas de tu propia PC. Si el servidor está en otra zona horaria, la ventana las convierte y muestra lo que marcará el reloj del servidor.

## Es bueno saberlo {#rules}

- Un evento puede requerir que haya suficientes jugadores en línea. Si hay muy pocos, esa ejecución se omite.
- Un evento que hace aparecer algo se ejecuta como máximo cada 10 minutos y necesita al menos un jugador en línea, para que no se acumulen Pals.
- Si el servidor estaba apagado, una ejecución se recupera si tiene menos de 10 minutos de retraso.
- Solo puedes crear eventos que hagan lo que permite tu propio rol. Se necesita `Events.Manage` para crearlos y `Events.View` para verlos.
- Un servidor tiene 50 eventos como máximo.

## Ideas {#ideas}

| Evento | Cuándo | Pasos |
| --- | --- | --- |
| Jefe de la noche | Todos los días a las 20:00 | Un aviso, luego una invocación |
| Aviso de reinicio | Todos los días, 10 minutos antes de tu reinicio | Un aviso |
| Reglas | Cada 2 horas | Una línea en el chat |
| Regalo de invierno | Una vez, el 24 de diciembre | Un kit para todos los que están en línea |
| Fin de semana doble | Cada 30 minutos, de viernes a domingo | Experiencia para todos los que están en línea |

??? note "El archivo Events.json"
    PalDefender lo vuelve a leer en unos segundos. `Schedule` tiene un `Rhythm`:

    | `Rhythm` | Otros campos |
    | --- | --- |
    | `Once` | `At`: segundos desde 1970 |
    | `Every` | `Minutes` y `Seconds` entre dos ejecuciones, al menos 10 segundos en total |
    | `Daily` | `MinuteOfDay` y `Seconds` según el reloj del servidor (`1200` son las 20:00), y `Days`: 1 para domingo, 2 para lunes, 4 para martes y así sucesivamente, sumados. 127 es todos los días. |

    `Every` y `Daily` pueden tener `From` y `Until`, ambos en segundos desde 1970. Para `Every`, `From` es la primera ejecución.
