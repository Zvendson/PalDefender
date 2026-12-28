# Wydarzenia

Wydarzenie robi coś samo o wybranej porze, także gdy żaden admin nie jest online: boss co wieczór, wiadomość co godzinę, prezenty w święto.

![Wydarzenia serwera](../../assets/client/events.png)

## Tworzenie wydarzenia {#make}

Otwórz w oknie *Wydarzenia* i naciśnij *Nowe wydarzenie*. Okno zapyta o trzy rzeczy:

1. **Nazwa.**
2. **Kiedy się uruchamia**: raz, wielokrotnie albo o ustalonej godzinie w wybrane dni tygodnia. Każdy czas jest dokładny co do sekundy. To, co się powtarza, może mieć pierwsze uruchomienie i koniec.
3. **Co robi**: do 10 kroków, na przykład pisanie na czacie, pokazanie ogłoszenia, uruchomienie [przywołania](summons.md), przywołanie Pala na mapę albo danie przedmiotów, Pali lub zestawu wszystkim online.

![Boss na styczniowe weekendy](../../assets/client/event-form.png)

*Uruchom teraz* od razu wypróbowuje wydarzenie.

!!! tip "Czyj zegar?"
    Wpisujesz godziny własnego komputera. Jeśli serwer jest w innej strefie czasowej, okno je przelicza i pokazuje, co będzie na zegarze serwera.

## Warto wiedzieć {#rules}

- Wydarzenie może czekać, aż online będzie dość graczy. Jeśli jest ich za mało, to uruchomienie jest pomijane.
- Wydarzenie, które przywołuje coś na mapę, uruchamia się najczęściej co 10 minut i wymaga co najmniej jednego gracza online, aby Pale się nie gromadziły.
- Jeśli serwer był wyłączony, uruchomienie jest nadrabiane, gdy spóźnienie nie przekracza 10 minut.
- Możesz tworzyć tylko wydarzenia, które robią to, na co pozwala twoja własna rola. Do tworzenia potrzeba `Events.Manage`, a do oglądania `Events.View`.
- Serwer ma najwyżej 50 wydarzeń.

## Pomysły {#ideas}

| Wydarzenie | Kiedy | Kroki |
| --- | --- | --- |
| Boss wieczoru | Codziennie o 20:00 | Ogłoszenie, potem przywołanie |
| Ostrzeżenie o restarcie | Codziennie, 10 minut przed twoim restartem | Ogłoszenie |
| Zasady | Co 2 godziny | Wiadomość na czacie |
| Zimowy prezent | Raz, 24 grudnia | Zestaw dla wszystkich online |
| Podwójny weekend | Co 30 minut, od piątku do niedzieli | Doświadczenie dla wszystkich online |

??? note "Plik Events.json"
    PalDefender wczytuje go ponownie w ciągu kilku sekund. `Schedule` ma `Rhythm`:

    | `Rhythm` | Pozostałe pola |
    | --- | --- |
    | `Once` | `At`: sekundy od 1970 roku |
    | `Every` | `Minutes` i `Seconds` między dwoma uruchomieniami, razem co najmniej 10 sekund |
    | `Daily` | `MinuteOfDay` i `Seconds` według zegara serwera (`1200` to 20:00) oraz `Days`: 1 to niedziela, 2 to poniedziałek, 4 to wtorek i tak dalej, zsumowane. 127 to każdy dzień. |

    `Every` i `Daily` mogą mieć `From` i `Until`, oba w sekundach od 1970 roku. W przypadku `Every` pole `From` to pierwsze uruchomienie.
