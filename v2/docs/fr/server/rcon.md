# RCON

PalDefender ajoute ses [commandes](commands.md) au RCON du jeu. N'importe quel programme RCON convient.

## L'activer {#turn-it-on}

RCON fait partie de Palworld lui-même. Dans `PalWorldSettings.ini`, mettez `RCONEnabled=True`, choisissez un `AdminPassword` et redémarrez le serveur. Le port est `25575`, sauf si vous changez `RCONPort`.

!!! danger "N'ouvrez jamais le port RCON sur Internet"
    RCON n'est pas chiffré, et quiconque connaît le mot de passe peut tout faire. Utilisez-le sur la machine elle-même, dans votre réseau local ou par un VPN.

## L'utiliser {#use-it}

- Envoyez les commandes sans la barre oblique : `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` liste toutes les commandes et le nombre de mots dont chacune a besoin.
- Chaque commande envoie exactement une réponse. `version` et quelques autres répondent en JSON.
- RCON peut tout faire. Les rôles ne comptent que dans le tchat, la fenêtre et la REST API.

## Des lettres qui arrivent abîmées {#base64}

Certains programmes RCON abîment des lettres comme `ä`, `я` ou `漢`. Envoyez une telle commande en Base64. PalDefender la reconnaît tout seul et répond aussi en Base64. Les commandes ordinaires continuent de fonctionner en même temps.

`RCONbase64` n'est presque jamais nécessaire : il sert aux programmes qui envoient en Base64 des textes très courts qui ne sont pas des commandes.

## Mieux : la REST API {#better-the-rest-api}

Pour vos propres outils, la [REST API](../api/index.md) est le meilleur choix. Elle offre un jeton pour chaque programme, des permissions et des réponses qu'un programme peut lire.
