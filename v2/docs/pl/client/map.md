# Mapa

Cały świat z każdym graczem i każdą bazą, na żywo. Kliknij gracza lub bazę, aby zobaczyć szczegóły. Kliknij miejsce prawym przyciskiem myszy, aby się tam teleportować, przywołać coś, wyświetlić budowle w okolicy albo skopiować współrzędne.

![Cała mapa](../../assets/client/map-whole.png)

![Menu miejsca](../../assets/client/map-menu.png)

![Teleportacja z mapy](../../assets/client/map-teleport.mp4)

!!! tip "Teleportuj się na ląd"
    Na otwartej wodzie lądujesz na dnie morza.

## Bazy i budowle {#bases}

Kliknięcie bazy wyświetla listę jej budowli z wiekiem, wytrzymałością i budowniczym. Możesz zniszczyć pojedynczą budowlę albo całą bazę. PalDefender najpierw zachowuje bazę, więc da się ją [przywrócić](../server/bases.md).

![Baza i jej budowle](../../assets/client/map-base.png)

Wiek liczy się według czasu gry, a nie zegara na ścianie: przespana noc liczy się jako kilka godzin.

## Strefy {#zones}

*Nowa strefa* nad mapą pozwala ją narysować:

1. *Narysuj okrąg*: naciśnij przycisk myszy w środku i przeciągnij. *Narysuj obszar z narożnikami*: klikaj kolejne narożniki i zamknij obszar podwójnym kliknięciem.
2. Przeciągaj krawędź lub narożniki, aż będą pasować, albo wnętrze, aby przesunąć strefę.
3. Nadaj jej nazwę, kolor i [zasady](../server/zones-and-rules.md), a potem naciśnij *Zapisz*. Wcześniej na serwerze nic się nie zmienia.

![Strefa i jej zasady](../../assets/client/zones.png)

## Trasy {#trails}

*Pokaż trasę gracza* w menu gracza rysuje, którędy szedł przez ostatnią godzinę, dzień lub tydzień, także gdy jest offline. Najedź na trasę myszą, aby zobaczyć czas, albo śledź gracza za pomocą suwaka.

## Mapa cieplna {#heatmap}

*Mapa cieplna* pokazuje, gdzie gracze spędzają czas albo gdzie coś się wydarzyło: śmierci, złapania, budowanie i inne. Pomaga to znaleźć dobre miejsce na targ lub arenę.

![Gdzie gracze spędzali czas](../../assets/client/map-heat.png)

Trasy i mapa cieplna wymagają `recordPositions` w [ustawieniach](../server/settings.md#history).
