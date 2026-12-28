# How safe is it?

The window is only a view. Everything it does is a request, and the server answers only what your role allows.

- **The server checks every request.** A changed client gets nothing more than an honest one.
- **Ids stay on the server.** Without `Players.ViewIdentity`, PalDefender leaves out UserIds, PlayerUIds and IP addresses. They never reach the client.
- **You are known by a key, not by a name.** The client makes a pair of keys at its first start. The server knows only the public one.
- **The key is tied to you.** It is in `%LOCALAPPDATA%\PalDefenderClient`, encrypted by Windows for your account. A copy on another PC is useless. The server also checks that it belongs to your Steam or Xbox account.
- **The server is known as well.** If its key changes, the window warns you.
- **The line is encrypted**: X25519, XChaCha20-Poly1305 and Ed25519. One-time passwords are never sent, the client only proves that it knows them.
- **Everything is written down.** What admins do is in the history, where other admins can read it.

## What you can do {#you}

- Give everyone only the role they need. [Roles](../server/roles.md)
- Never post a one-time password in a public channel.
- Take a role away on the *Admins* page as soon as somebody leaves your staff.
- Never share `AdminClient.json` of the server or `Identity.key` of your PC.

## New PC? {#new-pc}

The key cannot be moved. Ask an admin for a new invite. If you are the only owner, delete your entry under `Admins` in `AdminClient.json` while the server is off: at the next start the server has no owner and shows a new one-time password.
