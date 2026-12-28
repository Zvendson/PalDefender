# Bases

PalDefender peut sauvegarder une base entière et la remettre en place plus tard. C'est ce qui vous sauve quand une base a été détruite par erreur.

![Une base est détruite puis remise en place](../../assets/client/undo-base.mp4)

## Bases sauvegardées {#stored}

Avant qu'un admin ne détruise une base, de quelque façon que ce soit, PalDefender la sauvegarde. Vous pouvez aussi en sauvegarder une à tout moment. Une base sauvegardée contient ses constructions, le contenu de ses coffres et de ses machines, et les Pals qui y travaillent. Le coffre de guilde ne fait pas partie d'une base.

![Les bases sauvegardées](../../assets/client/stored-bases.png)

Les bases que les joueurs démontent ou que des raids détruisent ne sont **pas** sauvegardées.

### La restaurer {#put-back}

*Restaurer* sous *Guildes > Bases sauvegardées*, ou `/putbackbase last`. Le serveur continue de tourner, et personne de la guilde n'a besoin d'être en ligne.

- Rien n'est créé en double : les Pals, armes et armures qui se trouvent entre-temps ailleurs y restent.
- Les objets ordinaires que quelqu'un avait retirés avant la destruction de la base, eux, reviennent.
- La restauration est refusée tant que la base est encore debout, quand la guilde n'existe plus ou possède déjà toutes les bases permises, et quand une autre base est trop proche.

### Placer une copie {#copy}

*Copier* place les mêmes constructions à un autre endroit, pour n'importe quelle guilde. C'est pratique pour des bases de départ et des lieux d'événements. Cela fonctionne aussi dans un autre monde : copiez-y le fichier de `PalDefender/StoredBases`.

![Copier une base pour une autre guilde](../../assets/client/copy-base.png)

- Vous choisissez l'endroit et l'orientation. Le sol n'est pas vérifié : une base construite sur une pente ne convient qu'à une pente semblable.
- Les Pals ne sont jamais copiés. Le contenu des coffres ne suit que si vous cochez l'option, et il existe alors en double.
- Les limites de bases de la guilde et du monde valent aussi pour les copies.

### Combien de temps elles sont conservées {#kept}

Ce que PalDefender a sauvegardé de lui-même disparaît après 90 jours, ou quand il y en a 200 plus récentes. Ce que vous avez sauvegardé vous-même reste jusqu'à ce que vous le supprimiez.

## Bases inactives {#inactive}

*Guildes > Bases inactives* liste les bases des guildes dont aucun membre n'a été en ligne depuis un certain nombre de jours. Cochez celles que vous voulez supprimer. PalDefender ne détruit jamais une base de lui-même.

- Avant chaque base, PalDefender vérifie à nouveau si quelqu'un de la guilde a été en ligne entre-temps.
- Chacune est d'abord sauvegardée, pour pouvoir être remise en place.
- Si PalDefender ne sait pas, pour chaque membre, quand il a été en ligne pour la dernière fois, la base ne peut pas être cochée.
