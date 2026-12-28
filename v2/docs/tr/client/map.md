# Harita

Her oyuncu ve her üsle birlikte bütün dünya, canlı olarak. Ayrıntılarını görmek için birine tıklayın. Bir yere sağ tıklayarak oraya ışınlanabilir, orada bir şey çağırabilir, çevresindeki yapıları listeleyebilir veya koordinatlarını kopyalayabilirsiniz.

![Haritanın tamamı](../../assets/client/map-whole.png)

![Bir yerin menüsü](../../assets/client/map-menu.png)

![Haritadan ışınlanma](../../assets/client/map-teleport.mp4)

!!! tip "Karaya ışınlanın"
    Açık suda deniz tabanına inersiniz.

## Üsler ve yapılar {#bases}

Bir üsse tıkladığınızda yapıları; yaşları, canları ve inşa edenleriyle listelenir. Tek bir yapıyı veya üssün tamamını yıkabilirsiniz. PalDefender üssü önce kaydeder, böylece üs [geri getirilebilir](../server/bases.md).

![Bir üs ve yapıları](../../assets/client/map-base.png)

Yaş, duvardaki saate göre değil, oyunun zamanına göredir: uyuyarak geçirilen bir gece saatler olarak sayılır.

## Bölgeler {#zones}

Haritanın üstündeki *Yeni bölge* ile bir bölge çizersiniz:

1. *Daire çiz*: farenin düğmesine merkezde basın ve çekin. *Köşeli alan çiz*: köşelere sırayla tıklayın ve alanı çift tıklamayla kapatın.
2. Uyana kadar kenarı veya köşeleri çekin; taşımak için içinden tutup sürükleyin.
3. Bölgeye bir ad, bir renk ve [kurallar](../server/zones-and-rules.md) verin, ardından *Kaydet* düğmesine basın. Bundan önce sunucuda hiçbir şey değişmez.

![Bir bölge ve kuralları](../../assets/client/zones.png)

## İzler {#trails}

Bir oyuncunun menüsündeki *İzini göster*, son bir saatte, günde veya haftada nerelere gittiğini çizer; oyuncu çevrimdışıyken de çalışır. Zamanı görmek için fareyi izin üzerinde tutun veya kaydırıcıyla izi takip edin.

## Isı haritası {#heatmap}

*Isı haritası*, oyuncuların nerede vakit geçirdiğini veya olayların nerede gerçekleştiğini gösterir: ölümler, yakalamalar, yapılar ve daha fazlası. Bir pazar veya arena için iyi bir yer bulmaya yardımcı olur.

![Oyuncuların vakit geçirdiği yerler](../../assets/client/map-heat.png)

İzler ve ısı haritası için [ayarlarda](../server/settings.md#history) `recordPositions` açık olmalıdır.
