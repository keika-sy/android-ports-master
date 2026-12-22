# Android Ports — Master Dashboard

Katalog port game native Android dari decompilasi, rekompilasi statik, source port, dan compatibility layer komunitas.

**1.926 entri · 1.482 game unik · 30 platform asal**

[ Buka Dashboard ](https://keika-sy.github.io/android-ports-master/) · [Data CSV](data/ports.csv) · [Data JSON](data/ports.json) · [Cara Berkontribusi](CONTRIBUTING.md)

## Dashboard

Dashboard live tersedia di **https://keika-sy.github.io/android-ports-master/**.

Di sana kamu bisa:

- mencari game, proyek, atau platform;
- memfilter berdasarkan platform asal, sumber data, dan kebutuhan file game;
- mengurutkan hasil A–Z, Z–A, atau berdasarkan platform;
- menekan grafik platform/sumber untuk langsung memfilter katalog;
- membuka tautan proyek dari setiap kartu game;
- melihat entri terbaru lewat chip "Baru ronde 4", menyimpan favorit di perangkat, dan membagikan tampilan/entri lewat tautan.

Dashboard adalah satu file `index.html` dengan data tertanam. Tidak ada server atau proses build yang diperlukan untuk membukanya.

## Data

| File | Isi |
|---|---|
| [`data/ports.csv`](data/ports.csv) | Tabel utama katalog |
| [`data/ports.json`](data/ports.json) | Data yang sama dalam format JSON untuk dipakai ulang |

Kolom katalog:

| Kolom | Arti |
|---|---|
| `GAME` | Judul game |
| `PLATFORM` | Platform asal game |
| `PROJECT` | Nama proyek port, engine, loader, atau alat |
| `URL` | Tautan resmi proyek atau sumber entri |
| `NEEDS GAME FILES?` | Apakah pengguna harus menyediakan file game sendiri |
| `CATATAN` | Status, versi, batasan, atau keterangan penting |
| `SUMBER` | Asal entri dalam katalog |

Jumlah game unik dihitung setelah nama dinormalisasi: huruf kecil, tanda baca dibuang, spasi dirapikan, dan awalan “the” diabaikan.

## Sumber data

Katalog ini digabungkan dan didedupe dari beberapa sumber:

1. Sheet komunitas “Android Ports - Game Files” — 541 entri
2. Ports Vault oleh Fe2rr (awal) — 167 entri
3. Sweep GitHub dan katalog port — 73 entri
4. Sweep Reddit r/AndroidNativePorts — 27 entri
5. Hunting ronde 2 (GitHub) — 28 entri
6. Sheet komunitas live — 1 entri
7. Sheet live + Ports Vault — 3 entri
8. Ports Vault (update) — 14 entri
9. PortMaster via Starboard — 6 entri
10. Hunting ronde 3 — Ports Vault — 306 entri
11. Hunting ronde 3 — GitHub — 125 entri
12. Kontribusi komunitas melalui GitHub issue — 1 entri
13. Hunting ronde 4 — Ports Vault — 87 entri
14. Hunting ronde 4 — sheet komunitas Fe2rr — 42 entri
15. Hunting ronde 4 — GitHub — 359 entri
16. Hunting ronde 4 — Reddit — 13 entri
17. Hunting ronde 4 — web/buzz — 133 entri

## Aturan katalog

Entri dalam katalog ini adalah engine, APK port, loader, atau alat buatan komunitas. **File game tidak disediakan di repo ini.** ROM, disc image, file instalasi PC, keys, dan aset game harus berasal dari salinan milik pengguna sendiri.

Jangan mengusulkan atau menautkan:

- unduhan ROM, ISO, NSP/XCI, keys, atau file game bajakan;
- APK full-game bajakan;
- tautan yang mengharuskan pengguna mengunduh aset berhak cipta dari pihak ketiga.

Sebagian proyek masih eksperimental atau work in progress. Status dan batasan yang diketahui ditulis di kolom `CATATAN`; selalu baca dokumentasi proyek sebelum memasang atau menjalankannya.

## Berkontribusi

Menemukan port Android yang belum ada? Baca [CONTRIBUTING.md](CONTRIBUTING.md), lalu buka issue permintaan port atau kirim pull request.

Permintaan yang baik menyertakan judul game, platform asal, nama proyek, URL resmi, kebutuhan file game, dan bukti bahwa build Android memang tersedia atau sedang dikembangkan.

## Validasi data

Kontributor dan maintainer dapat memeriksa data dengan Python 3 standar:

```bash
python3 tools/validate_data.py
```

Validator memeriksa skema CSV, platform, duplikat game+URL, format URL, dan sinkronisasi CSV–JSON.

---

Diperbarui: 22 Desember 2026
