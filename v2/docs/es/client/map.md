# Mapa

El mundo entero con todos los jugadores y todas las bases, en directo. Haz clic en uno para ver sus detalles. Haz clic derecho en un lugar para teletransportarte allí, hacer aparecer algo, ver las construcciones que lo rodean o copiar sus coordenadas.

![El mapa entero](../../assets/client/map-whole.png)

![El menú de un lugar](../../assets/client/map-menu.png)

![Teletransportarse desde el mapa](../../assets/client/map-teleport.mp4)

!!! tip "Teletranspórtate a tierra firme"
    En mar abierto acabas en el fondo del mar.

## Bases y construcciones {#bases}

Un clic en una base muestra sus construcciones con antigüedad, salud y constructor. Puedes destruir una sola construcción o la base entera. PalDefender guarda antes la base, así que se puede [restaurar](../server/bases.md).

![Una base y sus construcciones](../../assets/client/map-base.png)

La antigüedad es tiempo del juego, no del reloj de la pared: una noche pasada durmiendo cuenta como horas.

## Zonas {#zones}

*Nueva zona*, encima del mapa, dibuja una:

1. *Dibujar un círculo*: pulsa el botón del ratón en el centro y arrastra. *Dibujar un área por sus esquinas*: haz clic en una esquina tras otra y ciérrala con un doble clic.
2. Arrastra el borde o las esquinas hasta que encaje, o el interior para moverla.
3. Ponle un nombre, un color y [reglas](../server/zones-and-rules.md), y pulsa *Guardar*. Hasta entonces no cambia nada en el servidor.

![Una zona y sus reglas](../../assets/client/zones.png)

## Recorridos {#trails}

*Mostrar su recorrido*, en el menú de un jugador, dibuja por dónde ha ido en la última hora, el último día o la última semana, también si no está conectado. Pasa el ratón por encima para ver la hora, o síguelo con el control deslizante.

## Mapa de calor {#heatmap}

*Mapa de calor* muestra dónde pasan el tiempo los jugadores o dónde ha pasado algo: muertes, capturas, construcciones y más. Eso ayuda a encontrar un buen sitio para un mercado o una arena.

![Dónde han pasado el tiempo los jugadores](../../assets/client/map-heat.png)

Los recorridos y el mapa de calor necesitan `recordPositions` en los [ajustes](../server/settings.md#history).
