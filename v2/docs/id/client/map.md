# Peta

Seluruh dunia dengan semua pemain dan semua markas, secara langsung. Klik salah satunya untuk melihat detailnya. Klik kanan sebuah tempat untuk teleport ke sana, memunculkan sesuatu, melihat daftar bangunan di sekitarnya, atau menyalin koordinatnya.

![Seluruh peta](../../assets/client/map-whole.png)

![Menu sebuah tempat](../../assets/client/map-menu.png)

![Teleport dari peta](../../assets/client/map-teleport.mp4)

!!! tip "Teleport ke daratan"
    Di perairan terbuka kamu akan mendarat di dasar laut.

## Markas dan bangunan {#bases}

Klik sebuah markas untuk melihat daftar bangunannya beserta umur, HP, dan pembuatnya. Kamu bisa menghancurkan satu bangunan atau seluruh markas. PalDefender menyimpan markas itu dulu, jadi bisa [dikembalikan](../server/bases.md).

![Sebuah markas dan bangunannya](../../assets/client/map-base.png)

Umurnya mengikuti waktu di dalam game, bukan jam dinding: malam yang dilewati dengan tidur dihitung berjam-jam.

## Zona {#zones}

*Zona baru* di atas peta dipakai untuk menggambar zona:

1. *Gambar lingkaran*: tekan tombol mouse di titik tengah lalu tarik. *Gambar area bersudut*: klik sudutnya satu per satu, lalu tutup dengan klik ganda.
2. Tarik tepi atau sudutnya sampai pas, atau tarik bagian dalamnya untuk memindahkannya.
3. Beri nama, warna, dan [aturan](../server/zones-and-rules.md), lalu tekan *Simpan*. Sebelum itu, tidak ada yang berubah di server.

![Sebuah zona dan aturannya](../../assets/client/zones.png)

## Jejak {#trails}

*Tampilkan jejaknya* di menu pemain menggambar ke mana pemain itu pergi dalam satu jam, hari, atau minggu terakhir, juga saat pemain itu offline. Arahkan mouse ke jejak untuk melihat waktunya, atau ikuti dengan penggeser.

## Peta panas {#heatmap}

*Peta panas* menunjukkan di mana pemain menghabiskan waktu, atau di mana sesuatu terjadi: kematian, penangkapan, pembangunan, dan lainnya. Ini membantumu menemukan tempat yang bagus untuk pasar atau arena.

![Tempat pemain menghabiskan waktu](../../assets/client/map-heat.png)

Jejak dan peta panas membutuhkan `recordPositions` di [pengaturan](../server/settings.md#history).
