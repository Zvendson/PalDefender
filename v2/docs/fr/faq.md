# FAQ

## Général {#general}

??? question "Mes joueurs doivent-ils installer quelque chose ?"
    Non. PalDefender fonctionne sur le serveur. Les joueurs se connectent comme toujours, sur Steam, Xbox, PlayStation et Mac. Seuls les admins qui veulent la fenêtre installent le client.

??? question "Version 1.10.2 ou version 2 ?"
    Prenez la 1.10.2 si votre serveur doit simplement fonctionner. Prenez la version 2 si vous voulez la fenêtre d'administration, les rôles ou les événements et que quelques bugs ne vous gênent pas.

??? question "Combien ça coûte ?"
    Rien. Si PalDefender vous plaît, vous pouvez nous soutenir sur [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "Est-ce que cela fonctionne avec le crossplay ?"
    Oui. PalDefender traite les joueurs de toutes les plateformes de la même façon. Une seule différence : un rôle ne peut être donné à un compte que pour les joueurs Steam. Tous les autres utilisent un mot de passe à usage unique ou leur propre mot de passe.

??? question "Est-ce que cela fonctionne en solo, ou quand j'héberge la partie depuis le jeu ?"
    Non. Il faut un serveur dédié.

??? question "Est-ce que cela ralentit le serveur ?"
    Vous ne devriez rien remarquer. L'historique et les fichiers sont écrits en parallèle du jeu : le serveur n'attend donc pas le disque. Seuls les journaux détaillés, comme `logAllDamage`, écrivent beaucoup.

??? question "Est-ce que cela fonctionne avec UE4SS et d'autres mods ?"
    Oui, PalDefender fonctionne à côté d'UE4SS sous Windows. En cas de problème, lancez d'abord le serveur avec PalDefender seul, puis ajoutez les mods un par un.

??? question "PalDefender collecte-t-il des données ?"
    Il nous signale qu'un serveur fonctionne, avec ses versions et le nombre de joueurs. Il n'envoie jamais de noms, d'identifiants, d'adresses IP ni de tchat. Voir [ce qu'il envoie](server/index.md#privacy).

## Installation {#installing}

??? question "Comment savoir s'il fonctionne ?"
    La console affiche `PalDefender Anti Cheat v2.0.0 loaded!`, et un dossier `PalDefender` se trouve à côté du programme du serveur.

??? question "Le dossier PalDefender n'est pas là."
    Sous Windows, vérifiez que les deux fichiers, `PalDefender.dll` et `d3d9.dll`, se trouvent dans `Pal/Binaries/Win64` et qu'aucun antivirus ne les a déplacés. Sous Linux, vérifiez le chemin complet dans `LD_PRELOAD` et que le serveur a le droit d'écrire dans `Pal/Binaries/Linux`.

??? question "Le serveur plante au démarrage."
    1. Retirez tous les autres mods et réessayez.
    2. Vérifiez que PalDefender est à jour et qu'il correspond à la version du jeu.
    3. Sous Windows, installez le [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Renommez le dossier `PalDefender` et redémarrez. Si tout fonctionne maintenant, la cause était l'un de vos fichiers.
    5. Demandez sur [Discord](https://discord.gg/bdTxPbwSEW), avec le fichier `Report.txt` de `PalDefender/Crashes`.

??? question "Palworld a été mis à jour. Que faire ?"
    Cherchez une nouvelle version de PalDefender avant de mettre le serveur à jour. Une ancienne version peut ne pas démarrer avec un nouveau jeu, et par défaut, le serveur s'arrête alors au lieu de tourner sans protection. Le client a aussi besoin d'une nouvelle version.

??? question "Mon hébergeur ne me laisse pas envoyer de fichiers DLL."
    Demandez à son support s'il autorise les mods. Chez notre [partenaire](partnerships.md), vous accédez à tous les fichiers de votre serveur.

## Admins et rôles {#admins}

??? question "J'ai perdu le premier mot de passe du propriétaire."
    Tant que le serveur n'a pas de propriétaire, chaque démarrage en crée un nouveau. Regardez dans la console, dans le journal ou dans `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Quelqu'un d'autre est devenu propriétaire, ou j'ai perdu ma clé."
    Arrêtez le serveur, supprimez le mauvais ou l'ancien propriétaire sous `Admins` dans `PalDefender/AdminClient.json`, puis redémarrez-le. Sans propriétaire, le serveur crée un nouveau mot de passe à usage unique.

??? question "Mes commandes d'admin sont refusées à cause d'une liste blanche."
    Le mot de passe admin du jeu ne fonctionne que depuis les adresses de `adminIPs`. Ajoutez la vôtre dans `Config.json` et écrivez `/reloadcfg` par RCON, ou redémarrez. Vous pouvez aussi désactiver `useAdminWhitelist`, mais alors, quiconque apprend le mot de passe est admin. Donnez-vous plutôt un [rôle](server/roles.md).

??? question "Un admin sans client peut-il utiliser des commandes ?"
    Oui. Avec un rôle, il écrit les commandes dans le tchat. Si le rôle demande un mot de passe, il s'identifie avec `/login`.

??? question "Pourquoi une commande dit-elle que mon rôle ne l'autorise pas ?"
    Chaque commande demande une permission. La [liste des commandes](server/commands.md) indique laquelle, et le propriétaire peut la cocher dans votre rôle.

??? question "Quel identifiant utiliser pour un joueur ?"
    Le UserId, comme `steam_76561190000000000`. `/iwantplayerlist` montre les identifiants dans la liste des joueurs du jeu. Dans la fenêtre, il suffit de cliquer sur le nom.

## Triche et bannissements {#cheats}

??? question "J'ai banni quelqu'un par erreur."
    Levez le bannissement sur la page *Bannissements*, ou écrivez `/unban <player>`. Pour un bannissement d'IP, écrivez `/unbanip <address>`.

??? question "Je me suis banni moi-même."
    Levez le bannissement par RCON, ou arrêtez le serveur et supprimez votre entrée dans `PalDefender/Banlist.json`.

??? question "Un joueur honnête a été expulsé."
    Le lag et les mods peuvent ressembler à de la triche. Regardez ce qui a été remarqué, puis désactivez ce contrôle ou assouplissez-le, voir [expulsé pour rien](server/moderation.md#false). N'hésitez pas à nous le signaler.

??? question "Comment faire pour seulement observer, sans punir personne ?"
    Désactivez `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` et `shouldIPBanCheaters`. PalDefender bloque toujours les triches et les écrit dans le journal.

??? question "Comment l'essayer ?"
    Écrivez `/imcheater`. Vous verrez ce que votre serveur fait d'un tricheur. En tant qu'admin, vous recevez seulement un message.

??? question "Les admins se font-ils prendre aussi ?"
    La triche est bloquée, mais les contrôles n'expulsent et ne bannissent jamais un admin. Les autres admins sont prévenus. Un rôle peut autoriser certaines triches, voir les [triches des admins](server/roles.md#cheats).

## Le monde {#world}

??? question "Une base a été détruite. Puis-je la récupérer ?"
    Si un admin l'a détruite : oui, en [un clic](server/bases.md#put-back). Si c'était un raid ou les joueurs eux-mêmes : seulement si quelqu'un l'avait sauvegardée avant. Sinon, il vous faut une sauvegarde du monde.

??? question "Puis-je déplacer une base ?"
    Oui. Sauvegardez-la, placez une [copie](server/bases.md#copy) au nouvel endroit et détruisez l'ancienne. Les Pals ne suivent pas avec une copie.

??? question "Comment interdire une technologie ou une arme ?"
    Avec une [règle pour les joueurs](server/zones-and-rules.md#player-rules).

??? question "Pourquoi mon événement ne se lance-t-il pas ?"
    Regardez la liste sur la page *Événements* : elle indique quand il aura lieu et ce qu'a donné la dernière fois. Souvent, il y avait trop peu de joueurs en ligne, ou l'événement est terminé. *Lancer maintenant* permet de l'essayer.

??? question "L'heure de mon événement n'est pas bonne."
    Dans la fenêtre, vous saisissez l'heure de votre propre PC. Dans le fichier `Events.json`, une heure quotidienne suit l'horloge du serveur, qui est souvent en UTC.

??? question "Mon modèle ou mon invocation ne fonctionne pas."
    Le fichier doit être du JSON valide et se trouver dans le bon dossier, et les identifiants doivent être exacts. Le journal indique ce qui ne va pas. Voir les [modèles](server/pal-templates.md#help) et les [invocations](server/summons.md#check).

## La fenêtre {#client}

??? question "Le raccourci ne fait rien. Pourquoi ?"
    La fenêtre s'ouvre sur les serveurs qui utilisent PalDefender avec le client d'administration activé, et seulement si vous y êtes admin ou si le serveur accepte un mot de passe. Partout ailleurs, la touche garde sa fonction dans le jeu. Voir [se connecter](client/sign-in.md#no-window).

??? question "Faut-il saisir un mot de passe à chaque fois ?"
    Non. Le client crée sa propre clé sur ce PC, et le serveur la retient. Ensuite, vous êtes connecté dès que vous rejoignez.

??? question "J'utilise le jeu Steam et celui de l'application Xbox."
    Le client fonctionne avec les deux. Pour un serveur, ce sont deux comptes : chacun a sa clé et a besoin de sa propre invitation.

??? question "Les joueurs voient-ils que je l'utilise ?"
    La fenêtre n'est dessinée que sur votre PC. Ce que vous en faites est exécuté par le serveur, et PalDefender l'inscrit dans son historique, où les autres admins peuvent le lire.

??? question "Le jeu a été mis à jour et la fenêtre a disparu."
    Le client ne démarre que sur les versions du jeu qu'il connaît. Prenez sa dernière version ; PalDefenderClient.log, à côté du jeu, indique lesquelles il connaît.

??? question "Puis-je l'utiliser avec une manette ?"
    Oui, voir la [manette](client/settings.md#controller).

??? question "Y a-t-il une fenêtre pour les consoles PlayStation ou Xbox ?"
    Non, les consoles n'acceptent pas de mods. Les admins y utilisent les commandes dans le tchat.

??? question "Où sont mes paramètres ?"
    Dans PalDefenderClient.json, à côté de PalDefenderClient.dll. Supprimez ce fichier pour repartir de zéro.

## Programmes {#programs}

??? question "La REST API répond 401 ou 403."
    `401` : le jeton est inconnu. Vérifiez la ligne `Authorization: Bearer <token>`, et que le fichier ne s'appelle pas `TokenExample.json`. `403` : le jeton n'a pas la permission, et la réponse nomme celle qu'il lui faut.

??? question "Mon programme ne fonctionne plus avec la version 2.0."
    Les adresses ont changé. Voir [passer de la version 1 à la version 2](api/moving.md).

??? question "Des lettres arrivent abîmées par RCON."
    Envoyez la commande en Base64, voir [RCON](server/rcon.md#base64), ou utilisez la [REST API](api/index.md).

??? question "Rien n'arrive dans Discord."
    Vérifiez l'adresse du webhook, et si l'annonce dont il a besoin est activée. Voir [Discord](server/logs-and-discord.md#discord). Le journal indique pourquoi Discord a refusé un message.

## Aide {#help}

??? question "Où trouver de l'aide ?"
    Sur notre [Discord](https://discord.gg/bdTxPbwSEW). Indiquez-nous les versions de PalDefender et du jeu, ce que vous avez fait et ce qui s'est passé, et joignez le fichier le plus récent de `PalDefender/Logs`.

??? question "Où signaler une erreur ou une nouvelle triche ?"
    Sur [GitHub](https://github.com/Ultimeit/PalDefender/issues). Si d'autres pourraient en abuser, écrivez plutôt en privé à un modérateur sur Discord.
