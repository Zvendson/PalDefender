# Serwer

PalDefender działa wewnątrz twojego serwera dedykowanego. Sprawdza każde żądanie, które wysyła gra gracza, i zatrzymuje to, co sama gra by przepuściła. Gracze niczego do tego nie potrzebują.

- Pierwszy raz tutaj? [Zainstaluj PalDefender](installation.md), a potem przejdź przez [pierwsze kroki](first-steps.md).
- Przechodzisz z wersji 1? Przeczytaj, [co zmienia wersja 2.0](upgrade.md).

## Co spotyka oszustów {#what-happens-to-cheaters}

PalDefender blokuje oszustwo i zapisuje je w logu. Co jeszcze się stanie, zależy od ciebie: ostrzeżenie, wyrzucenie, ban lub ban na IP. Decydują o tym [ustawienia](settings.md#punishments), a domyślnie oszust dostaje ostrzeżenie i zostaje wyrzucony, ale nie zbanowany.

- Każda kontrola ma własny przełącznik. Na początku wszystkie są włączone.
- Niektóre kontrole tylko blokują i zapisują w logu, bo lagi mogą wyglądać jak oszustwo: wytrzymałość, obrażenia ponad możliwe, wędkowanie, cudze Pale, sfałszowane nazwy, zniekształcone żądania, nagrody i umiejętności ataku.
- Admini nigdy nie są wyrzucani ani banowani za oszustwo. Nadal jest ono zatrzymywane, a pozostali admini dostają informację. Rola może zezwalać na pojedyncze oszustwa, zobacz [oszustwa adminów](roles.md#cheats).
- *Podejrzani gracze* w oknie pokazują, kogo przyłapano i na czym.

![Podejrzani gracze w oknie admina](../../assets/client/suspects.png)

## Co sprawdza PalDefender {#what-paldefender-checks}

| Obszar | Co zatrzymuje |
| --- | --- |
| Przedmioty | Tworzenie przedmiotów z niczego, kopiowanie ich, zabieranie ich z cudzego ekwipunku lub cudzych skrzyń |
| Pale | Niemożliwe statystyki i umiejętności, przywoływanie, zabieranie lub sprzedawanie cudzych Pali, zakazane Pal Sfery |
| Obrażenia | Sfałszowane obrażenia i zabójstwa, niemożliwa amunicja, trafianie graczy bez PvP |
| Ruch | Latanie bez Pala, niekończąca się wytrzymałość, podnoszenie rzeczy z daleka |
| Budowanie | Rozbieranie cudzych budowli, budowanie na skraju bazy w celu kopiowania przedmiotów |
| Postęp | Technologie bez punktów, nieodblokowane receptury, operacje bez lekarza |
| Targ | Kupowanie za cudze przedmioty, zmienianie targu innej gildii |
| Tożsamość | Żądania w imieniu innego gracza, zmienianie cudzych nazw, podwójne dołączanie na jednym koncie |
| Stabilność | Żądania z wartościami, które powodują awarię serwera |

W [ustawieniach](settings.md#checks) znajdziesz każdą kontrolę wraz z przełącznikiem.

## Co jeszcze robi {#what-else-it-does}

- [Komendy](commands.md) na czacie i przez RCON
- [Role](roles.md), które mówią, co wolno każdemu adminowi
- [Bany czasowe, ostrzeżenia, zgłoszenia, biała lista i nazwy](moderation.md)
- [Strefy i zasady dla graczy](zones-and-rules.md)
- [Wydarzenia](events.md), które uruchamiają się same
- [Zachowane bazy](bases.md) i lista nieaktywnych
- [Szablony Pali](pal-templates.md) i [przywołania](summons.md) z nagrodami dla najlepszych w walce
- [Logi, historia i Discord](logs-and-discord.md)
- Zapis świata przed zatrzymaniem serwera, także przy `Ctrl+C`, `docker stop` i `systemctl stop`

## Co wysyła PalDefender {#privacy}

Co 10 sekund PalDefender informuje `pallink.net`, że serwer działa: id świata, kraj języka systemu, wersje PalDefender i Palworld, platforma, czas działania, liczba graczy online, największa możliwa liczba graczy i liczba znanych graczy. Nigdy nie wysyła nazw, id ani adresów IP graczy, czatu ani zapisów gry.

Webhooki Discord są używane tylko wtedy, gdy je ustawisz. Raporty o awariach zostają na twoim serwerze.
