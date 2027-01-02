# Client'ı kurma

Client, kendi oyununuza koyacağınız iki dosyadan oluşur. Sunucuda PalDefender 2.0 gerekir.

1. `PalDefenderClient.zip` dosyasını [GitHub Releases](https://github.com/Zvendson/PalDefender/releases) sayfasından indirin.
2. Oyunu kapatın.
3. `d3d9.dll` ve `PalDefenderClient.dll` dosyalarını oyunun klasörüne koyun:

| Oyun | Klasör |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, `Palworld-Win64-Shipping.exe` dosyasının yanı |
| Xbox uygulaması | `Pal/Binaries/WinGDK`, `Palworld-WinGDK-Shipping.exe` dosyasının yanı |

4. Oyunu başlatın. Sizi bir karşılama penceresi selamlar.

![Karşılama penceresi](../../assets/client/welcome.png)

!!! tip "Klasörü bulma"
    **Steam**: Palworld'e sağ tıklayın, ardından Yönet ve Yerel dosyalara gözat seçeneklerini seçin. **Xbox uygulaması**: oyunun yanındaki üç noktaya tıklayın, ardından Yönet, Dosyalar ve Gözat seçeneklerini seçin.

!!! warning "Aynı adı taşıyan iki farklı dosya"
    Sunucuda da bir `d3d9.dll` vardır, ama o başka bir dosyadır. Oyununuz için `PalDefenderClient.zip` içindekini, sunucu için `PalDefender_Windows.zip` içindekini kullanın.

## İlk ayarlarınız {#setup}

Karşılama penceresi kısayol tuşunu, oyun kolunu, dili ve görünümü sorar. Hepsini daha sonra *Ayarlar* sayfasında değiştirebilirsiniz.

![Kısayol tuşunu, oyun kolunu ve görünümü seçme](../../assets/client/welcome-setup.png)

## Xbox uygulamasının oyununda {#xbox}

Aynı iki dosya orada da çalışır. Sunucu için Steam oyununuz ile Xbox oyununuz iki ayrı hesaptır; bu yüzden her birine ayrı bir davet gerekir.

![Xbox uygulamasının oyunundaki pencere](../../assets/client/xbox.png)

## Oyun güncellendikten sonra {#update}

Client, oyunun belirli sürümlerini tanır. Yeni bir sürümde, yeni bir Client çıkana kadar kapalı kalır ve bunu oyunun yanındaki `PalDefenderClient.log` dosyasına yazar. Oyunun kendisi her zamanki gibi çalışır. Yeni sürümü indirin ve iki dosyayı da değiştirin.

## Kaldır {#remove}

`d3d9.dll` ve `PalDefenderClient.dll` dosyalarını silin. Ayarlarınız, onların yanındaki `PalDefenderClient.json` dosyasındadır.
