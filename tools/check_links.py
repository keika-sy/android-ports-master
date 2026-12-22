#!/usr/bin/env python3
"""Periksa link katalog Android Ports (stdlib saja).

404/410 dianggap mati. 401/403/429 dan timeout dilaporkan terpisah karena
sering berarti perlindungan bot/rate limit, bukan link yang benar-benar mati.
"""
import argparse, csv, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

UA = "android-ports-master-link-check/1.0 (+https://github.com/keika-sy/android-ports-master)"

def probe(url: str, timeout: float) -> tuple[str, str]:
    for method in ("HEAD", "GET"):
        req = Request(url, method=method, headers={"User-Agent": UA, "Range": "bytes=0-0"})
        try:
            with urlopen(req, timeout=timeout) as r:
                return ("ok" if r.status < 400 else "dead" if r.status in (404, 410) else "blocked", str(r.status))
        except HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 501):
                continue
            if e.code in (404, 410):
                return ("dead", str(e.code))
            return ("blocked", str(e.code))
        except (URLError, TimeoutError, OSError) as e:
            if method == "HEAD":
                continue
            return ("error", type(e).__name__)
    return ("error", "tidak ada respons")

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--csv", default="data/ports.csv")
    ap.add_argument("--out", default="link-report.md")
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--timeout", type=float, default=12)
    ap.add_argument("--limit", type=int, default=0, help="batasi jumlah URL untuk smoke test")
    a = ap.parse_args()

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    urls = sorted({(r.get("URL") or "").strip() for r in rows})
    links = [u for u in urls if u.startswith(("http://", "https://"))]
    skipped = len(urls) - len(links)
    if a.limit:
        links = links[: a.limit]

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        results = list(ex.map(lambda u: (u, *probe(u, a.timeout)), links))
    counts = Counter(status for _, status, _ in results)

    lines = [
        "# Laporan cek link Android Ports",
        "",
        f"- URL unik diperiksa: {len(links)}",
        f"- Nilai URL bukan tautan dilewati: {skipped}",
        f"- OK: {counts['ok']}",
        f"- Mati (404/410): {counts['dead']}",
        f"- Terblokir/rate-limit: {counts['blocked']}",
        f"- Error jaringan/timeout: {counts['error']}",
        "",
    ]
    for status, title in (("dead", "Link mati"), ("blocked", "Terblokir / rate-limit"), ("error", "Error jaringan")):
        items = [(u, code) for u, s, code in results if s == status]
        if items:
            lines += [f"## {title} ({len(items)})", ""]
            lines += [f"- `{code}` {u}" for u, code in items]
            lines.append("")
    Path(a.out).write_text("\n".join(lines), encoding="utf-8")
    print(f"diperiksa={len(links)} ok={counts['ok']} mati={counts['dead']} "
          f"terblokir={counts['blocked']} error={counts['error']} dilewati={skipped}")
    return 1 if counts["dead"] else 0

if __name__ == "__main__":
    sys.exit(main())
