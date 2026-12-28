# Tüm dosyalar

PalDefender'ın sakladığı her şey `PalDefender` klasöründedir: Windows'ta `Pal/Binaries/Win64`, Linux'ta `Pal/Binaries/Linux` içinde.

| Dosya veya klasör | İçindekiler |
| --- | --- |
| `Config.json` | [Ayarlar](settings.md) |
| `AdminClient.json` | [Roller](roles.md), yöneticiler, davetler ve sunucunun anahtarı. Asla paylaşmayın. |
| `AdminClientOwnerPassword.txt` | İlk sunucu sahibi için tek kullanımlık şifre, kullanılana kadar |
| `Banlist.json` | [Yasaklar](moderation.md#bans) |
| `WhiteList.json` | [Beyaz liste](moderation.md#whitelist) |
| `Moderation.json` | Kayıtlı nedenler, notlar ve uyarılar |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Şikâyetler, ekip sohbeti ve çevrimdışı oyuncular için hediyeler |
| `Players.json` | Şimdiye kadar katılan her oyuncu; adları, IP adresleri ve oyun süresiyle. `savePlayerIPs` kapalıysa adresler kaydedilmez. |
| `Zones.json`, `PlayerRules.json` | [Bölgeler ve oyuncu kuralları](zones-and-rules.md) |
| `Events.json` | [Etkinlikler](events.md) |
| `Kits.json` | [Kitler](../client/creative.md#kits) |
| `Undo.json` | Yöneticilerin son zamanlarda verdikleri ve sildikleri |
| `History.db` | [Geçmiş](logs-and-discord.md#history) |
| `StoredBases/` | [Kayıtlı üsler](bases.md) |
| `DeletedBases/` | Yıkılan her üssün içindekiler, okunabilir biçimde |
| `Pals/Templates/` | [Pal şablonları](pal-templates.md) |
| `Pals/Summons/` | [Çağrılar](summons.md) |
| `Pals/ImportRules/` | [İçe aktarma kuralları](import-rules.md) |
| `Pals/Deleted/` | Bir yöneticinin sildiği her Pal'ın kopyası |
| `RESTAPI/` | [REST API](../api/index.md) ayarları ve jetonları |
| `Logs/` | [Günlük dosyaları](logs-and-discord.md#logs) |
| `Crashes/` | Her [çökme](logs-and-discord.md#crashes) için bir rapor |

## Elle düzenleme {#editing}

- `Config.json`, `WhiteList.json` veya `Banlist.json` içinde bir değişiklik yaptıktan sonra `/reloadcfg` yazın.
- `Zones.json`, `PlayerRules.json`, `Events.json` ve `Moderation.json` kendiliğinden yeniden okunur.
- Bir dosyada hata varsa PalDefender bunu günlüğe yazar, elindeki verileri korur ve dosyanızın üzerine yazmaz.

## Yedekler {#backups}

Ara sıra bütün klasörü kopyalayın; en iyisi sunucu kapalıyken. Klasör sunucunun dünyasına aittir: kayıtlı üsler, hediyeler ve geri alma başka bir dünyada çalışmaz; [üs kopyaları](bases.md#copy) bunun dışındadır.
