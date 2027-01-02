# SSS

## Genel {#general}

??? question "Oyuncularımın bir şey kurması gerekiyor mu?"
    Hayır. PalDefender sunucuda çalışır. Oyuncular Steam, Xbox, PlayStation ve Mac üzerinden her zamanki gibi katılır. Client'ı yalnızca pencereyi isteyen yöneticiler kurar.

??? question "Sürüm 1.10.2 mi, sürüm 2 mi?"
    Sunucunuzun sorunsuz çalışması gerekiyorsa 1.10.2'yi kullanın. Yönetici penceresini, rolleri veya etkinlikleri istiyorsanız ve hatalar sizi rahatsız etmiyorsa sürüm 2'yi kullanın.

??? question "Ücreti ne kadar?"
    Ücretsizdir. Beğendiyseniz bizi [Ko-fi](https://ko-fi.com/T6T014OZZB) üzerinden destekleyebilirsiniz.

??? question "Çapraz oyunla çalışır mı?"
    Evet. PalDefender tüm platformlardaki oyunculara aynı şekilde davranır. Tek fark şu: bir hesaba rol verme yalnızca Steam oyuncuları için mümkündür. Diğer herkes tek kullanımlık bir şifre veya kendine ait bir şifre kullanır.

??? question "Tek oyunculu modda veya oyunun içinden sunucu açtığımda çalışır mı?"
    Hayır. Özel (dedicated) bir sunucu gerekir.

??? question "Sunucuyu yavaşlatır mı?"
    Bunu fark etmemeniz gerekir. Geçmiş ve dosyalar oyundan ayrı olarak yazılır, böylece sunucu diski beklemez. Yalnızca `logAllDamage` gibi ayrıntılı günlükler çok veri yazar.

??? question "UE4SS ve diğer modlarla çalışır mı?"
    Evet, PalDefender Windows'ta UE4SS ile birlikte çalışır. Bir şey bozulursa sunucuyu önce yalnızca PalDefender ile çalıştırın, ardından modları birer birer ekleyin.

??? question "PalDefender veri topluyor mu?"
    Bize bir sunucunun çalıştığını, sürümlerini ve oyuncu sayısını bildirir. Adları, kimlikleri, IP adreslerini veya sohbeti asla göndermez. [Neler gönderdiğine](server/index.md#privacy) bakın.

## Kurulum {#installing}

??? question "Çalıştığını nasıl anlarım?"
    Konsolda `PalDefender Anti Cheat v2.0.0 loaded!` yazar ve sunucu programının yanında bir `PalDefender` klasörü bulunur.

??? question "PalDefender klasörü yok."
    Windows'ta `PalDefender.dll` ve `d3d9.dll` dosyalarının ikisinin de `Pal/Binaries/Win64` içinde olduğunu ve bir antivirüsün onları taşımadığını kontrol edin. Linux'ta `LD_PRELOAD` içindeki tam yolu ve sunucunun `Pal/Binaries/Linux` klasörüne yazma izni olduğunu kontrol edin.

??? question "Sunucu başlarken çöküyor."
    1. Diğer tüm modları çıkarın ve yeniden deneyin.
    2. PalDefender'ın en yeni sürüm olduğunu ve oyunun sürümüne uyduğunu kontrol edin.
    3. Windows'ta [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) paketini kurun.
    4. `PalDefender` klasörünün adını değiştirin ve yeniden başlatın. Şimdi çalışıyorsa sorunun nedeni dosyalarınızdan biriydi.
    5. [Discord](https://discord.gg/bdTxPbwSEW) üzerinden sorun ve `PalDefender/Crashes` içindeki `Report.txt` dosyasını ekleyin.

??? question "Palworld güncellendi. Şimdi ne yapmalıyım?"
    Sunucuyu güncellemeden önce PalDefender'ın yeni bir sürümü olup olmadığına bakın. Eski bir sürüm yeni oyunla başlamayabilir; bu durumda sunucu varsayılan olarak korumasız çalışmak yerine durur. Client için de yeni bir sürüm gerekir.

??? question "Barındırma firmam DLL dosyası yüklememe izin vermiyor."
    Destek ekibine modlara izin verip vermediklerini sorun. [İş ortağımızda](partnerships.md) sunucunuzun tüm dosyalarına erişebilirsiniz.

## Yöneticiler ve roller {#admins}

??? question "Sunucu sahibinin ilk şifresini kaybettim."
    Sunucunun sahibi olmadığı sürece her başlatmada yeni bir şifre oluşturulur. Konsola, günlüğe veya `PalDefender/AdminClientOwnerPassword.txt` dosyasına bakın.

??? question "Başka biri sunucu sahibi oldu veya anahtarımı kaybettim."
    Sunucuyu durdurun, `PalDefender/AdminClient.json` içinde `Admins` altındaki yanlış veya eski sahibi silin ve sunucuyu başlatın. Sahibi olmayan sunucu yeni bir tek kullanımlık şifre oluşturur.

??? question "Yönetici komutlarım bir beyaz liste yüzünden reddediliyor."
    Oyunun yönetici şifresi yalnızca `adminIPs` içindeki adreslerden çalışır. Kendi adresinizi `Config.json` dosyasına ekleyin ve RCON üzerinden `/reloadcfg` yazın veya sunucuyu yeniden başlatın. `useAdminWhitelist` ayarını da kapatabilirsiniz, ama o zaman şifreyi öğrenen herkes yönetici olur. En iyisi kendinize bir [rol](server/roles.md) verin.

??? question "Client'ı olmayan bir yönetici komut kullanabilir mi?"
    Evet. Rolü olan yöneticiler komutları sohbete yazar. Rol şifre istiyorsa `/login` ile giriş yaparlar.

??? question "Bir komut neden rolümün buna izin vermediğini söylüyor?"
    Her komut bir izin gerektirir. Hangisi olduğu [komut listesinde](server/commands.md) yazar; sunucu sahibi bu izni rolünüzde işaretleyebilir.

??? question "Bir oyuncu için hangi kimliği kullanmalıyım?"
    UserId değerini, örneğin `steam_76561190000000000`. `/iwantplayerlist`, kimlikleri oyunun oyuncu listesinde gösterir. Pencerede ise ada tıklamanız yeterlidir.

## Hileler ve yasaklar {#cheats}

??? question "Birini yanlışlıkla yasakladım."
    Yasağı *Yasaklar* sayfasından kaldırın veya `/unban <player>` yazın. IP yasağı için `/unbanip <address>` yazın.

??? question "Kendimi yasakladım."
    Yasağı RCON üzerinden kaldırın veya sunucuyu durdurup `PalDefender/Banlist.json` içindeki kaydınızı silin.

??? question "Dürüst bir oyuncu atıldı."
    Gecikme ve modlar hile gibi görünebilir. Neyin fark edildiğine bakın ve o denetimi kapatın veya gevşetin; [boş yere atılma](server/moderation.md#false) bölümüne bakın. Lütfen bize de haber verin.

??? question "Kimseyi cezalandırmadan yalnızca nasıl izlerim?"
    `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` ve `shouldIPBanCheaters` ayarlarını kapatın. PalDefender hileleri yine engeller ve günlüğe yazar.

??? question "Nasıl denerim?"
    `/imcheater` yazın. Sunucunuzun bir hileciye ne yaptığını gösterir. Yöneticiyseniz size yalnızca bilgi verilir.

??? question "Yöneticiler de yakalanır mı?"
    Hile durdurulur, ama denetimler yöneticileri asla atmaz veya yasaklamaz. Diğer yöneticilere haber verilir. Bir role tek tek hileler için izin verilebilir; [yöneticilerin hileleri](server/roles.md#cheats) bölümüne bakın.

## Dünya {#world}

??? question "Bir üs yıkıldı. Geri alabilir miyim?"
    Bir yönetici yıktıysa: evet, [tek tıklamayla](server/bases.md#put-back). Bir baskın veya oyuncuların kendisi yıktıysa: yalnızca biri onu önceden kaydettiyse. Aksi hâlde dünyanın bir yedeği gerekir.

??? question "Bir üssü taşıyabilir miyim?"
    Evet. Üssü kaydedin, yeni yere bir [kopyasını](server/bases.md#copy) kurun ve eskisini yıkın. Pal'lar kopyayla birlikte gelmez.

??? question "Bir teknolojiyi veya silahı nasıl yasaklarım?"
    Bir [oyuncu kuralıyla](server/zones-and-rules.md#player-rules).

??? question "Etkinliğim neden çalışmıyor?"
    *Etkinlikler* sayfasındaki listeye bakın: bir sonraki çalışma zamanını ve son çalışmanın sonucunu gösterir. Çoğu zaman çevrimiçi oyuncu sayısı yetersizdir veya etkinlik sona ermiştir. *Şimdi çalıştır* ile deneyebilirsiniz.

??? question "Etkinliğimin saati yanlış."
    Pencerede kendi bilgisayarınızın saatini yazarsınız. `Events.json` dosyasında ise günlük saat sunucunun saatine göredir ve bu çoğu zaman UTC'dir.

??? question "Şablonum veya çağrım çalışmıyor."
    Dosya geçerli JSON olmalı ve doğru klasörde bulunmalıdır; kimlikler de tam olarak doğru yazılmalıdır. Neyin yanlış olduğu günlükte yazar. [Şablonlar](server/pal-templates.md#help) ve [çağrılar](server/summons.md#check) sayfalarına bakın.

## Pencere {#client}

??? question "Kısayol tuşu hiçbir şey yapmıyor. Neden?"
    Pencere, PalDefender çalıştıran ve yönetici Client'ı açık olan sunucularda açılır; bunun için orada yönetici olmanız veya sunucunun şifre kabul etmesi gerekir. Başka her yerde tuş oyuna aittir. [Giriş yapma](client/sign-in.md#no-window) sayfasına bakın.

??? question "Her seferinde şifre girmem gerekiyor mu?"
    Hayır. İstemci bu bilgisayarda kendi anahtarını oluşturur ve sunucu onu hatırlar. Sonrasında katıldığında giriş yapmış olursun.

??? question "Hem Steam oyununu hem de Xbox uygulamasındakini kullanıyorum."
    İstemci ikisinde de çalışır. Sunucu için bunlar iki ayrı hesaptır; her birinin kendi anahtarı vardır ve ayrı davet ister.

??? question "Oyuncular bunu kullandığımı görebilir mi?"
    Pencere yalnızca senin bilgisayarında çizilir. Onunla yaptıklarını sunucu gerçekleştirir ve PalDefender bunları, diğer yöneticilerin okuyabileceği geçmişine yazar.

??? question "Oyun güncellendi ve pencere kayboldu."
    İstemci yalnızca tanıdığı oyun sürümlerinde başlar. En yeni sürümünü edin; oyunun yanındaki PalDefenderClient.log hangi sürümleri tanıdığını yazar.

??? question "Oyun koluyla kullanabilir miyim?"
    Evet, [oyun kolu](client/settings.md#controller) bölümüne bakın.

??? question "PlayStation veya Xbox konsolları için bir pencere var mı?"
    Hayır, konsollarda mod çalışmaz. Oradaki yöneticiler sohbetteki komutları kullanır.

??? question "Ayarlarım nerede?"
    PalDefenderClient.dll dosyasının yanındaki PalDefenderClient.json dosyasında. Baştan başlamak için o dosyayı silin.

## Programlar {#programs}

??? question "REST API 401 veya 403 yanıtı veriyor."
    `401`: jeton bilinmiyor. `Authorization: Bearer <token>` satırını ve dosyanın adının `TokenExample.json` olmadığını kontrol edin. `403`: jetonun izni yok; yanıtta hangi iznin gerektiği yazar.

??? question "Programım 2.0 sürümüyle çalışmayı bıraktı."
    Adresler değişti. [Sürüm 1'den geçiş](api/moving.md) sayfasına bakın.

??? question "Harfler RCON üzerinden bozuk geliyor."
    Komutu Base64 olarak gönderin ([RCON](server/rcon.md#base64) sayfasına bakın) veya [REST API](api/index.md) kullanın.

??? question "Discord'a hiçbir şey gelmiyor."
    Webhook adresini ve gereken duyurunun açık olup olmadığını kontrol edin. [Discord](server/logs-and-discord.md#discord) bölümüne bakın. Discord'un bir mesajı neden reddettiği günlükte yazar.

## Yardım {#help}

??? question "Nereden yardım alabilirim?"
    [Discord](https://discord.gg/bdTxPbwSEW) sunucumuzdan. PalDefender'ın ve oyunun sürümlerini, ne yaptığınızı ve ne olduğunu yazın; `PalDefender/Logs` içindeki en yeni dosyayı da ekleyin.

??? question "Bir hatayı veya yeni bir hileyi nereye bildiririm?"
    [GitHub](https://github.com/Ultimeit/PalDefender/issues) üzerinden bildirin. Başkaları bunu kötüye kullanabilecekse bunun yerine Discord'da bir moderatöre özelden yazın.
