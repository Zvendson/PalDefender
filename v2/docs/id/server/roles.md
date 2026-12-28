# Peran dan izin

Peran menentukan apa yang boleh dilakukan seorang admin di jendela dan dengan perintah di obrolan. Server memeriksa setiap tindakan.

![Admin dan peran di sebuah server](../../assets/client/admins.png)

## Peran-perannya {#roles}

| Peran | Untuk |
| --- | --- |
| `Owner` | Kamu. Boleh melakukan segalanya. Peran ini tidak bisa diubah, dan server selalu mempertahankan satu pemilik. |
| `Admin` | Orang yang kamu percaya. Hampir segalanya, kecuali mengundang admin, mengedit peran, dan memakai cheat. |
| `Moderator` | Para pembantu. Memantau, memperingatkan, kick, ban, teleport, dan menjawab laporan, tetapi tidak memberi apa pun. |
| `Viewer` | Hanya melihat: pemain, peta, guild, dan statistik. |
| `Game admin` | Siapa pun yang masuk dengan kata sandi admin bawaan game dan tidak punya peran lain, lihat [di bawah](#game-admin). |

*Peran baru* di halaman *Admin* membuat peranmu sendiri: sebuah nama dan daftar tindakan yang dicentang. Perubahan langsung berlaku, juga untuk admin yang sedang online.

![Membuat peran](../../assets/client/role-editor.png)

- Tidak ada yang bisa memberi izin yang tidak dimilikinya, atau mengubah peran yang boleh melakukan lebih dari dirinya.
- Awalnya hanya pemilik yang boleh mengedit peran. `Roles.Manage` mengizinkan peran lain melakukannya juga.
- Peran yang dimiliki seseorang tidak bisa dihapus.

## Memberi peran kepada seseorang {#giving}

Ada dua cara. Keduanya ada di halaman *Admin*.

**Dengan kata sandi sekali pakai** (bisa untuk semua yang punya klien): *Undang seseorang*, pilih perannya, lalu teruskan kata sandinya. Pemain itu bergabung, menekan `Insert`, dan memasukkannya. Kata sandi hanya berlaku sekali, dan hanya selama waktu yang kamu pilih.

**Kepada akun** (pemain Steam, juga tanpa klien): *Beri peran kepada akun*, lalu pilih pemain atau ketik UserId. Perannya berlaku begitu pemain itu bergabung.

!!! warning "Peran untuk akun membutuhkan pemeriksaan akun"
    PalDefender baru memberikan peran seperti itu setelah game mengonfirmasi akunnya. Itu tidak terjadi untuk pemain aplikasi Xbox, dan di server yang berjalan dengan `-NoSteam` atau `bUseAuth=False`, tempat siapa pun bisa berpura-pura menjadi orang lain. Di sana, pakai kata sandi sekali pakai, atau kata sandi sendiri. Ini tidak menghalangi siapa pun untuk bermain.

## Kata sandi sendiri {#passwords}

*Meminta kata sandi sendiri dari setiap pemilik peran ini* membuat sebuah peran lebih aman: adminnya memasukkan kata sandi setiap kali bergabung, dan sebelum itu perannya tidak mengizinkan apa pun.

- Dengan klien, jendela yang memintanya.
- Tanpa klien: `/setlogin <password>` pertama kali, `/login <password>` seterusnya.
- Setelah lima kali salah kata sandi, pemain harus bergabung lagi.
- Lupa? Pakai *Atur ulang kata sandi* di halaman *Admin*. Server hanya menyimpan hash Argon2id dengan salt dan tidak bisa menampilkan kata sandinya kepada siapa pun.

## Admin game {#game-admin}

Siapa pun yang masuk dengan `/AdminPassword` atau `/adminlogin` dan tidak punya peran sendiri mendapat peran `Game admin`. Kamu bisa mengubah apa yang diizinkannya, tetapi tidak bisa mengganti nama atau menghapusnya. Peran ini hanya untuk perintah: kata sandi admin tidak membuka jendela.

Yang punya peran sendiri hanya mendapat apa yang diizinkan peran itu, juga dengan kata sandi admin. `useAdminWhitelist` dan `adminIPs` menentukan dari alamat mana kata sandi itu berlaku.

## Cheat untuk admin {#cheats}

Admin tidak pernah di-kick atau di-ban oleh pemeriksaan cheat. Cheat-nya tetap dihentikan, dan admin lain diberi tahu. Supaya sebuah peran benar-benar boleh memakai cheat, centang cheat itu di *Cheat yang diizinkan PalDefender*. Setelah itu pemeriksaan membiarkannya dan tidak ada yang diberi tahu.

Tidak ada yang bisa mematikan pemeriksaan terhadap permintaan yang membuat server crash atau yang datang atas nama pemain lain.

## Tidak pernah diizinkan {#denied}

*Tidak pernah diizinkan* di editor peran mengalahkan semua yang diberikan peran itu. Contohnya peran yang punya semua dari *Pemain* tetapi tidak boleh memberi item: centang *Pemain*, dan larang *Beri item*.

## Di dalam berkas {#file}

Peran ada di `PalDefender/AdminClient.json`. `Players.*` berarti semua yang diawali `Players.`, dan `*` berarti segalanya.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` di berkas ini mematikan jendela untuk semua orang di server ini.

## Semua izin {#permissions}

Tanda centang menunjukkan apa yang dimiliki tiap peran di server baru. Pemilik punya semuanya. Beberapa izin mencakup izin lain: yang boleh mem-ban juga boleh mencabut ban, dan yang boleh mengubah sesuatu juga boleh melihatnya.

[REST API](../api/index.md#permissions) punya izinnya sendiri, yang diawali `REST.`

### Pemain {#p-players}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Lihat pemain dan profilnya | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Lihat ID dan alamat IP | ✓ | ✓ | |
| `Players.Kick` | Keluarkan pemain | ✓ | ✓ | |
| `Players.Ban` | Ban pemain | ✓ | ✓ | |
| `Players.Unban` | Buka ban pemain | ✓ | ✓ | |
| `Players.ViewBans` | Lihat siapa yang diblokir | ✓ | ✓ | |
| `Players.Warn` | Peringatkan pemain | ✓ | ✓ | |
| `Players.ViewNotes` | Baca catatan dan peringatan tentang pemain | ✓ | ✓ | |
| `Players.AddNote` | Tulis catatan tentang pemain | ✓ | ✓ | |
| `Players.DeleteNote` | Hapus catatan dan cabut peringatan | ✓ | | |
| `Players.SaveReason` | Simpan alasan untuk semua admin | ✓ | | |
| `Players.DeleteReason` | Hapus alasan tersimpan | ✓ | | |
| `Players.ViewGifts` | Lihat hadiah untuk pemain yang offline | ✓ | | |
| `Players.CancelGift` | Cabut hadiah untuk pemain yang offline | ✓ | | |
| `Players.TeleportTo` | Teleportasi ke pemain | ✓ | ✓ | |
| `Players.Watch` | Pantau pemain | ✓ | ✓ | |
| `Players.Bring` | Bawa pemain ke diri sendiri | ✓ | ✓ | |
| `Players.Hurt` | Melukai pemain | ✓ | | |
| `Players.Kill` | Membunuh pemain | ✓ | | |
| `Players.GiveItem` | Beri item | ✓ | | |
| `Players.DeleteItem` | Hapus item | ✓ | | |
| `Players.GivePal` | Beri Pal | ✓ | | |
| `Players.GiveEgg` | Beri telur | ✓ | | |
| `Players.DeletePal` | Hapus Pal | ✓ | | |
| `Players.Undo` | Urungkan pemberian dan penghapusan oleh admin | ✓ | | |
| `Players.GiveExp` | Beri pengalaman | ✓ | | |
| `Players.SetMoney` | Ubah uang | ✓ | | |
| `Players.SetRelic` | Ubah patung | ✓ | | |
| `Players.ChangeStatusPoints` | Ubah poin status | ✓ | | |
| `Players.ChangeTechnologyPoints` | Ubah Poin Teknologi | ✓ | | |
| `Players.ChangeAncientPoints` | Ubah Poin Teknologi Kuno | ✓ | | |
| `Players.LearnTechnology` | Beri teknologi | ✓ | | |
| `Players.ForgetTechnology` | Cabut Teknologi | ✓ | | |

### Log langsung {#p-log}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Lihat siapa yang masuk, keluar, dan curang | ✓ | ✓ | ✓ |

### Markas {#p-bases}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Lihat Markas dan bangunan | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Hancurkan seluruh markas | ✓ | | |
| `Bases.DestroyInactive` | Hancurkan markas yang tidak dipakai siapa pun lagi | ✓ | | |
| `Bases.DestroyBuilding` | Hancurkan satu bangunan | ✓ | | |
| `Bases.ViewStored` | Melihat markas tersimpan | ✓ | | |
| `Bases.Store` | Menyimpan markas | ✓ | | |
| `Bases.PutBack` | Mengembalikan markas tersimpan | ✓ | | |
| `Bases.PlaceCopy` | Mendirikan salinan markas tersimpan | ✓ | | |
| `Bases.DeleteStored` | Menghapus markas tersimpan | ✓ | | |

### Peta {#p-map}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Lihat peta | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Teleportasi ke markas | ✓ | ✓ | |
| `Map.TeleportToPoint` | Teleportasi ke mana saja di peta | ✓ | ✓ | |
| `Map.GoBack` | Kembali setelah teleportasi | ✓ | ✓ | |

### Riwayat {#p-history}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Baca riwayat dan obrolan | ✓ | ✓ | |

### Statistik {#p-statistics}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Lihat statistik | ✓ | ✓ | ✓ |

### Kreatif {#p-creative}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Munculkan Pal | ✓ | | |
| `Creative.SpawnNpc` | Munculkan NPC | ✓ | | |
| `Creative.Summon` | Jalankan pemanggilan | ✓ | | |
| `Creative.GiveKit` | Beri kit | ✓ | | |
| `Creative.SaveKit` | Buat dan ubah kit | ✓ | | |
| `Creative.DeleteKit` | Hapus kit | ✓ | | |
| `Creative.ResetOilrig` | Atur ulang Rig Minyak dan apa pun yang hancur di dalamnya | ✓ | | |
| `Creative.RestoreLaunchers` | Pasang kembali peluncur misil yang hancur di dunia terbuka | ✓ | | |

### Guild {#p-guilds}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Lihat Guild | ✓ | ✓ | ✓ |
| `Guilds.Create` | Buat Guild | ✓ | | |
| `Guilds.Rename` | Ganti nama Guild | ✓ | | |
| `Guilds.SetRank` | Ubah peringkat Guild | ✓ | | |
| `Guilds.Join` | Masukkan pemain ke Guild | ✓ | | |
| `Guilds.Leave` | Keluarkan pemain dari guild | ✓ | | |
| `Guilds.ViewStorage` | Lihat Peti Guild dan wadah | ✓ | | |
| `Guilds.AddItem` | Masukkan item ke dalamnya | ✓ | | |
| `Guilds.DeleteItem` | Hapus item dari dalamnya | ✓ | | |

### Pesan {#p-messages}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Tulis ke seorang pemain | ✓ | ✓ | |
| `Messages.Broadcast` | Tulis ke semua orang | ✓ | ✓ | |
| `Messages.Alert` | Tampilkan peringatan ke semua orang | ✓ | ✓ | |

### Obrolan staf {#p-staffchat}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Baca obrolan staf | ✓ | ✓ | |
| `StaffChat.Write` | Tulis di obrolan staf | ✓ | ✓ | |

### Laporan {#p-reports}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Lihat laporan pemain | ✓ | ✓ | |
| `Reports.Handle` | Tangani dan tutup laporan | ✓ | ✓ | |

### Event {#p-events}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Lihat event, yaitu hal yang dilakukan server secara otomatis | ✓ | | |
| `Events.Manage` | Buat dan ubah event yang melakukan hal yang diizinkan untuk peran ini | ✓ | | |

### Zona {#p-zones}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Lihat zona di peta | ✓ | ✓ | ✓ |
| `Zones.Manage` | Menggambar, mengubah, dan menghapus zona | ✓ | | |
| `Zones.Bypass` | Mematikan aturan zona untuk diri sendiri dengan /bypass | ✓ | ✓ | |

### Aturan pemain {#p-rules}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Lihat aturan tentang hal yang tidak boleh dilakukan pemain | ✓ | ✓ | |
| `Rules.Manage` | Membuat, mengubah, dan menghapus aturan itu | ✓ | | |
| `Rules.Bypass` | Mematikan aturan itu untuk diri sendiri dengan /bypass | ✓ | ✓ | |

### Server {#p-server}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Lihat kondisi server | ✓ | ✓ | ✓ |

### Pengaturan server {#p-settings}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | Lihat pengaturan PalDefender | ✓ | | |
| `Settings.Change` | Ubah pengaturan PalDefender | ✓ | | |
| `Settings.ChangeBannedNames` | Mengubah nama yang tidak boleh dipakai untuk bergabung | | | |

### Whitelist {#p-whitelist}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Lihat whitelist | ✓ | | |
| `Whitelist.Add` | Masukkan pemain ke whitelist | ✓ | | |
| `Whitelist.Remove` | Keluarkan pemain dari whitelist | ✓ | | |
| `Whitelist.Switch` | Nyalakan dan matikan whitelist | | | |

### Admin {#p-admins}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Lihat para admin | ✓ | | |
| `Admins.Invite` | Undang admin | | | |
| `Admins.CancelInvite` | Batalkan undangan | | | |
| `Admins.Revoke` | Cabut akses admin | | | |
| `Roles.Manage` | Ubah peran dan berikan ke akun | | | |
| `Audit.View` | Baca apa yang dilakukan admin | ✓ | | |

### Perintah obrolan dan cheat {#p-commands}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Gunakan perintah admin yang tidak dicakup izin lain, seperti /setadmin | | | |
| `Cheats.GodMode` | Mengaktifkan mode dewa untuk diri sendiri | | | |

### Cheat yang diizinkan PalDefender {#p-cheats-bypass}

| Izin | Yang diizinkan | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Cheat item | | | |
| `Cheats.Bypass.Spawn` | Memunculkan Pal dan fungsi pengembang | | | |
| `Cheats.Bypass.Spheres` | Pal Sphere terlarang dan yang tidak dimiliki | | | |
| `Cheats.Bypass.PalStats` | Stat Pal dan skill serangan yang mustahil | | | |
| `Cheats.Bypass.ImportPals` | Mengimpor Pal terlarang | | | |
| `Cheats.Bypass.Damage` | Cheat kerusakan | | | |
| `Cheats.Bypass.Ammo` | Cheat amunisi | | | |
| `Cheats.Bypass.Stamina` | Cheat Stamina | | | |
| `Cheats.Bypass.Fly` | Terbang tanpa Pal | | | |
| `Cheats.Bypass.Distance` | Mengambil dan membuka dari jauh | | | |
| `Cheats.Bypass.Craft` | Membuat sesuatu yang belum dibuka | | | |
| `Cheats.Bypass.Technology` | Teknologi tanpa poin yang cukup | | | |
| `Cheats.Bypass.Dupe` | Menggandakan item | | | |
| `Cheats.Bypass.Containers` | Wadah dan Inventori pemain lain | | | |
| `Cheats.Bypass.OthersPals` | Mengangkat dan memindahkan Pals milik pemain lain | | | |
| `Cheats.Bypass.Dismantle` | Membongkar bangunan pemain lain | | | |
| `Cheats.Bypass.Rename` | Mengganti nama pemain lain | | | |
| `Cheats.Bypass.Surgery` | Operasi Pal tanpa dokter | | | |
| `Cheats.Bypass.Rewards` | Hadiah yang bukan hak pemain | | | |
| `Cheats.Bypass.Fishing` | Cheat memancing | | | |
| `Cheats.Bypass.FleaMarket` | Cheat pasar loak | | | |
