# Carte

Le monde entier avec chaque joueur et chaque base, en direct. Cliquez sur l'un d'eux pour voir les détails. Faites un clic droit sur un endroit pour vous y téléporter, y faire apparaître quelque chose, lister les constructions autour ou copier ses coordonnées.

![La carte entière](../../assets/client/map-whole.png)

![Le menu d'un endroit](../../assets/client/map-menu.png)

![Se téléporter depuis la carte](../../assets/client/map-teleport.mp4)

!!! tip "Téléportez-vous sur la terre ferme"
    En pleine mer, vous arrivez au fond de l'eau.

## Bases et constructions {#bases}

Un clic sur une base liste ses constructions avec leur âge, leur état et leur bâtisseur. Vous pouvez détruire une seule construction ou toute la base. PalDefender sauvegarde d'abord la base, pour qu'elle puisse être [remise en place](../server/bases.md).

![Une base et ses constructions](../../assets/client/map-base.png)

L'âge suit le temps du jeu, pas celui de votre montre : une nuit passée à dormir compte pour des heures.

## Zones {#zones}

*Nouvelle zone*, au-dessus de la carte, permet d'en dessiner une :

1. *Dessiner un cercle* : appuyez sur le bouton de la souris au centre et tirez. *Dessiner une zone avec des angles* : cliquez sur un angle après l'autre, et fermez la zone par un double-clic.
2. Tirez sur le bord ou sur les angles pour l'ajuster, ou sur l'intérieur pour la déplacer.
3. Donnez-lui un nom, une couleur et des [règles](../server/zones-and-rules.md), puis appuyez sur *Enregistrer*. Rien ne change sur le serveur avant cela.

![Une zone et ses règles](../../assets/client/zones.png)

## Trajets {#trails}

*Voir son trajet*, dans le menu d'un joueur, dessine où il est allé pendant la dernière heure, la dernière journée ou la dernière semaine, même s'il est hors ligne. Passez la souris dessus pour voir l'heure, ou suivez-le avec le curseur.

## Carte de chaleur {#heatmap}

*Carte de chaleur* montre où les joueurs passent leur temps, ou bien où quelque chose s'est passé : morts, captures, constructions et plus encore. Cela aide à trouver un bon endroit pour un marché ou une arène.

![Où les joueurs ont passé leur temps](../../assets/client/map-heat.png)

Les trajets et la carte de chaleur ont besoin de `recordPositions` dans les [paramètres](../server/settings.md#history).
