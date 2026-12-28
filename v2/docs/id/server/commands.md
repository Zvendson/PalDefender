# Perintah

Tulis perintah di obrolan game, atau kirim lewat [RCON](rcon.md) tanpa garis miring.

- `<this>` wajib diisi, `[this]` boleh dikosongkan.
- **Pemain** berarti UserId seperti `steam_76561190000000000` atau `gdk_2535400000000000`, atau PlayerUId. `/iwantplayerlist` menampilkannya di daftar pemain dalam game, begitu juga profil di jendela.
- **RCON** menunjukkan apakah perintah itu juga bisa dipakai di sana. RCON tidak punya karakter di dalam game, jadi selalu membutuhkan tempat atau pemain.
- **Izin** adalah apa yang dibutuhkan sebuah [peran](roles.md) untuk perintah itu.

!!! tip "Di mana aku menemukan id-nya?"
    [paldeck.cc](https://paldeck.cc/) memuat daftar id untuk [item](https://paldeck.cc/items), [Pal](https://paldeck.cc/pals), [teknologi](https://paldeck.cc/technology), [bangunan](https://paldeck.cc/buildings), [Skill Pasif](https://paldeck.cc/passives), dan [skill](https://paldeck.cc/skills). Di jendela, kamu memilih semuanya dari namanya.

![Jawaban PalDefender di obrolan](../../assets/server/chat.png)

## Untuk setiap pemain {#players}

| Perintah | Yang dilakukannya |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Menulis hanya kepada satu pemain. Di sini nama pemain juga bisa dipakai. |
| `/r <message>`, `/reply` | Membalas orang terakhir yang menulis kepadamu. |
| `/report <player> <reason>` | Melaporkan pemain kepada admin. |
| `/setlogin <password>` | Untuk pemain dengan peran: menentukan kata sandi. |
| `/login <password>` | Untuk pemain dengan peran: masuk. |
| `/adminlogin <password>` | Masuk dengan kata sandi admin server, seperti `/AdminPassword`. |

## Moderasi {#moderation}

| Perintah | Yang dilakukannya | RCON | Izin |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Mengeluarkan (kick) pemain. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Mem-ban pemain selamanya. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Mem-ban untuk waktu tertentu, misalnya `30m`, `12h`, `7d`, atau `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Mem-ban alamat IP pemain yang sedang online. | ✓ | `Players.Ban` |
| `/banip <address>` | Mem-ban sebuah alamat IP. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Mencabut ban. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Mencabut ban sebuah alamat IP. | ✓ | `Players.Unban` |
| `/getip <player>` | Menampilkan alamat IP pemain. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Memasukkan pemain ke whitelist. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Mengeluarkan pemain dari whitelist. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Menampilkan whitelist. | ✓ | `Whitelist.View` |
| `/spectate` | Menyalakan mode penonton bawaan game. | | `Commands.UseOthers` |
| `/imcheater` | Mencoba pada dirimu sendiri apa yang terjadi pada pemain curang. | | `Commands.UseOthers` |

## Pemain {#characters}

| Perintah | Yang dilakukannya | RCON | Izin |
| --- | --- | :-: | --- |
| `/tp …` | Teleport, lihat [di bawah](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Menampilkan posisimu atau posisi seorang pemain. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Mengurangi HP: dalam poin seperti `50`, atau dalam persen seperti `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Membunuh pemain. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Memberi pengalaman. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Memberi poin status yang belum terpakai. Angka negatif menguranginya. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Memberi Poin Teknologi. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Memberi Poin Teknologi Kuno. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Mengajarkan sebuah teknologi, atau semuanya dengan `all`. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Mencabut sebuah teknologi, atau semuanya dengan `all`. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Memberi pemain nama lain. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Menjadikan pemain ketua guild-nya. | ✓ | `Guilds.SetRank` |

Perintah ini melakukan hal yang sama untuk dirimu sendiri dan tidak membutuhkan pemain: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Item {#items}

| Perintah | Yang dilakukannya | RCON | Izin |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Memberi item. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Memberi beberapa item, misalnya `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Memberi dirimu sendiri item. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Menghapus item. `all` menghapus semuanya. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Menghapus beberapa item. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Mengosongkan `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot`, atau `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Memberi patung dengan [jenis](#relics) tertentu. | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Memberi dirimu sendiri patung. | | `Players.SetRelic` |

## Pals {#pals}

| Perintah | Yang dilakukannya | RCON | Izin |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Memberi Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Memberi dirimu sendiri Pal. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Memberi Pal dari [templat](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Memberi dirimu sendiri Pal dari templat. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Memberi [telur](#eggs) berisi Pal itu. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Memberi dirimu sendiri telur seperti itu. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Memberi telur berisi Pal dari templat. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Memberi dirimu sendiri telur seperti itu. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Memberi dirimu sendiri Jetragon yang sangat kuat, atau Pal yang membuat karaktermu lebih kuat. | | `Players.GivePal` |
| `/exportpals [player]` | Menyimpan semua Pal seorang pemain sebagai templat. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Menghapus Pal, lihat [di bawah](#deletepals). | ✓ | `Players.DeletePal` |

## Memunculkan {#spawning}

| Perintah | Yang dilakukannya | RCON | Izin |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Memunculkan Pal di dekatmu atau di suatu tempat. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | Sama, dan menghitung siapa menghasilkan berapa damage. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Memunculkan Pal dari [templat](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | Sama, dan menghitung damage-nya. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Memunculkan NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Menjalankan [pemanggilan](summons.md) beserta hadiahnya. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Mengatur ulang rig minyak, lihat [di bawah](#resetoilrig). | | `Creative.ResetOilrig` |

## Markas {#bases}

| Perintah | Yang dilakukannya | RCON | Izin |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Memberi tahu milik siapa markas terdekat. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Membawamu ke sana dengan teleport. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Menghancurkannya. PalDefender menyimpannya dulu. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Menyimpan](bases.md) markas terdekat. | ✓ | `Bases.Store` |
| `/storedbases` | Menampilkan daftar 10 markas tersimpan yang terbaru. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Mengembalikan markas tersimpan. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Mendirikan salinan di tempatmu berdiri, untuk guild-mu. | | `Bases.PlaceCopy` |
| `/findbases …` | Mencari markas yang tidak dipakai siapa pun, lihat [di bawah](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Menulis semua guild ke `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Server {#server}

| Perintah | Yang dilakukannya | RCON | Izin |
| --- | --- | :-: | --- |
| `/version` | Menampilkan versi game dan PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Membaca ulang pengaturan, whitelist, dan daftar ban. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Menulis kepada semua orang di obrolan. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Menampilkan pengumuman besar kepada semua orang. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Menulis kepada satu pemain: `msg`, `log`, `ilog`, `vilog`, atau `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Mengatur waktu: `0` sampai `23`, `day`, atau `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Menyalakan atau mematikan PvP sampai server dimulai ulang. | | `Commands.UseOthers` |
| `/setting …` | Membaca dan mengubah pengaturan game yang sedang berjalan, lihat [di bawah](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Menjadikan pemain admin game, atau mencabutnya. Berakhir saat pemain itu keluar. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Menambahkan alamat ke `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Menampilkan id semua pemain di menu game. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Menampilkan daftar id teknologi atau skin. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Menampilkan daftar perintah untuk RCON. | hanya | |

![Sebuah peringatan](../../assets/server/alert.webp)

## Diri sendiri {#self}

| Perintah | Yang dilakukannya | Izin |
| --- | --- | --- |
| `/godmode [on or off]` | Tidak ada yang bisa melukaimu, dan kamu tidak butuh makanan. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Memberi senjata yang menghancurkan apa pun yang terkena. Senjata ini hilang saat kamu mati atau keluar. Jongkok saat menembak peti untuk ikut menghapus isinya. | `Commands.UseOthers` |
| `/bypass [on or off]` | Mematikan [aturan zona dan aturan pemain](zones-and-rules.md#bypass) untukmu. | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Mengakhiri hak adminmu. | |

## Lebih lanjut tentang beberapa perintah {#more-about-some-commands}

### /tp {#tp}

| Perintah | Siapa pergi ke mana |
| --- | --- |
| `/tp <player>` | Kamu, ke pemain itu |
| `/tp <player> <player>` | Pemain pertama, ke pemain kedua |
| `/tp <X> <Y> [Z]` | Kamu, ke tempat itu di peta |
| `/tp <player> <X> <Y> [Z]` | Pemain itu, ke tempat tersebut |
| `/tp home` | Kamu, ke markas terdekat milik guild-mu |
| `/tp oilrig`, `/tp oilrig:Lv60` | Kamu, ke rig minyak: `Lv30`, `Lv55`, atau `Lv60` |

Tanpa `Z`, PalDefender mencari permukaan tanahnya.

### /deletepals {#deletepals}

!!! danger "Tanpa filter, semua Pal milik pemain itu dihapus"
    Filter yang tidak dipahami PalDefender tidak menghapus apa pun.

| Filter | Contoh |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` menghapus paling banyak tiga |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` adalah `lv30`, `lv55`, `lv60`, atau `all`. `[part]` adalah `cannons`, `gastanks`, `enemies`, atau `helicopter`; tanpa ini seluruh rig dimulai dari awal. `/resetoilrig launchers` memasang lagi peluncur misil yang hancur di dunia terbuka, hal yang tidak pernah dilakukan game.

Pemain yang sedang berada di rig baru melihat tangki gas yang baru setelah sempat menjauh dari sana.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` membawamu ke markas pertama yang ditemukan, `next` ke markas berikutnya, dan `kill` menghancurkan markas yang sedang kamu lihat. Jendela melakukan hal yang sama dengan sebuah daftar, lihat [markas tidak aktif](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Perintah ini hanya mengubah game yang sedang berjalan dan hilang setelah server dimulai ulang. Game milik pemain mungkin masih menampilkan nilai lama. Untuk perubahan permanen, pakai `PalWorldSettings.ini`.

### Telur {#eggs}

Nama telur terdiri dari `PalEgg_`, elemennya, dan ukurannya dari `01` sampai `05`, misalnya `PalEgg_Dragon_05`. Elemennya adalah `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark`, dan `Dragon`.

### Patung {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
