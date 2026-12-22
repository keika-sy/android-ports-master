# Cara Berkontribusi

Terima kasih sudah membantu melengkapi katalog Android Ports. Kontribusi yang paling berguna adalah usulan port yang belum tercatat, koreksi tautan/status, dan bukti terbaru untuk entri yang masih work in progress.

## Cara tercepat: buka issue

Gunakan template **“Usulan port Android”** dan isi semua kolomnya. Satu issue untuk satu game/proyek agar mudah diverifikasi dan ditutup.

Jangan hanya mengirim nama game. Sertakan tautan proyek dan bukti bahwa versi Android memang ada, misalnya halaman rilis, APK engine, instruksi build Android, atau pengumuman resmi pengembang.

## Aturan keras: bawa file game sendiri

Katalog ini hanya mencatat engine, APK port, loader, dan alat. **Jangan pernah menautkan ROM, ISO, NSP/XCI, keys, file instalasi, atau aset game.**

Usulan akan ditolak bila:

- tautan mengarah ke unduhan file game bajakan;
- proyek membagikan APK full-game yang sudah berisi aset berhak cipta;
- pengguna diarahkan mengambil keys atau file game dari pihak ketiga;
- proyek sebenarnya hanya emulator umum tanpa dukungan/port khusus yang jelas untuk game tersebut;
- tidak ada bukti versi Android, selain klaim tanpa tautan atau tangkapan layar yang tidak dapat diverifikasi.

Port yang membutuhkan file dari salinan game milik pengguna sendiri dipersilakan. Tulis kebutuhan itu dengan jelas.

## Format entri

Setiap entri katalog memakai format berikut:

| Kolom | Wajib | Keterangan |
|---|---:|---|
| `GAME` | Ya | Judul resmi game. Jangan tambahkan nama proyek ke judul game. |
| `PLATFORM` | Ya | Platform asal, memakai taksonomi di bawah. |
| `PROJECT` | Ya | Nama proyek port/engine/loader. |
| `URL` | Ya | URL resmi proyek, repo, halaman rilis, atau sumber primer. |
| `NEEDS GAME FILES?` | Ya | Gunakan `Need Game Files`, `Need Rom`, `No`, atau `Belum diketahui`. Detail file/folder tulis di `CATATAN`. |
| `CATATAN` | Tidak | Status playable/WIP, versi, syarat GPU, batasan, atau kebutuhan file spesifik. |
| `SUMBER` | Ya | Asal usulan, misalnya `GitHub issue #12` atau `Kontribusi PR`. |

Contoh baris CSV:

```csv
OpenSGolf,PC / Lainnya,OpenSGolf,https://github.com/contoh/opengsgolf,Need Game Files,Butuh data game PC milik sendiri; status playable,GitHub issue #1
```

Contoh di atas hanya ilustrasi format; gunakan URL proyek yang sebenarnya.

### Taksonomi platform

Gunakan persis salah satu nilai berikut:

`Amiga`, `Android`, `Belum terklasifikasi`, `Feature Phone`, `Game Boy`, `Game Boy Advance`, `Game Boy Color`, `GameCube`, `Mega Drive / Genesis`, `Multi-Game Apps`, `NES`, `Nintendo 3DS`, `Nintendo 64`, `Nintendo DS`, `Nintendo Switch`, `Nintendo Switch 2`, `Nintendo Wii`, `Nintendo Wii U`, `Nvidia Shield`, `PC / Lainnya`, `PSP`, `PlayStation`, `PlayStation 2`, `PlayStation 3`, `PlayStation 4`, `PlayStation Vita`, `SNES`, `Xbox`, `Xbox 360`, `iOS`.

Gunakan `Belum terklasifikasi` hanya bila platform asal benar-benar belum diketahui.

### Nilai NEEDS

- `Need Game Files` — pengguna menyediakan file/data game sendiri.
- `Need Rom` — pengguna menyediakan ROM dari salinan miliknya sendiri.
- `Belum diketahui` — kebutuhan file belum terverifikasi; jelaskan di `CATATAN` bila ada petunjuk.
- `No` — proyek dapat dimainkan tanpa file game eksternal, misalnya freeware, shareware yang sah, atau aset yang memang diizinkan untuk dibagikan.

Nama file/folder spesifik seperti `baseq3 folder` atau `DOOM.WAD` jangan dijadikan nilai NEEDS baru. Tulis `Need Game Files` atau `Need Rom`, lalu jelaskan detailnya di `CATATAN`.

## Kriteria verifikasi

Sebelum mengusulkan, periksa hal berikut:

1. **Belum ada di katalog.** Cari judul game di dashboard dan `data/ports.csv`. Game yang sama boleh memiliki proyek alternatif, tetapi proyek/URL yang sama tidak perlu diduplikasi.
2. **Benar-benar untuk Android.** Ada APK, rilis Android, target build Android, atau dokumentasi resmi yang menyebut Android. Port PC saja belum cukup.
3. **Sumber dapat dibuka.** Repo/halaman proyek tidak mati dan bukan sekadar halaman unduhan bajakan.
4. **Status ditulis jujur.** Bedakan playable, beta, proof of concept, dan work in progress. Jangan mengklaim fps, versi, atau kompatibilitas tanpa sumber.
5. **Jenis proyek jelas.** Sebutkan apakah ini decompilasi, rekompilasi statik, source port, compatibility layer/loader, engine pengganti, atau alat pendukung.
6. **Kebutuhan file jelas.** Sebutkan apakah pengguna membutuhkan ROM, disc image, data PC, keys dari konsol miliknya, atau tidak membutuhkan file eksternal.
7. **Batasan penting dicatat.** Misalnya hanya GPU Adreno/Xclipse, butuh perangkat dual-screen, kontrol sentuh belum ada, atau hanya versi game tertentu yang didukung.

Entri dari Telegram, Discord, forum, atau sheet komunitas boleh diusulkan, tetapi akan ditandai belum terverifikasi independen sampai ada sumber primer yang dapat diperiksa.

## Mengirim pull request

Pull request dipersilakan untuk kontributor yang nyaman mengedit data:

1. Edit `data/ports.csv`.
2. Perbarui `data/ports.json` agar isinya sama persis dengan CSV.
3. Jalankan validator:

   ```bash
   python3 tools/validate_data.py
   ```

4. Jelaskan sumber dan bukti verifikasi di deskripsi PR.

Jangan mengedit array data tertanam di `index.html` secara manual kecuali diminta maintainer. Dashboard akan disinkronkan saat integrasi agar CSV, JSON, dan tampilan tidak berbeda.

Perubahan besar seperti mengganti taksonomi, menghapus banyak entri, atau menormalisasi ulang seluruh katalog sebaiknya dibahas dulu melalui issue.

## Koreksi dan tautan mati

Untuk koreksi, sertakan:

- judul game dan nama proyek yang dimaksud;
- tautan/status lama;
- tautan/status baru;
- sumber yang membuktikan perubahan tersebut.

Terima kasih sudah menjaga katalog ini tetap akurat dan aman untuk dibagikan.
