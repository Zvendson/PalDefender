# PalDefender'ı kurma

Windows veya 64 bit Linux üzerinde özel bir Palworld sunucusu gerekir. Henüz sunucunuz yoksa [iş ortağımıza](../partnerships.md) bakın.

!!! warning "Sürüm 2 beta aşamasında"
    Hâlâ hatalar içerebilir. Önce sunucunuzun bir kopyasında deneyin ve neyin çalışmadığını bize bildirin. Kararlı sürüm 1.10.2'dir ve [kendi wikisi](https://ultimeit.github.io/PalDefender/) vardır.

Sürüm 2'nin en yeni betasını [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases) sayfasından indirin.

## Windows {#windows}

1. Sunucuyu durdurun.
2. `PalDefender_Windows.zip` dosyasını açın. İçinde `PalDefender.dll` ve `d3d9.dll` bulunur.
3. İki dosyayı da `Pal/Binaries/Win64` klasörüne, `PalServer-Win64-Shipping.exe` dosyasının yanına koyun.
4. Sunucuyu her zamanki gibi başlatın.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Discord ve kalp atışı (heartbeat) için `libcurl4` gerekir (Debian ve Ubuntu'da `sudo apt install libcurl4`). O olmadan da diğer her şey çalışır. ARM sunucuları desteklenmez.

1. Sunucuyu durdurun.
2. `PalDefender_Linux.zip` dosyasını açın ve `PalDefender.so` dosyasını `Pal/Binaries/Linux` klasörüne koyun.
3. Sunucuyu çalıştıran kullanıcının o klasöre yazabildiğinden emin olun.
4. Sunucuyu, PalDefender ilk sırada yüklenecek şekilde başlatın. Yol, tam yol olmalıdır:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

systemd kullanıyorsanız birimin `[Service]` bölümüne şunu ekleyin:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Sunucuyu bir kabuk betiği başlatıyorsa `exec` kullanın. `docker stop` sunucuya ancak böyle ulaşır ve PalDefender kapanmadan önce dünyayı kaydeder.

## Linux'ta Windows sunucusu {#windows-server-on-linux}

Windows sürümü Wine veya Proton üzerinden de çalışır. Windows adımlarını izleyin. Wine veya Proton kurulumu size aittir.

## Çalışıyor mu? {#is-it-running}

Sunucu başlarken konsolda şöyle yazar:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` çoğunlukla PalDefender'ın klasörünü oluşturamadığı anlamına gelir. Sunucunun, dosyanın bulunduğu yere yazıp yazamadığını kontrol edin. Varsayılan olarak sunucu bu durumda durur, böylece asla korumasız çalışmaz.

## Güncelleme {#update}

1. Yeni sürümün notlarını okuyun. Sürüm 1'den geçiyorsanız [bu sayfayı](upgrade.md) okuyun.
2. Sunucuyu durdurun ve `PalDefender` klasörünün bir kopyasını alın.
3. Dosyaları yenileriyle değiştirin ve sunucuyu başlatın.

Güncelleme, yaptığınız ayarları asla değiştirmez. Yeni ayarlar varsayılan değerleriyle eklenir.

## Kaldır {#remove}

Sunucuyu durdurun ve `PalDefender.dll` ile `d3d9.dll` dosyalarını silin veya `LD_PRELOAD` satırını kaldırın. `PalDefender` klasöründe ayarlarınız, yasaklarınız ve geçmişiniz bulunur. Klasörü yalnızca bunlara artık ihtiyacınız yoksa silin.
