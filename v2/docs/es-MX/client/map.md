# Mapa

El mundo entero con todos los jugadores y todas las bases, en vivo. Haz clic en uno para ver sus detalles. Haz clic derecho en un lugar para teletransportarte ahí, hacer aparecer algo, ver la lista de construcciones a su alrededor o copiar sus coordenadas.

![El mapa completo](../../assets/client/map-whole.png)

![El menú de un lugar](../../assets/client/map-menu.png)

![Teletransportarse desde el mapa](../../assets/client/map-teleport.mp4)

!!! tip "Teletranspórtate a tierra firme"
    En mar abierto llegas al fondo del mar.

## Bases y construcciones {#bases}

Un clic en una base muestra la lista de sus construcciones con antigüedad, salud y constructor. Puedes destruir una sola construcción o la base completa. PalDefender guarda antes la base, así que se puede [restaurar](../server/bases.md).

![Una base y sus construcciones](../../assets/client/map-base.png)

La antigüedad es el tiempo del juego, no el del reloj de la pared: una noche que se pasa durmiendo cuenta como horas.

## Zonas {#zones}

*Nueva zona*, arriba del mapa, dibuja una:

1. *Dibujar un círculo*: presiona el botón del mouse en el centro y arrastra. *Dibujar un área con esquinas*: haz clic en una esquina tras otra y ciérrala con un doble clic.
2. Arrastra el borde o las esquinas hasta que quede bien, o el interior para moverla.
3. Ponle un nombre, un color y [reglas](../server/zones-and-rules.md), y presiona *Guardar*. Antes de eso no cambia nada en el servidor.

![Una zona y sus reglas](../../assets/client/zones.png)

## Recorridos {#trails}

*Mostrar su recorrido*, en el menú de un jugador, dibuja por dónde anduvo en la última hora, día o semana, también si está desconectado. Pon el mouse encima para ver la hora, o síguelo con el control deslizante.

## Mapa de calor {#heatmap}

*Mapa de calor* muestra dónde pasan el tiempo los jugadores, o dónde ocurrió algo: muertes, capturas, construcciones y más. Eso ayuda a encontrar un buen lugar para un mercado o una arena.

![Dónde pasaron el tiempo los jugadores](../../assets/client/map-heat.png)

Los recorridos y el mapa de calor necesitan `recordPositions` en los [ajustes](../server/settings.md#history).
