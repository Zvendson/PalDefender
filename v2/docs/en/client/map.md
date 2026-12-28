# Map

The whole world with every player and every base, live. Click one for its details. Right-click a place to teleport there, to spawn something, to list the buildings around it, or to copy its coordinates.

![The whole map](../../assets/client/map-whole.png)

![The menu of a place](../../assets/client/map-menu.png)

![Teleporting from the map](../../assets/client/map-teleport.mp4)

!!! tip "Teleport onto land"
    On open water you land on the sea floor.

## Bases and buildings {#bases}

A click on a base lists its buildings with age, health and builder. You can destroy a single building or the whole base. PalDefender stores a base first, so it can be [put back](../server/bases.md).

![A base and its buildings](../../assets/client/map-base.png)

The age is the time of the game, not of the clock on the wall: a night slept through counts as hours.

## Zones {#zones}

*New zone* above the map draws one:

1. *Draw a circle*: press the mouse button on the middle and pull. *Draw an area with corners*: click one corner after the other, and close it with a double click.
2. Pull the rim or the corners until it fits, or the inside to move it.
3. Give it a name, a color and [rules](../server/zones-and-rules.md), and press *Save*. Nothing changes on the server before that.

![A zone and its rules](../../assets/client/zones.png)

## Trails {#trails}

*Show their trail* in the menu of a player draws where they went in the last hour, day or week, also when they are offline. Hold the mouse over it for the time, or follow them with the slider.

## Heatmap {#heatmap}

*Heatmap* shows where players spend their time, or where something happened: deaths, captures, buildings and more. That helps to find a good place for a market or an arena.

![Where players spent their time](../../assets/client/map-heat.png)

Trails and the heatmap need `recordPositions` in the [settings](../server/settings.md#history).
