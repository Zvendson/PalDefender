# Installer PalDefender

Il vous faut un serveur dédié Palworld sous Windows ou Linux 64 bits. Si vous en cherchez encore un, voyez notre [partenaire](../partnerships.md).

!!! warning "La version 2 est en bêta"
    Elle peut encore avoir des bugs. Essayez-la d'abord sur une copie de votre serveur et dites-nous ce qui ne marche pas. La version stable est la 1.10.2, et elle a [son propre wiki](https://zvendson.github.io/PalDefender/).

Téléchargez la dernière bêta de la version 2 depuis [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).

## Windows {#windows}

1. Arrêtez le serveur.
2. Décompressez `PalDefender_Windows.zip`. Il contient `PalDefender.dll` et `d3d9.dll`.
3. Placez les deux fichiers dans `Pal/Binaries/Win64`, à côté de `PalServer-Win64-Shipping.exe`.
4. Démarrez le serveur comme toujours.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Il vous faut `libcurl4` pour Discord et le signal de fonctionnement (`sudo apt install libcurl4` sous Debian et Ubuntu). Sans cela, tout le reste fonctionne quand même. Les serveurs ARM ne sont pas pris en charge.

1. Arrêtez le serveur.
2. Décompressez `PalDefender_Linux.zip` et placez `PalDefender.so` dans `Pal/Binaries/Linux`.
3. Assurez-vous que l'utilisateur qui exécute le serveur a le droit d'écrire dans ce dossier.
4. Démarrez le serveur en chargeant PalDefender en premier. Le chemin doit être complet :

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Avec systemd, ajoutez ceci à la partie `[Service]` de l'unité :

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Si un script shell démarre le serveur, utilisez `exec`. C'est la seule façon pour que `docker stop` atteigne le serveur et que PalDefender sauvegarde le monde avant la fin.

## Serveur Windows sous Linux {#windows-server-on-linux}

La version Windows fonctionne aussi avec Wine ou Proton. Suivez les étapes pour Windows. La configuration de Wine ou de Proton est à votre charge.

## Est-ce que ça marche ? {#is-it-running}

La console l'indique au démarrage du serveur :

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` signifie le plus souvent qu'il n'a pas pu créer son dossier. Vérifiez si le serveur a le droit d'écrire à côté du fichier. Par défaut, le serveur s'arrête alors, pour ne jamais tourner sans protection.

## Mettre à jour {#update}

1. Lisez les notes de la nouvelle version. Si vous venez de la version 1, lisez [cette page](upgrade.md).
2. Arrêtez le serveur et faites une copie du dossier `PalDefender`.
3. Remplacez les fichiers par les nouveaux et démarrez le serveur.

Une mise à jour ne change jamais vos réglages. Les nouveaux paramètres sont ajoutés avec leur valeur par défaut.

## Retirer {#remove}

Arrêtez le serveur et supprimez `PalDefender.dll` et `d3d9.dll`, ou retirez `LD_PRELOAD`. Le dossier `PalDefender` contient vos paramètres, vos bannissements et votre historique. Ne le supprimez que si vous n'en avez plus besoin.
