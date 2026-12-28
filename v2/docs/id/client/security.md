# Seberapa aman?

Jendela hanyalah tampilan. Semua yang dilakukannya adalah permintaan, dan server hanya menjawab apa yang diizinkan peranmu.

- **Server memeriksa setiap permintaan.** Klien yang dimodifikasi tidak mendapat apa pun lebih dari klien yang jujur.
- **Id tetap di server.** Tanpa `Players.ViewIdentity`, PalDefender tidak menyertakan UserId, PlayerUId, dan alamat IP. Semua itu tidak pernah sampai ke klien.
- **Kamu dikenali dari kunci, bukan dari nama.** Klien membuat sepasang kunci saat pertama kali dijalankan. Server hanya tahu kunci publiknya.
- **Kunci itu terikat padamu.** Letaknya di `%LOCALAPPDATA%\PalDefenderClient`, dienkripsi Windows untuk akunmu. Salinannya di PC lain tidak berguna. Server juga memeriksa apakah kunci itu milik akun Steam atau Xbox-mu.
- **Server juga dikenali.** Jika kuncinya berubah, jendela memperingatkanmu.
- **Sambungannya terenkripsi**: X25519, XChaCha20-Poly1305, dan Ed25519. Kata sandi sekali pakai tidak pernah dikirim, klien hanya membuktikan bahwa ia mengetahuinya.
- **Semuanya dicatat.** Apa yang dilakukan admin ada di riwayat, dan admin lain bisa membacanya.

## Yang bisa kamu lakukan {#you}

- Beri setiap orang hanya peran yang dibutuhkannya. [Peran](../server/roles.md)
- Jangan pernah menulis kata sandi sekali pakai di kanal publik.
- Cabut peran di halaman *Admin* begitu seseorang keluar dari stafmu.
- Jangan pernah membagikan `AdminClient.json` milik server atau `Identity.key` milik PC-mu.

## PC baru? {#new-pc}

Kunci tidak bisa dipindahkan. Minta undangan baru kepada admin. Jika kamu satu-satunya pemilik, hapus entrimu di bagian `Admins` dalam `AdminClient.json` saat server mati: ketika dijalankan lagi, server tidak punya pemilik dan menampilkan kata sandi sekali pakai yang baru.
