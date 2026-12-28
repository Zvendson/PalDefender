# Est-ce sûr ?

La fenêtre ne fait qu'afficher. Tout ce qu'elle fait est une requête, et le serveur ne répond qu'à ce que votre rôle autorise.

- **Le serveur vérifie chaque requête.** Un client modifié n'obtient rien de plus qu'un client honnête.
- **Les identifiants restent sur le serveur.** Sans `Players.ViewIdentity`, PalDefender omet les UserId, les PlayerUId et les adresses IP. Ils n'arrivent jamais jusqu'au client.
- **Vous êtes reconnu par une clé, pas par un nom.** Le client crée une paire de clés à son premier démarrage. Le serveur ne connaît que la clé publique.
- **La clé est liée à vous.** Elle se trouve dans `%LOCALAPPDATA%\PalDefenderClient`, chiffrée par Windows pour votre compte. Une copie sur un autre PC est inutilisable. Le serveur vérifie aussi qu'elle appartient à votre compte Steam ou Xbox.
- **Le serveur est reconnu, lui aussi.** Si sa clé change, la fenêtre vous avertit.
- **La connexion est chiffrée** : X25519, XChaCha20-Poly1305 et Ed25519. Les mots de passe à usage unique ne sont jamais envoyés, le client prouve seulement qu'il les connaît.
- **Tout est noté.** Ce que font les admins figure dans l'historique, où les autres admins peuvent le lire.

## Ce que vous pouvez faire {#you}

- Ne donnez à chacun que le rôle dont il a besoin. [Rôles](../server/roles.md)
- Ne publiez jamais un mot de passe à usage unique dans un salon public.
- Retirez le rôle d'une personne sur la page *Admins* dès qu'elle quitte votre staff.
- Ne partagez jamais le fichier `AdminClient.json` du serveur ni le fichier `Identity.key` de votre PC.

## Nouveau PC ? {#new-pc}

La clé ne peut pas être transférée. Demandez une nouvelle invitation à un admin. Si vous êtes le seul propriétaire, supprimez votre entrée sous `Admins` dans `AdminClient.json` pendant que le serveur est arrêté : au prochain démarrage, le serveur n'a pas de propriétaire et affiche un nouveau mot de passe à usage unique.
