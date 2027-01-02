# Installer le client

Le client se compose de deux fichiers pour votre propre jeu. Le serveur doit avoir PalDefender 2.0.

1. Téléchargez `PalDefenderClient.zip` depuis [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).
2. Fermez le jeu.
3. Placez `d3d9.dll` et `PalDefenderClient.dll` dans le dossier du jeu :

| Jeu | Dossier |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, à côté de `Palworld-Win64-Shipping.exe` |
| Application Xbox | `Pal/Binaries/WinGDK`, à côté de `Palworld-WinGDK-Shipping.exe` |

4. Lancez le jeu. Une fenêtre vous souhaite la bienvenue.

![La fenêtre de bienvenue](../../assets/client/welcome.png)

!!! tip "Trouver le dossier"
    **Steam** : clic droit sur Palworld, puis Gérer et Parcourir les fichiers locaux. **Application Xbox** : les trois points à côté du jeu, puis Gérer, Fichiers et Parcourir.

!!! warning "Deux fichiers différents sous le même nom"
    Le serveur a aussi un fichier `d3d9.dll`, mais ce n'est pas le même. Prenez celui de `PalDefenderClient.zip` pour votre jeu, et celui de `PalDefender_Windows.zip` pour le serveur.

## Votre configuration {#setup}

La fenêtre de bienvenue vous demande le raccourci, la manette, la langue et l'apparence. Vous pourrez tout changer plus tard dans *Paramètres*.

![Choisir le raccourci, la manette et l'apparence](../../assets/client/welcome-setup.png)

## Dans le jeu de l'application Xbox {#xbox}

Les deux mêmes fichiers y fonctionnent. Pour un serveur, votre jeu Steam et votre jeu Xbox sont deux comptes : il faut donc une invitation pour chacun.

![La fenêtre dans le jeu de l'application Xbox](../../assets/client/xbox.png)

## Après une mise à jour du jeu {#update}

Le client connaît certaines versions du jeu. Dans une nouvelle version, il reste désactivé jusqu'à la sortie d'un nouveau client, et `PalDefenderClient.log`, à côté du jeu, l'indique. Le jeu lui-même fonctionne comme toujours. Téléchargez la nouvelle version et remplacez les deux fichiers.

## Retirer {#remove}

Supprimez `d3d9.dll` et `PalDefenderClient.dll`. Vos paramètres se trouvent à côté, dans `PalDefenderClient.json`.
