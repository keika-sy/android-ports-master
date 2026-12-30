#!/usr/bin/env python3
"""Validasi data katalog Android Ports (stdlib saja).

Error   : skema salah, field wajib kosong, platform di luar taksonomi,
          duplikat game+URL, ports.json tidak sinkron dengan ports.csv.
Warning : URL bukan tautan (provenance lama), http (bukan https),
          NEEDS kosong / di luar nilai kanonis.
Exit 1 bila ada error; --strict membuat warning ikut menggagalkan.
"""
import argparse, csv, json, re, sys, unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

FIELDS = ["GAME", "PLATFORM", "PROJECT", "URL", "NEEDS GAME FILES?", "CATATAN", "SUMBER"]
JSON_KEYS = ["game", "platform", "project", "url", "needs", "note", "source"]
PLATFORMS = {
    "Amiga", "Android", "Belum terklasifikasi", "Feature Phone", "Game Boy",
    "Game Boy Advance", "Game Boy Color", "GameCube", "Mega Drive / Genesis",
    "Multi-Game Apps", "NES", "Nintendo 3DS", "Nintendo 64", "Nintendo DS",
    "Nintendo Switch", "Nintendo Switch 2", "Nintendo Wii", "Nintendo Wii U",
    "Nvidia Shield", "PC / Lainnya", "PSP", "PlayStation", "PlayStation 2",
    "PlayStation 3", "PlayStation 4", "PlayStation Vita", "Sega Saturn", "SNES", "Xbox",
    "Xbox 360", "iOS",
}
NEEDS_CANON = {"Need Game Files", "No", "Need Rom", "Belum diketahui"}

def norm_name(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    s = re.sub(r"^the ", "", s)
    return re.sub(r"\s+", " ", s)

def norm_url(u: str) -> str:
    u = (u or "").strip().lower()
    u = re.sub(r"^https?://", "", u).rstrip("/")
    u = re.sub(r"^www\.", "", u)
    m = re.match(r"github\.com/([^/]+)/([^/#?]+)", u)
    if m:  # repo GitHub: cukup owner/repo (subpath rilis/tree dianggap sama)
        return f"github.com/{m.group(1)}/{m.group(2).removesuffix('.git')}"
    return u.split("#")[0]  # query dipertahankan (mis. id Play Store)

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--csv", default="data/ports.csv")
    ap.add_argument("--json", default="data/ports.json")
    ap.add_argument("--strict", action="store_true", help="warning = gagal")
    ap.add_argument("--max-examples", type=int, default=10)
    a = ap.parse_args()
    errors, warnings = [], []

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            errors.append(f"header CSV {reader.fieldnames} != {FIELDS}")
        rows = list(reader)

    seen = {}
    for i, r in enumerate(rows, start=2):  # baris 1 = header
        for c in ("GAME", "PLATFORM", "PROJECT", "SUMBER"):
            if not (r.get(c) or "").strip():
                errors.append(f"baris {i}: {c} kosong ({r.get('GAME','?')})")
        if r.get("PLATFORM") not in PLATFORMS:
            errors.append(f"baris {i}: PLATFORM tidak dikenal: {r.get('PLATFORM')!r}")
        url = (r.get("URL") or "").strip()
        if not url:
            warnings.append(f"baris {i}: URL kosong, sumber di CATATAN ({r.get('GAME')})")
        p = urlparse(url)
        if url and (p.scheme not in ("http", "https") or not p.netloc):
            warnings.append(f"baris {i}: URL bukan tautan: {url[:70]!r}")
        elif p.scheme == "http":
            warnings.append(f"baris {i}: URL http (bukan https): {url[:70]}")
        needs = (r.get("NEEDS GAME FILES?") or "").strip()
        if not needs:
            warnings.append(f"baris {i}: NEEDS kosong ({r.get('GAME')})")
        elif needs not in NEEDS_CANON:
            warnings.append(f"baris {i}: NEEDS non-kanonis: {needs[:50]!r}")
        key = (norm_name(r.get("GAME", "")), norm_url(url))
        if url and key in seen:
            errors.append(f"baris {i}: duplikat game+URL dengan baris {seen[key]} ({r.get('GAME')})")
        seen[key] = i

    try:
        data = json.loads(Path(a.json).read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"ports.json tidak bisa dibaca: {e}")
        data = None
    if data is not None:
        if not isinstance(data, list) or (data and list(data[0]) != JSON_KEYS):
            errors.append(f"skema ports.json salah (kunci harus {JSON_KEYS})")
        mapped = [dict(zip(JSON_KEYS, [r.get(c, "") for c in FIELDS])) for r in rows]
        if mapped != data:
            errors.append(f"ports.json tidak sinkron dengan CSV ({len(data)} vs {len(rows)} baris)")

    uniq = len({norm_name(r["GAME"]) for r in rows})
    print(f"CSV {len(rows)} baris | {uniq} game unik (normalisasi katalog) | "
          f"platform {len({r['PLATFORM'] for r in rows})} | sumber {len({r['SUMBER'] for r in rows})}")
    for label, items in (("ERROR", errors), ("WARNING", warnings)):
        print(f"{label}: {len(items)}")
        # ringkas warning per jenis agar tidak membanjiri log CI
        kinds = Counter(re.sub(r"^baris \d+: ", "", x).split(":")[0].split(" (")[0] for x in items)
        for k, v in kinds.most_common():
            print(f"  - {k}: {v}")
        for x in items[: a.max_examples]:
            print(f"  contoh: {x}")
    if errors or (a.strict and warnings):
        print("HASIL: GAGAL")
        return 1
    print("HASIL: LOLOS" + (" (dengan warning)" if warnings else ""))
    return 0

if __name__ == "__main__":
    sys.exit(main())
