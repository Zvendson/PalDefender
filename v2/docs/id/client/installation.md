# Memasang klien

Klien terdiri dari dua berkas untuk game-mu sendiri. Server membutuhkan PalDefender 2.0.

1. Unduh `PalDefenderClient.zip` dari [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).
2. Tutup game.
3. Taruh `d3d9.dll` dan `PalDefenderClient.dll` ke folder game:

| Game | Folder |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, di sebelah `Palworld-Win64-Shipping.exe` |
| Aplikasi Xbox | `Pal/Binaries/WinGDK`, di sebelah `Palworld-WinGDK-Shipping.exe` |

4. Jalankan game. Sebuah jendela akan menyambutmu.

![Jendela sambutan](../../assets/client/welcome.png)

!!! tip "Menemukan foldernya"
    **Steam**: klik kanan Palworld, lalu pilih Kelola dan Telusuri file lokal. **Aplikasi Xbox**: klik tiga titik di sebelah game, lalu Kelola, File, dan Telusuri.

!!! warning "Dua berkas berbeda dengan nama yang sama"
    Server juga punya `d3d9.dll`, tetapi berkasnya berbeda. Pakai yang dari `PalDefenderClient.zip` untuk game-mu, dan yang dari `PalDefender_Windows.zip` untuk server.

## Penyiapan awal {#setup}

Jendela sambutan menanyakan tombol pintas, kontroler, bahasa, dan tampilan. Semuanya bisa kamu ubah nanti di *Pengaturan*.

![Memilih tombol pintas, kontroler, dan tampilan](../../assets/client/welcome-setup.png)

## Di game versi aplikasi Xbox {#xbox}

Kedua berkas yang sama juga bekerja di sana. Bagi server, game Steam dan game Xbox-mu adalah dua akun, jadi masing-masing butuh undangan sendiri.

![Jendela di game versi aplikasi Xbox](../../assets/client/xbox.png)

## Setelah game diperbarui {#update}

Klien hanya mengenal versi game tertentu. Di versi yang baru, klien tetap mati sampai ada klien baru, dan `PalDefenderClient.log` di sebelah game memberitahukannya. Game itu sendiri berjalan seperti biasa. Unduh versi baru dan ganti kedua berkasnya.

## Buang {#remove}

Hapus `d3d9.dll` dan `PalDefenderClient.dll`. Pengaturanmu ada di `PalDefenderClient.json` di sebelahnya.
