# Czy to bezpieczne?

Okno tylko pokazuje. Wszystko, co robi, jest żądaniem, a serwer odpowiada tylko na to, na co pozwala twoja rola.

- **Serwer sprawdza każde żądanie.** Zmodyfikowany klient nie dostanie nic więcej niż uczciwy.
- **Id zostają na serwerze.** Bez `Players.ViewIdentity` PalDefender pomija UserId, PlayerUId i adresy IP. Nigdy nie trafiają do klienta.
- **Rozpoznaje cię klucz, a nie nazwa.** Klient tworzy parę kluczy przy pierwszym uruchomieniu. Serwer zna tylko klucz publiczny.
- **Klucz jest powiązany z tobą.** Leży w `%LOCALAPPDATA%\PalDefenderClient`, zaszyfrowany przez Windows dla twojego konta. Kopia na innym komputerze jest bezużyteczna. Serwer sprawdza też, czy klucz należy do twojego konta Steam lub Xbox.
- **Serwer też jest rozpoznawany.** Jeśli jego klucz się zmieni, okno cię ostrzeże.
- **Połączenie jest szyfrowane**: X25519, XChaCha20-Poly1305 i Ed25519. Hasła jednorazowe nigdy nie są wysyłane, klient tylko dowodzi, że je zna.
- **Wszystko jest zapisywane.** To, co robią admini, trafia do historii, a inni admini mogą to przeczytać.

## Co możesz zrobić {#you}

- Dawaj każdemu tylko taką rolę, jakiej potrzebuje. [Role](../server/roles.md)
- Nigdy nie publikuj hasła jednorazowego na publicznym kanale.
- Gdy ktoś odchodzi z ekipy, od razu odbierz mu rolę na stronie *Admini*.
- Nigdy nie udostępniaj pliku `AdminClient.json` z serwera ani `Identity.key` ze swojego komputera.

## Nowy komputer? {#new-pc}

Klucza nie da się przenieść. Poproś admina o nowe zaproszenie. Jeśli nie ma innego właściciela, usuń swój wpis w `Admins` w pliku `AdminClient.json`, gdy serwer jest wyłączony: przy następnym starcie serwer nie ma właściciela i pokazuje nowe hasło jednorazowe.
