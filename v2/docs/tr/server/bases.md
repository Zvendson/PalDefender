# Üsler

PalDefender bütün bir üssü kaydedebilir ve daha sonra geri getirebilir. Bir üs yanlışlıkla yıkıldığında bu sizi kurtarır.

![Bir üs yıkılıyor ve geri getiriliyor](../../assets/client/undo-base.mp4)

## Kayıtlı üsler {#stored}

Bir yönetici, hangi yolla olursa olsun, bir üssü yıkmadan önce PalDefender onu kaydeder. Siz de istediğiniz zaman bir üssü kaydedebilirsiniz. Kayıtlı bir üs; yapılarını, sandıklarının ve makinelerinin içindekileri ve orada çalışan Pal'ları içerir. Lonca sandığı üssün bir parçası değildir.

![Kayıtlı üsler](../../assets/client/stored-bases.png)

Oyuncuların söktüğü veya baskınların yıktığı üsler **kaydedilmez**.

### Geri getir {#put-back}

*Loncalar > Kayıtlı üsler* altındaki *Geri getir* düğmesini veya `/putbackbase last` komutunu kullanın. Sunucu çalışmaya devam eder ve loncadan kimsenin çevrimiçi olması gerekmez.

- Hiçbir şey ikiye katlanmaz: o sırada başka bir yerde bulunan Pal'lar, silahlar ve zırhlar orada kalır.
- Üs yıkılmadan önce birinin aldığı sıradan eşyalar ise geri gelir.
- Üs hâlâ duruyorsa, lonca artık yoksa veya izin verilen üs sayısına ulaştıysa ya da başka bir üs çok yakınsa işlem reddedilir.

### Kopya kurma {#copy}

*Kopyala*, aynı yapıları başka bir yerde ve istediğiniz lonca için kurar. Başlangıç üsleri ve etkinlik alanları için idealdir. Başka bir dünyada da çalışır: `PalDefender/StoredBases` içindeki dosyayı oraya kopyalayın.

![Bir üssü başka bir lonca için kopyalama](../../assets/client/copy-base.png)

- Yeri ve yönü siz seçersiniz. Zemin denetlenmez: yamaçtaki bir üs yalnızca benzer bir yamaca uyar.
- Pal'lar asla kopyalanmaz. Sandıkların içindekiler yalnızca siz işaretlerseniz gelir ve o zaman iki kez var olur.
- Loncanın ve dünyanın üs sınırları kopyalar için de geçerlidir.

### Ne kadar süre saklanırlar {#kept}

PalDefender'ın kendiliğinden kaydettikleri 90 gün sonra veya 200 yeni kayıt oluştuğunda silinir. Sizin kaydettikleriniz siz silene kadar kalır.

## Etkin olmayan üsler {#inactive}

*Loncalar > Etkin olmayan üsler*, belirli bir gün sayısı boyunca hiçbir üyesi çevrimiçi olmayan loncaların üslerini listeler. Kaldırmak istediklerinizi işaretleyin. PalDefender bir üssü asla kendiliğinden yıkmaz.

- PalDefender her üsten önce, o arada loncadan birinin çevrimiçi olup olmadığına yeniden bakar.
- Her biri önce kaydedilir, böylece geri getirilebilir.
- PalDefender her üyenin en son ne zaman çevrimiçi olduğunu bilmiyorsa üs işaretlenemez.
