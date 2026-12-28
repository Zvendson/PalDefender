# Ne kadar güvenli?

Pencere yalnızca bir görünümdür. Yaptığı her şey bir istektir ve sunucu yalnızca rolünüzün izin verdiklerini yanıtlar.

- **Sunucu her isteği denetler.** Değiştirilmiş bir Client, dürüst bir Client'tan fazlasını elde edemez.
- **Kimlikler sunucuda kalır.** `Players.ViewIdentity` izni yoksa PalDefender UserId, PlayerUId ve IP adreslerini göndermez. Bunlar Client'a hiç ulaşmaz.
- **Sizi adınız değil, anahtarınız tanıtır.** Client ilk açılışında bir anahtar çifti oluşturur. Sunucu yalnızca açık anahtarı bilir.
- **Anahtar size bağlıdır.** `%LOCALAPPDATA%\PalDefenderClient` içindedir ve Windows tarafından hesabınıza özel olarak şifrelenir. Başka bir bilgisayardaki kopyası işe yaramaz. Sunucu, anahtarın Steam veya Xbox hesabınıza ait olduğunu da denetler.
- **Sunucu da tanınır.** Anahtarı değişirse pencere sizi uyarır.
- **Bağlantı şifrelidir**: X25519, XChaCha20-Poly1305 ve Ed25519. Tek kullanımlık şifreler asla gönderilmez; Client yalnızca onları bildiğini kanıtlar.
- **Her şey kayda geçer.** Yöneticilerin yaptıkları geçmişte yer alır ve diğer yöneticiler bunları okuyabilir.

## Neler yapabilirsiniz {#you}

- Herkese yalnızca ihtiyaç duyduğu rolü verin. [Roller](../server/roles.md)
- Tek kullanımlık bir şifreyi asla herkese açık bir kanalda paylaşmayın.
- Ekibinizden biri ayrılır ayrılmaz rolünü *Yöneticiler* sayfasından alın.
- Sunucunun `AdminClient.json` dosyasını veya bilgisayarınızdaki `Identity.key` dosyasını asla paylaşmayın.

## Yeni bilgisayar mı? {#new-pc}

Anahtar taşınamaz. Bir yöneticiden yeni bir davet isteyin. Tek sunucu sahibi sizseniz sunucu kapalıyken `AdminClient.json` içinde `Admins` altındaki kaydınızı silin: bir sonraki başlatmada sunucunun sahibi olmaz ve yeni bir tek kullanımlık şifre gösterilir.
