<div align="center">

<img src="assets/banner-id.svg" alt="Android Ports — Master Dashboard" width="100%">

Katalog port game native Android dari decompilasi, rekompilasi statik,
source port, dan compatibility layer komunitas.

[![Dashboard](https://img.shields.io/badge/dashboard-live-ffc900?style=flat-square&labelColor=121922)](https://keika-sy.github.io/android-ports-master/)
[![Entri](https://img.shields.io/badge/entri-2.216-ffc900?style=flat-square&labelColor=121922)](data/ports.csv)
[![Game unik](https://img.shields.io/badge/game_unik-1.680-ffc900?style=flat-square&labelColor=121922)](data/ports.json)
[![Platform](https://img.shields.io/badge/platform-30-ffc900?style=flat-square&labelColor=121922)](#isi-katalog)

[Buka Dashboard](https://keika-sy.github.io/android-ports-master/) ·
[Mirror Vercel](https://android-ports-master.vercel.app) ·
[Data CSV](data/ports.csv) ·
[Data JSON](data/ports.json) ·
[Cara Berkontribusi](CONTRIBUTING.md)

**Bahasa Indonesia** · [English](README.en.md)

</div>

Awalnya katalog ini cuma satu sheet komunitas r/AndroidNativePorts.
Sekarang isinya gabungan sheet itu, Ports Vault-nya Fe2rr, dan empat
ronde hunting sendiri ke GitHub, Reddit, dan web. Setiap ronde didedupe
terhadap master, jadi satu game bisa punya beberapa proyek port, tapi
proyek yang sama tidak tercatat dua kali.

Yang masuk katalog hanya engine, APK port, loader, atau alatnya.
**File game tidak disediakan di sini.** ROM, disc image, file instalasi
PC, keys, dan aset lain harus dari salinan milikmu sendiri.

## Dashboard

**https://keika-sy.github.io/android-ports-master/**

Mirror di Vercel: **https://android-ports-master.vercel.app**
(isi sama, otomatis deploy tiap push ke `main`).

- Cari game, proyek, atau platform; filter per platform asal, sumber
  data, dan kebutuhan file; urut A–Z, Z–A, atau platform.
- Chip "Baru ronde 5" menampilkan 305 entri hasil hunting terakhir.
- Favorit tersimpan di perangkat, dan tampilan atau satu entri bisa
  dibagikan lewat tautan.
- Grafik platform dan sumber bisa ditekan untuk langsung memfilter.
- Antarmuka dua bahasa: Bahasa Indonesia dan English (tombol globe,
  atau tambahkan `?lang=en` pada URL).
- Penghitung views di footer (dihitung sekali per sesi browser;
  datanya di Vercel Blob lewat `api/views.js`, GitHub Pages membaca
  hitungan yang sama lintas origin).

Dashboard-nya satu file `index.html` dengan data tertanam dan tanpa
proses build; buka file-nya saja sudah jalan. Satu-satunya bagian
server adalah `api/views.js` untuk penghitung kunjungan di Vercel.

## Isi katalog

Platform asal terbanyak saat ini:

| Platform | Entri |
|---|---:|
| PC / Lainnya | 1.015 |
| Nintendo Switch | 307 |
| Xbox 360 | 166 |
| Xbox | 80 |
| Nintendo 64 | 66 |
| GameCube | 59 |
| PlayStation 2 | 50 |
| PlayStation | 47 |
| Game Boy Advance | 41 |
| Multi-Game Apps | 36 |

Sisanya tersebar di 21 platform lain, dari NES dan Amiga sampai
PlayStation Vita dan Nintendo Switch 2. Ronde 5 (30 Desember 2026)
menambah 305 entri — gelombang recomp GameCube/Xbox 360, nx2android
yang daftar gamenya kini 190, dan DroidPlay Core — sekaligus
mengonfirmasi ulang seluruh data lama: URL yang pindah nama
diperbarui, repo mati/diarsipkan ditandai di catatan.

Soal kebutuhan file: 1.362 entri butuh file game sendiri, 477 butuh
ROM, 370 tidak butuh file tambahan, dan 7 belum terverifikasi.

## Data

| File | Isi |
|---|---|
| [`data/ports.csv`](data/ports.csv) | Tabel utama katalog |
| [`data/ports.json`](data/ports.json) | Data yang sama dalam JSON, buat dipakai ulang |

| Kolom | Arti |
|---|---|
| `GAME` | Judul game |
| `PLATFORM` | Platform asal game |
| `PROJECT` | Nama proyek port, engine, loader, atau alat |
| `URL` | Tautan resmi proyek atau sumber entri |
| `NEEDS GAME FILES?` | `Need Game Files`, `Need Rom`, `No`, atau `Belum diketahui` |
| `CATATAN` | Status, versi, batasan, atau keterangan penting |
| `SUMBER` | Asal entri dalam katalog |

Jumlah game unik dihitung setelah nama dinormalisasi: huruf kecil,
tanda baca dibuang, spasi dirapikan, awalan "the" diabaikan.

## Sumber data

- Sheet komunitas "Android Ports - Game Files" dan sweep awal
  GitHub/Reddit — 635 entri
- Ports Vault oleh Fe2rr, termasuk update dan hunting ronde 3–4 —
  566 entri
- Hunting ronde 2–5 di GitHub — 810 entri
- Hunting ronde 4–5 di Reddit dan web — 153 entri
- Sheet komunitas Fe2rr dan sheet live — 45 entri
- PortMaster via Starboard dan kontribusi issue — 7 entri

Rincian per sumber ada di kolom `SUMBER` dan grafik "Per Sumber" di
dashboard.

## Aturan katalog

Jangan mengusulkan atau menautkan:

- unduhan ROM, ISO, NSP/XCI, keys, atau file game bajakan;
- APK full-game bajakan;
- tautan yang mengharuskan pengguna mengunduh aset berhak cipta dari
  pihak ketiga.

Sebagian proyek masih eksperimental atau work in progress. Status dan
batasan yang diketahui ditulis di kolom `CATATAN`; baca dokumentasi
proyeknya sebelum memasang atau menjalankan apa pun.

## Berkontribusi

Menemukan port Android yang belum ada? Baca
[CONTRIBUTING.md](CONTRIBUTING.md), lalu buka issue permintaan port
atau kirim pull request. Usulan yang baik menyertakan judul game,
platform asal, nama proyek, URL resmi, kebutuhan file game, dan bukti
bahwa build Android memang tersedia atau sedang dikembangkan.

Data bisa diperiksa dengan Python 3 standar, tanpa dependensi:

```bash
python3 tools/validate_data.py
```

Validator memeriksa skema CSV, platform, duplikat game+URL, format
URL, dan sinkronisasi CSV–JSON. CI menjalankannya di setiap push dan
pull request, plus pemeriksaan link mingguan.

---

<div align="center">
<sub>Diperbarui 30 Desember 2026 · ronde hunting terakhir: ronde 5</sub>
</div>
