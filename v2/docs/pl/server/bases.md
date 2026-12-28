# Bazy

PalDefender może zachować całą bazę i później ją przywrócić. To ratunek, gdy baza została zniszczona przez pomyłkę.

![Baza zostaje zniszczona i przywrócona](../../assets/client/undo-base.mp4)

## Zachowane bazy {#stored}

Zanim admin zniszczy bazę, w jakikolwiek sposób, PalDefender ją zachowuje. Możesz też zachować bazę w dowolnej chwili. Zachowana baza zawiera budowle, zawartość skrzyń i maszyn oraz Pale, które tam pracują. Skrzynia gildii nie jest częścią bazy.

![Zachowane bazy](../../assets/client/stored-bases.png)

Bazy, które rozbierają gracze lub niszczą najazdy, **nie** są zachowywane.

### Przywróć ją {#put-back}

*Przywróć* w sekcji *Gildie > Zachowane bazy* albo `/putbackbase last`. Serwer działa dalej, a nikt z gildii nie musi być online.

- Nic nie powstaje podwójnie: Pale, broń i pancerze, które są już gdzie indziej, tam zostają.
- Zwykłe przedmioty, które ktoś wyjął przed zniszczeniem bazy, jednak wracają.
- Przywrócenie jest odrzucane, gdy baza nadal stoi, gdy gildii już nie ma lub ma już wszystkie bazy, na jakie może sobie pozwolić, oraz gdy inna baza jest za blisko.

### Postaw kopię {#copy}

*Kopiuj* stawia te same budowle w innym miejscu, dla dowolnej gildii. Przydaje się to do baz startowych i miejsc wydarzeń. Działa też w innym świecie: skopiuj tam plik z `PalDefender/StoredBases`.

![Kopiowanie bazy dla innej gildii](../../assets/client/copy-base.png)

- Wybierasz miejsce i kierunek. Podłoże nie jest sprawdzane: baza ze zbocza pasuje tylko na podobne zbocze.
- Pale nigdy nie są kopiowane. Zawartość skrzyń przechodzi tylko wtedy, gdy to zaznaczysz, i istnieje wtedy podwójnie.
- Limity baz gildii i świata obowiązują także dla kopii.

### Jak długo są przechowywane {#kept}

To, co PalDefender zachował sam, znika po 90 dniach albo gdy jest już 200 nowszych baz. Bazy zachowane przez ciebie zostają, dopóki ich nie usuniesz.

## Nieaktywne bazy {#inactive}

*Gildie > Nieaktywne bazy* to lista baz gildii, z których nikt nie był online od określonej liczby dni. Zaznacz te, które chcesz usunąć. PalDefender nigdy sam nie niszczy bazy.

- Przed każdą bazą PalDefender sprawdza ponownie, czy w międzyczasie ktoś z gildii był online.
- Każda jest najpierw zachowywana, więc można ją przywrócić.
- Jeśli PalDefender nie wie o każdym członku, kiedy był ostatnio online, bazy nie da się zaznaczyć.
