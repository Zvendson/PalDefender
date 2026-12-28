# Markas

PalDefender bisa menyimpan seluruh markas dan mengembalikannya nanti. Ini menyelamatkanmu saat sebuah markas hancur karena kesalahan.

![Sebuah markas dihancurkan lalu dikembalikan](../../assets/client/undo-base.mp4)

## Markas tersimpan {#stored}

Sebelum admin menghancurkan markas, dengan cara apa pun, PalDefender menyimpannya. Kamu juga bisa menyimpan markas kapan saja. Markas tersimpan berisi bangunannya, isi peti dan mesinnya, serta Pal yang bekerja di sana. Peti Guild bukan bagian dari markas.

![Markas yang tersimpan](../../assets/client/stored-bases.png)

Markas yang dibongkar pemain atau dihancurkan raid **tidak** disimpan.

### Kembalikan {#put-back}

*Kembalikan* di *Guild > Markas tersimpan*, atau `/putbackbase last`. Server tetap berjalan, dan tidak perlu ada anggota guild yang online.

- Tidak ada yang menjadi ganda: Pal, senjata, dan armor yang sekarang sudah berada di tempat lain tetap di sana.
- Item biasa yang diambil seseorang sebelum markas dihancurkan akan tetap ikut kembali.
- Pengembalian ditolak selama markas masih berdiri, jika guild-nya sudah tidak ada atau jumlah markasnya sudah maksimal, dan jika ada markas lain yang terlalu dekat.

### Mendirikan salinan {#copy}

*Salin* mendirikan bangunan yang sama di tempat lain, untuk guild mana pun. Ini cocok untuk markas pemula dan tempat event. Bisa juga di dunia lain: salin berkasnya dari `PalDefender/StoredBases` ke sana.

![Menyalin markas untuk guild lain](../../assets/client/copy-base.png)

- Kamu memilih tempat dan arahnya. Permukaan tanah tidak diperiksa: markas dari lereng hanya cocok di lereng yang serupa.
- Pal tidak pernah disalin. Isi peti hanya ikut jika kamu mencentangnya, dan setelah itu menjadi ganda.
- Batas markas untuk guild dan dunia juga berlaku untuk salinan.

### Berapa lama disimpan {#kept}

Yang disimpan PalDefender dengan sendirinya dihapus setelah 90 hari, atau jika sudah ada 200 yang lebih baru. Yang kamu simpan sendiri tetap ada sampai kamu menghapusnya.

## Markas tidak aktif {#inactive}

*Guild > Markas tidak aktif* berisi daftar markas milik guild yang semua anggotanya tidak online selama sejumlah hari. Centang yang ingin kamu hapus. PalDefender tidak pernah menghancurkan markas dengan sendirinya.

- Sebelum tiap markas, PalDefender memeriksa lagi apakah sementara itu ada anggota guild yang online.
- Setiap markas disimpan dulu, jadi bisa dikembalikan.
- Jika PalDefender tidak tahu kapan setiap anggota terakhir online, markas itu tidak bisa dicentang.
