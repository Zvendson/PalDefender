# Sürüm 1'den 2.0'a

PalDefender 2.0; ayarlarınızı, yasaklarınızı, beyaz listenizi, şablonlarınızı ve içe aktarma kurallarınızı sürüm 1.10'dan devralır. İki şey sizden biraz iş isteyebilir: REST API kullanan araçlar ve hile kullanan yöneticiler.

## Güncellemeden önce {#before-you-update}

1. Sürümünüz 1.10'dan eskiyse 1.10.2'i bir kez başlatın. En eski ayarları yalnızca o sürüm devralır.
2. `PalDefender` klasörünün bir kopyasını alın. Geri dönmek isterseniz ona ihtiyacınız olur.
3. REST API kullanan araçlarınızı güncelleyin, aşağıya bakın.

## Kendiliğinden taşınanlar {#what-moves-by-itself}

İlk başlatmada eski adlar okunur ve yeni adlarla kaydedilir:

| Eski | Yeni |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (anlamı tersine döndü) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (anlamı tersine döndü) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Oyuncu kuralları](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | [Game admin](roles.md#game-admin) rolü |

Adı `antiDupe` ile başlayan ayarlar ile `pvpMaxToPalDamage` ve `pveMaxToPalBanThreshold` artık bir işe yaramıyordu ve kaldırıldı.

## Yöneticiler {#admins}

`/AdminPassword` ile giriş yapan oyuncular artık `Game admin` rolünü taşır. PalDefender bu rolü eski ayarlarınıza göre doldurur, böylece daha önce yapabildiklerini yapabilirler. Kendi rolü olan kişi yalnızca o rolün izin verdiklerini yapabilir.

## REST API {#rest-api}

Eski adresler artık yok. Her birinin yenisi vardır, [sürüm 1'den geçiş](../api/moving.md) sayfasına bakın. `REST.*` içeren bir jeton artık eskisinden çok daha fazlasını yapabilir, bu yüzden jetonlarınızı gözden geçirin.

## Geri dönme {#going-back}

Sunucuyu durdurun, eski dosyaları ve `PalDefender` klasörünün kopyasını geri koyun ve sunucuyu başlatın. [Sürüm 1 wikisi](https://zvendson.github.io/PalDefender/) çevrimiçi kalır.
