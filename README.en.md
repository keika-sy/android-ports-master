<div align="center">

<img src="assets/banner-en.svg" alt="Android Ports — Master Dashboard" width="100%">

A catalog of native Android game ports from decompilations, static
recompilations, source ports, and community compatibility layers.

[![Dashboard](https://img.shields.io/badge/dashboard-live-ffc900?style=flat-square&labelColor=121922)](https://keika-sy.github.io/android-ports-master/?lang=en)
[![Entries](https://img.shields.io/badge/entries-1%2C926-ffc900?style=flat-square&labelColor=121922)](data/ports.csv)
[![Unique games](https://img.shields.io/badge/unique_games-1%2C482-ffc900?style=flat-square&labelColor=121922)](data/ports.json)
[![Platforms](https://img.shields.io/badge/platforms-30-ffc900?style=flat-square&labelColor=121922)](#whats-in-the-catalog)

[Open the Dashboard](https://keika-sy.github.io/android-ports-master/?lang=en) ·
[Vercel Mirror](https://android-ports-master.vercel.app/?lang=en) ·
[CSV Data](data/ports.csv) ·
[JSON Data](data/ports.json) ·
[Contributing](CONTRIBUTING.md)

[Bahasa Indonesia](README.md) · **English**

</div>

This catalog started as a single r/AndroidNativePorts community sheet.
It now combines that sheet, Fe2rr's Ports Vault, and four rounds of our
own hunting across GitHub, Reddit, and the web. Every round is deduped
against the master, so one game can have several port projects, but the
same project is never listed twice.

Only the engine, port APK, loader, or tool goes into the catalog.
**No game files are provided here.** ROMs, disc images, PC install
files, keys, and other assets must come from your own copies.

## Dashboard

**https://keika-sy.github.io/android-ports-master/?lang=en**

Vercel mirror: **https://android-ports-master.vercel.app/?lang=en**
(same content, auto-deploys on every push to `main`).

- Search games, projects, or platforms; filter by origin platform,
  data source, and file requirements; sort A–Z, Z–A, or by platform.
- The "New in round 5" chip shows the 305 entries from the latest hunt.
- Favorites are saved on your device, and a view or a single entry can
  be shared by link.
- The platform and source charts are clickable filters.
- Bilingual interface: Bahasa Indonesia and English (globe button, or
  add `?lang=en` to the URL).
- Views counter in the footer (counted once per browser session;
  stored in Vercel Blob via `api/views.js`, and GitHub Pages reads
  the same count cross-origin).

The dashboard is a single `index.html` file with the data embedded and
no build step; opening the file is enough. The only server-side part
is `api/views.js`, the Vercel visit counter.

## What's in the catalog

Top origin platforms right now:

| Platform | Entries |
|---|---:|
| PC / Other | 1,022 |
| Nintendo Switch | 307 |
| Xbox 360 | 168 |
| Xbox | 80 |
| Nintendo 64 | 66 |
| GameCube | 59 |
| PlayStation 2 | 50 |
| PlayStation | 47 |
| Game Boy Advance | 41 |
| Multi-Game Apps | 36 |

The rest is spread over 21 more platforms, from NES and Amiga to
PlayStation Vita and Nintendo Switch 2. Round 5 (December 30, 2026)
added 305 entries — GameCube/Xbox 360 recomp waves, nx2android whose
game list is now 190, and DroidPlay Core — while re-confirming all
existing data: renamed URLs updated, dead/archived repos marked in
their notes.

File requirements: 1,363 entries need your own game files, 477 need a
ROM, 377 need no extra files, and 8 are not yet verified.

## Data

| File | Contents |
|---|---|
| [`data/ports.csv`](data/ports.csv) | The main catalog table |
| [`data/ports.json`](data/ports.json) | The same data as JSON, for reuse |

| Column | Meaning |
|---|---|
| `GAME` | Game title |
| `PLATFORM` | The game's origin platform |
| `PROJECT` | Port project, engine, loader, or tool name |
| `URL` | Official project link or entry source |
| `NEEDS GAME FILES?` | `Need Game Files`, `Need Rom`, `No`, or `Belum diketahui` (unknown) |
| `CATATAN` | Status, version, limitations, or other important notes (mostly Indonesian) |
| `SUMBER` | Where the entry came from |

Unique games are counted after name normalization: lowercase,
punctuation removed, whitespace collapsed, leading "the" ignored.

## Data sources

- The "Android Ports - Game Files" community sheet and the initial
  GitHub/Reddit sweeps — 637 entries
- Fe2rr's Ports Vault, including updates and rounds 3–4 — 573 entries
- Rounds 2–5 of GitHub hunting — 810 entries
- Rounds 4–5 on Reddit and the web — 153 entries
- Fe2rr's community sheet and the live sheet — 45 entries
- PortMaster via Starboard and issue contributions — 7 entries

Per-source detail lives in the `SUMBER` column and the dashboard's
"By Source" chart.

## Catalog rules

Do not propose or link:

- ROM, ISO, NSP/XCI, key, or pirated game file downloads;
- pirated full-game APKs;
- links that require downloading copyrighted assets from third parties.

Some projects are still experimental or work in progress. Known status
and limitations are written in the `CATATAN` column; read the project's
own documentation before installing or running anything.

## Contributing

Found an Android port that isn't listed? Read
[CONTRIBUTING.md](CONTRIBUTING.md), then open a port request issue or
send a pull request. A good request includes the game title, origin
platform, project name, official URL, file requirements, and proof
that an Android build exists or is in development.

The data can be checked with stock Python 3, no dependencies:

```bash
python3 tools/validate_data.py
```

The validator checks the CSV schema, platforms, game+URL duplicates,
URL format, and CSV–JSON sync. CI runs it on every push and pull
request, plus a weekly link check.

---

<div align="center">
<sub>Updated December 30, 2026 · latest hunting round: round 5</sub>
</div>
