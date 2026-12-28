# Rôles et permissions

Un rôle dit ce qu'un admin peut faire dans la fenêtre et avec les commandes du tchat. Le serveur vérifie chaque action.

![Les admins et les rôles d'un serveur](../../assets/client/admins.png)

## Les rôles {#roles}

| Rôle | Pour |
| --- | --- |
| `Owner` | Vous. Peut tout faire. Ce rôle ne peut pas être modifié, et le serveur garde toujours un propriétaire. |
| `Admin` | Des personnes de confiance. Presque tout, sauf inviter des admins, modifier des rôles et utiliser des triches. |
| `Moderator` | Des assistants. Ils observent, avertissent, expulsent, bannissent, téléportent et répondent aux signalements, mais ne donnent rien. |
| `Viewer` | Regarde seulement : joueurs, carte, guildes et statistiques. |
| `Game admin` | Quiconque se connecte avec le mot de passe admin du jeu et n'a pas d'autre rôle, voir [ci-dessous](#game-admin). |

*Nouveau rôle*, sur la page *Admins*, crée votre propre rôle : un nom et une liste d'actions cochées. Un changement s'applique aussitôt, même pour les admins en ligne.

![Créer un rôle](../../assets/client/role-editor.png)

- Personne ne peut donner une permission qu'il n'a pas, ni modifier un rôle qui en permet plus que le sien.
- Au départ, seul le propriétaire peut modifier les rôles. `Roles.Manage` le permet aussi à un autre rôle.
- Un rôle attribué à quelqu'un ne peut pas être supprimé.

## Donner un rôle à quelqu'un {#giving}

Il y a deux façons de faire. Les deux se trouvent sur la page *Admins*.

**Avec un mot de passe à usage unique** (pour tous ceux qui ont le client) : *Inviter quelqu'un*, choisissez le rôle et transmettez le mot de passe. L'autre joueur se connecte, appuie sur `Insert` et le saisit. Il ne fonctionne qu'une fois, et seulement pendant la durée que vous avez choisie.

**À un compte** (joueurs Steam, même sans le client) : *Donner un rôle à un compte*, puis choisissez un joueur ou saisissez un UserId. Il a le rôle dès qu'il se connecte.

!!! warning "Les rôles des comptes exigent la vérification du compte"
    PalDefender ne donne un tel rôle qu'après que le jeu a confirmé le compte. Ce n'est pas le cas pour les joueurs de l'application Xbox, ni sur les serveurs lancés avec `-NoSteam` ou `bUseAuth=False`, où n'importe qui pourrait se faire passer pour un autre. Utilisez-y un mot de passe à usage unique, ou un mot de passe personnel. Cela n'empêche personne de jouer.

## Un mot de passe personnel {#passwords}

*Demande leur propre mot de passe à tous ceux qui l'ont* rend un rôle plus sûr : ses admins s'identifient à chaque connexion, et jusque-là, le rôle n'autorise rien.

- Avec le client, la fenêtre le demande.
- Sans le client : `/setlogin <password>` la première fois, `/login <password>` ensuite.
- Après cinq mots de passe erronés, le joueur doit se reconnecter.
- Oublié ? *Réinitialiser le mot de passe* sur la page *Admins*. Le serveur ne garde qu'un hachage Argon2id salé et ne peut le montrer à personne.

## Admins du jeu {#game-admin}

Quiconque se connecte avec `/AdminPassword` ou `/adminlogin` sans avoir son propre rôle reçoit le rôle `Game admin`. Vous pouvez changer ce qu'il autorise, mais pas le renommer ni le supprimer. Il ne vaut que pour les commandes : le mot de passe admin n'ouvre pas la fenêtre.

Quiconque a son propre rôle n'obtient que ce que ce rôle autorise, même avec le mot de passe admin. `useAdminWhitelist` et `adminIPs` déterminent depuis quelles adresses le mot de passe fonctionne.

## Triches des admins {#cheats}

Un admin n'est jamais expulsé ni banni par les contrôles anti-triche. La triche est tout de même bloquée, et les autres admins sont prévenus. Pour qu'un rôle puisse vraiment utiliser une triche, cochez-la sous *Triches que PalDefender les autorise à utiliser*. Le contrôle les laisse alors tranquilles et personne n'est prévenu.

Personne ne peut désactiver les contrôles des requêtes qui font planter le serveur ou qui viennent au nom d'un autre joueur.

## Jamais permis {#denied}

*Jamais permis*, dans l'éditeur de rôles, l'emporte sur tout ce que le rôle accorde. Pour un rôle qui a toutes les permissions de *Joueurs* mais ne doit jamais donner d'objets : cochez *Joueurs* et refusez *Donner des objets*.

## Dans le fichier {#file}

Les rôles se trouvent dans `PalDefender/AdminClient.json`. `Players.*` signifie tout ce qui commence par `Players.`, et `*` signifie tout.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` dans ce fichier désactive la fenêtre pour tout le monde sur ce serveur.

## Toutes les permissions {#permissions}

Les coches montrent ce que les rôles ont sur un nouveau serveur. Le propriétaire les a toutes. Certaines en incluent une autre : qui peut bannir peut aussi lever un bannissement, et qui peut modifier quelque chose peut aussi le voir.

La [REST API](../api/index.md#permissions) a ses propres permissions, qui commencent par `REST.`

### Joueurs {#p-players}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Voir les joueurs et leurs profils | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Voir les ID et les adresses IP | ✓ | ✓ | |
| `Players.Kick` | Expulser des joueurs | ✓ | ✓ | |
| `Players.Ban` | Bannir des joueurs | ✓ | ✓ | |
| `Players.Unban` | Débannir des joueurs | ✓ | ✓ | |
| `Players.ViewBans` | Voir qui est banni | ✓ | ✓ | |
| `Players.Warn` | Avertir des joueurs | ✓ | ✓ | |
| `Players.ViewNotes` | Lire les notes et avertissements sur les joueurs | ✓ | ✓ | |
| `Players.AddNote` | Écrire des notes sur les joueurs | ✓ | ✓ | |
| `Players.DeleteNote` | Supprimer des notes et retirer des avertissements | ✓ | | |
| `Players.SaveReason` | Enregistrer des motifs pour tous les administrateurs | ✓ | | |
| `Players.DeleteReason` | Supprimer des motifs enregistrés | ✓ | | |
| `Players.ViewGifts` | Voir les cadeaux des joueurs hors ligne | ✓ | | |
| `Players.CancelGift` | Reprendre les cadeaux des joueurs hors ligne | ✓ | | |
| `Players.TeleportTo` | Se téléporter vers des joueurs | ✓ | ✓ | |
| `Players.Watch` | Observer les joueurs | ✓ | ✓ | |
| `Players.Bring` | Amener des joueurs à soi | ✓ | ✓ | |
| `Players.Hurt` | Blesser des joueurs | ✓ | | |
| `Players.Kill` | Tuer des joueurs | ✓ | | |
| `Players.GiveItem` | Donner des objets | ✓ | | |
| `Players.DeleteItem` | Supprimer des objets | ✓ | | |
| `Players.GivePal` | Donner des Pals | ✓ | | |
| `Players.GiveEgg` | Donner des œufs | ✓ | | |
| `Players.DeletePal` | Supprimer des Pals | ✓ | | |
| `Players.Undo` | Annuler ce que les admins ont donné et supprimé | ✓ | | |
| `Players.GiveExp` | Donner de l'expérience | ✓ | | |
| `Players.SetMoney` | Modifier les Pièces d'or | ✓ | | |
| `Players.SetRelic` | Modifier les statues de Lifmunk | ✓ | | |
| `Players.ChangeStatusPoints` | Modifier les points de statut | ✓ | | |
| `Players.ChangeTechnologyPoints` | Modifier les Points Technologiques | ✓ | | |
| `Players.ChangeAncientPoints` | Modifier les Points Technologiques Antiques | ✓ | | |
| `Players.LearnTechnology` | Donner des technologies | ✓ | | |
| `Players.ForgetTechnology` | Retirer des technologies | ✓ | | |

### Journal en direct {#p-log}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Voir qui arrive, part et triche | ✓ | ✓ | ✓ |

### Bases {#p-bases}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Voir les bases et les constructions | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Détruire des bases entières | ✓ | | |
| `Bases.DestroyInactive` | Détruire les bases que plus personne n'utilise | ✓ | | |
| `Bases.DestroyBuilding` | Détruire des constructions isolées | ✓ | | |
| `Bases.ViewStored` | Voir les bases sauvegardées | ✓ | | |
| `Bases.Store` | Sauvegarder des bases | ✓ | | |
| `Bases.PutBack` | Restaurer des bases sauvegardées | ✓ | | |
| `Bases.PlaceCopy` | Construire des copies de bases sauvegardées | ✓ | | |
| `Bases.DeleteStored` | Supprimer des bases sauvegardées | ✓ | | |

### Carte {#p-map}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Voir la carte | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Se téléporter vers des bases | ✓ | ✓ | |
| `Map.TeleportToPoint` | Se téléporter partout sur la carte | ✓ | ✓ | |
| `Map.GoBack` | Revenir après une téléportation | ✓ | ✓ | |

### Historique {#p-history}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Lire l'historique et le chat | ✓ | ✓ | |

### Statistiques {#p-statistics}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Voir les statistiques | ✓ | ✓ | ✓ |

### Créatif {#p-creative}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Faire apparaître des Pals | ✓ | | |
| `Creative.SpawnNpc` | Faire apparaître des PNJ | ✓ | | |
| `Creative.Summon` | Lancer des invocations | ✓ | | |
| `Creative.GiveKit` | Donner des kits | ✓ | | |
| `Creative.SaveKit` | Créer et modifier des kits | ✓ | | |
| `Creative.DeleteKit` | Supprimer des kits | ✓ | | |
| `Creative.ResetOilrig` | Réinitialiser les plates-formes pétrolières et ce qui y est détruit | ✓ | | |
| `Creative.RestoreLaunchers` | Remettre en place les lance-missiles détruits du monde ouvert | ✓ | | |

### Guildes {#p-guilds}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Voir les guildes | ✓ | ✓ | ✓ |
| `Guilds.Create` | Créer des guildes | ✓ | | |
| `Guilds.Rename` | Renommer des guildes | ✓ | | |
| `Guilds.SetRank` | Modifier les rangs de guilde | ✓ | | |
| `Guilds.Join` | Mettre des joueurs dans des guildes | ✓ | | |
| `Guilds.Leave` | Retirer des joueurs de guildes | ✓ | | |
| `Guilds.ViewStorage` | Voir les coffres de guilde et les conteneurs | ✓ | | |
| `Guilds.AddItem` | Y mettre des objets | ✓ | | |
| `Guilds.DeleteItem` | En supprimer des objets | ✓ | | |

### Messages {#p-messages}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Écrire à un joueur | ✓ | ✓ | |
| `Messages.Broadcast` | Écrire à tous | ✓ | ✓ | |
| `Messages.Alert` | Afficher une alerte à tous | ✓ | ✓ | |

### Tchat du staff {#p-staffchat}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Lire le chat du staff | ✓ | ✓ | |
| `StaffChat.Write` | Écrire dans le tchat du staff | ✓ | ✓ | |

### Signalements {#p-reports}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Voir ce que les joueurs signalent | ✓ | ✓ | |
| `Reports.Handle` | Prendre en charge et fermer les signalements | ✓ | ✓ | |

### Événements {#p-events}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Voir les événements, ce que le serveur fait de lui-même | ✓ | | |
| `Events.Manage` | Créer et modifier des événements correspondant aux actions autorisées par le rôle | ✓ | | |

### Zones {#p-zones}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Voir les zones sur la carte | ✓ | ✓ | ✓ |
| `Zones.Manage` | Dessiner, modifier et supprimer des zones | ✓ | | |
| `Zones.Bypass` | Désactiver les règles des zones pour eux-mêmes avec /bypass | ✓ | ✓ | |

### Règles pour les joueurs {#p-rules}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Voir les règles sur ce que les joueurs ne peuvent pas faire | ✓ | ✓ | |
| `Rules.Manage` | Créer, modifier et supprimer ces règles | ✓ | | |
| `Rules.Bypass` | Désactiver ces règles pour eux-mêmes avec /bypass | ✓ | ✓ | |

### Serveur {#p-server}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Voir comment va le serveur | ✓ | ✓ | ✓ |

### Paramètres du serveur {#p-settings}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | Voir les paramètres de PalDefender | ✓ | | |
| `Settings.Change` | Modifier les paramètres de PalDefender | ✓ | | |
| `Settings.ChangeBannedNames` | Changer les noms avec lesquels personne ne peut rejoindre | | | |

### Liste blanche {#p-whitelist}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Voir la liste blanche | ✓ | | |
| `Whitelist.Add` | Mettre des joueurs sur la liste blanche | ✓ | | |
| `Whitelist.Remove` | Retirer des joueurs de la liste blanche | ✓ | | |
| `Whitelist.Switch` | Activer et désactiver la liste blanche | | | |

### Admins {#p-admins}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Voir les admins | ✓ | | |
| `Admins.Invite` | Inviter des admins | | | |
| `Admins.CancelInvite` | Annuler des invitations | | | |
| `Admins.Revoke` | Retirer l'accès à des admins | | | |
| `Roles.Manage` | Modifier les rôles et les donner à des comptes | | | |
| `Audit.View` | Lire ce que les admins ont fait | ✓ | | |

### Commandes du tchat et triche {#p-commands}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Utiliser les commandes d'admin sans autre permission, comme /setadmin | | | |
| `Cheats.GodMode` | Activer le mode dieu pour eux-mêmes | | | |

### Triches que PalDefender les autorise à utiliser {#p-cheats-bypass}

| Permission | Ce qu'elle autorise | Admin | Modérateur | Observateur |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Triche aux objets | | | |
| `Cheats.Bypass.Spawn` | Faire apparaître des Pals et fonctions de développement | | | |
| `Cheats.Bypass.Spheres` | Sphères de Pal interdites ou manquantes | | | |
| `Cheats.Bypass.PalStats` | Statistiques de Pal et compétences d'attaque impossibles | | | |
| `Cheats.Bypass.ImportPals` | Importer des Pals interdits | | | |
| `Cheats.Bypass.Damage` | Triche aux dégâts | | | |
| `Cheats.Bypass.Ammo` | Triche aux munitions | | | |
| `Cheats.Bypass.Stamina` | Triches liées à l'endurance | | | |
| `Cheats.Bypass.Fly` | Voler sans Pal | | | |
| `Cheats.Bypass.Distance` | Ramasser et ouvrir de loin | | | |
| `Cheats.Bypass.Craft` | Fabriquer ce qui n'est pas débloqué | | | |
| `Cheats.Bypass.Technology` | Technologies sans assez de points | | | |
| `Cheats.Bypass.Dupe` | Dupliquer des objets | | | |
| `Cheats.Bypass.Containers` | Conteneurs et inventaires d'autres joueurs | | | |
| `Cheats.Bypass.OthersPals` | Soulever et déplacer les Pals d'autres joueurs | | | |
| `Cheats.Bypass.Dismantle` | Démonter les constructions d'autres joueurs | | | |
| `Cheats.Bypass.Rename` | Renommer d'autres joueurs | | | |
| `Cheats.Bypass.Surgery` | Chirurgie de Pal sans le médecin | | | |
| `Cheats.Bypass.Rewards` | Récompenses que le jeu ne doit pas | | | |
| `Cheats.Bypass.Fishing` | Triche à la pêche | | | |
| `Cheats.Bypass.FleaMarket` | Triche au marché aux puces | | | |
