# Événements

Un événement fait quelque chose tout seul à l'heure que vous choisissez, même quand aucun admin n'est en ligne : un boss chaque soir, un message chaque heure, des cadeaux un jour de fête.

![Les événements d'un serveur](../../assets/client/events.png)

## En créer un {#make}

Ouvrez *Événements* dans la fenêtre et appuyez sur *Nouvel événement*. Trois choses vous sont demandées :

1. **Un nom.**
2. **Quand il a lieu** : une fois, à intervalles réguliers, ou à une heure précise certains jours de la semaine. Toutes les heures sont précises à la seconde. Ce qui se répète peut avoir une première fois et une fin.
3. **Ce qu'il fait** : jusqu'à 10 étapes, comme écrire dans le tchat, afficher une annonce, lancer une [invocation](summons.md), faire apparaître un Pal, ou donner des objets, des Pals ou un kit à tous les joueurs en ligne.

![Un boss pour les week-ends de janvier](../../assets/client/event-form.png)

*Lancer maintenant* essaie un événement aussitôt.

!!! tip "L'heure de qui ?"
    Vous saisissez l'heure de votre propre PC. Si le serveur se trouve dans un autre fuseau horaire, la fenêtre convertit les heures et montre ce que l'horloge du serveur indiquera.

## Bon à savoir {#rules}

- Un événement peut exiger un nombre minimum de joueurs en ligne. S'ils sont trop peu, il est sauté pour cette fois.
- Un événement qui fait apparaître quelque chose a lieu au plus toutes les 10 minutes et demande au moins un joueur en ligne, pour que les Pals ne s'accumulent pas.
- Si le serveur était arrêté, un événement manqué est rattrapé s'il a moins de 10 minutes de retard.
- Vous ne pouvez créer que des événements qui font ce que votre propre rôle autorise. Il faut `Events.Manage` pour les créer, `Events.View` pour les voir.
- Un serveur a 50 événements au plus.

## Idées {#ideas}

| Événement | Quand | Étapes |
| --- | --- | --- |
| Boss du soir | Tous les jours à 20:00 | Une annonce, puis une invocation |
| Avertissement avant redémarrage | Tous les jours, 10 minutes avant votre redémarrage | Une annonce |
| Règles | Toutes les 2 heures | Une ligne dans le tchat |
| Cadeau d'hiver | Une fois, le 24 décembre | Un kit pour tous les joueurs en ligne |
| Week-end double | Toutes les 30 minutes, du vendredi au dimanche | De l'expérience pour tous les joueurs en ligne |

??? note "Le fichier Events.json"
    PalDefender le relit en quelques secondes. `Schedule` contient un `Rhythm` :

    | `Rhythm` | Autres champs |
    | --- | --- |
    | `Once` | `At` : secondes depuis 1970 |
    | `Every` | `Minutes` et `Seconds` entre deux exécutions, au moins 10 secondes au total |
    | `Daily` | `MinuteOfDay` et `Seconds` à l'horloge du serveur (`1200` correspond à 20:00), et `Days` : 1 pour dimanche, 2 pour lundi, 4 pour mardi et ainsi de suite, additionnés. 127 correspond à tous les jours. |

    `Every` et `Daily` peuvent avoir `From` et `Until`, tous deux en secondes depuis 1970. Pour `Every`, `From` est la première exécution.
