# Dari versi 1 ke 2.0

PalDefender 2.0 mengambil alih pengaturan, ban, whitelist, templat, dan aturan impormu dari versi 1.10. Ada dua hal yang mungkin perlu kamu tangani sendiri: alat yang memakai REST API, dan admin yang memakai cheat.

## Sebelum memperbarui {#before-you-update}

1. Jika versimu lebih lama dari 1.10, jalankan 1.10.2 sekali. Hanya versi itu yang mengambil alih pengaturan paling lama.
2. Buat salinan folder `PalDefender`. Kamu membutuhkannya jika ingin kembali.
3. Perbarui alatmu yang memakai REST API, lihat di bawah.

## Yang pindah dengan sendirinya {#what-moves-by-itself}

Saat pertama kali dijalankan, versi baru membaca nama lama dan menyimpan nama baru:

| Dulu | Sekarang |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (kebalikannya) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (kebalikannya) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Aturan pemain](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | Peran [Game admin](roles.md#game-admin) |

Pengaturan yang diawali `antiDupe`, serta `pvpMaxToPalDamage` dan `pveMaxToPalBanThreshold`, sudah tidak berpengaruh dan dihapus.

## Admin {#admins}

Pemain yang masuk dengan `/AdminPassword` sekarang punya peran `Game admin`. PalDefender mengisinya dari pengaturan lamamu, jadi mereka tetap boleh melakukan apa yang dulu bisa dilakukan. Siapa pun yang punya peran sendiri hanya boleh melakukan apa yang diizinkan peran itu.

## REST API {#rest-api}

Alamat-alamat lama sudah tidak ada. Masing-masing punya yang baru, lihat [pindah dari versi 1](../api/moving.md). Token dengan `REST.*` sekarang mungkin boleh melakukan jauh lebih banyak dari sebelumnya, jadi periksa tokenmu.

## Kembali ke versi lama {#going-back}

Hentikan server, pasang lagi berkas lama dan salinan folder `PalDefender`, lalu jalankan server. [Wiki versi 1](https://zvendson.github.io/PalDefender/) tetap tersedia online.
