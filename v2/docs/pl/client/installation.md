# Zainstaluj klienta

Klient to dwa pliki do twojej własnej gry. Serwer potrzebuje PalDefender 2.0.

1. Pobierz `PalDefenderClient.zip` z [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).
2. Zamknij grę.
3. Umieść `d3d9.dll` i `PalDefenderClient.dll` w folderze gry:

| Gra | Folder |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, obok `Palworld-Win64-Shipping.exe` |
| Aplikacja Xbox | `Pal/Binaries/WinGDK`, obok `Palworld-WinGDK-Shipping.exe` |

4. Uruchom grę. Pojawi się okno powitalne.

![Okno powitalne](../../assets/client/welcome.png)

!!! tip "Jak znaleźć folder"
    **Steam**: kliknij Palworld prawym przyciskiem myszy, potem Zarządzaj i Przeglądaj pliki lokalne. **Aplikacja Xbox**: trzy kropki obok gry, potem Zarządzaj, Pliki i Przeglądaj.

!!! warning "Dwa różne pliki o tej samej nazwie"
    Serwer też ma `d3d9.dll`, ale inny. Do gry weź ten z `PalDefenderClient.zip`, a do serwera ten z `PalDefender_Windows.zip`.

## Twoja konfiguracja {#setup}

Okno powitalne pyta o skrót klawiszowy, kontroler, język i wygląd. Wszystko to zmienisz później w sekcji *Ustawienia*.

![Wybór skrótu klawiszowego, kontrolera i wyglądu](../../assets/client/welcome-setup.png)

## W grze z aplikacji Xbox {#xbox}

Działają tam te same dwa pliki. Dla serwera twoja gra ze Steam i twoja gra z Xbox to dwa różne konta, więc każde potrzebuje własnego zaproszenia.

![Okno w grze z aplikacji Xbox](../../assets/client/xbox.png)

## Po aktualizacji gry {#update}

Klient zna określone wersje gry. W nowej pozostaje wyłączony, dopóki nie pojawi się nowy klient, i zapisuje to w `PalDefenderClient.log` obok gry. Sama gra działa jak zawsze. Pobierz nową wersję i zamień oba pliki.

## Usuń {#remove}

Usuń `d3d9.dll` i `PalDefenderClient.dll`. Twoje ustawienia są obok, w `PalDefenderClient.json`.
