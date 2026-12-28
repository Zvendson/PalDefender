# Premiers pas

PalDefender protège votre serveur dès le premier démarrage. Ces étapes prennent environ dix minutes et vous en donnent le contrôle.

## 1. Devenir le propriétaire {#1-become-the-owner}

Tant que le serveur n'a pas de propriétaire, chaque démarrage affiche un mot de passe à usage unique dans la console :

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Il se trouve aussi dans le fichier `PalDefender/AdminClientOwnerPassword.txt`.

1. [Installez le PalDefender Client](../client/installation.md) dans votre jeu.
2. Rejoignez votre serveur et appuyez sur `Insert`.
3. Saisissez le mot de passe. Vous êtes maintenant le propriétaire, et vous serez ensuite identifié à chaque connexion.

!!! warning "Gardez-le pour vous"
    La première personne qui saisit ce mot de passe devient le propriétaire. Il ne fonctionne plus une fois utilisé, et jusque-là, chaque démarrage en crée un nouveau.

Vous ne voulez pas de la fenêtre ? Connectez-vous avec la commande `/AdminPassword` du jeu et utilisez les [commandes](commands.md) dans le tchat. Ajoutez d'abord votre adresse IP à `adminIPs`, voir l'étape suivante.

## 2. Regarder les paramètres {#2-look-at-the-settings}

Ouvrez *Paramètres du serveur* dans la fenêtre, ou `PalDefender/Config.json` dans un éditeur. Regardez d'abord ceux-ci :

| Paramètre | Pourquoi |
| --- | --- |
| `language` | La langue dans laquelle PalDefender parle à vos joueurs |
| `MOTD` | Ce que les joueurs lisent à leur arrivée |
| `shouldKickCheaters`, `shouldBanCheaters` | Ce qui arrive aux tricheurs |
| `useWhitelist` | Si seuls les joueurs d'une liste peuvent rejoindre le serveur |
| `adminIPs`, `useAdminWhitelist` | Les adresses IP depuis lesquelles le mot de passe admin du jeu fonctionne |
| `PalWebhooks` | Où votre Discord reçoit les messages |

La fenêtre enregistre un changement aussitôt. Après un changement dans le fichier, écrivez `/reloadcfg`.

![Les paramètres du serveur dans la fenêtre](../../assets/client/server-settings.png)

## 3. Faire venir votre staff {#3-bring-in-your-staff}

Sur la page *Admins*, *Inviter quelqu'un* crée un mot de passe à usage unique pour un rôle. Les modérateurs et les simples observateurs ont chacun leur rôle, et vous pouvez modifier ces rôles ou en créer d'autres. Voir les [rôles](roles.md).

## 4. Façonner votre monde {#4-shape-your-world}

- Protégez le point d'apparition ou un marché avec une [zone](zones-and-rules.md).
- Interdisez des armes, des constructions ou des technologies avec une [règle pour les joueurs](zones-and-rules.md#player-rules).
- Prévoyez un boss pour le week-end avec un [événement](events.md).
- Informez votre Discord de ce qui se passe avec des [webhooks](logs-and-discord.md#discord).

## 5. Savoir revenir en arrière {#5-know-how-to-go-back}

- Ce que les admins donnent et suppriment peut être [annulé](../client/moderation.md#undo).
- Une base détruite par un admin peut être [remise en place](bases.md).
- PalDefender ne remplace pas les sauvegardes de votre monde. Conservez celles du jeu ou de votre hébergeur.
