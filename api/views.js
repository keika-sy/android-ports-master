// Penghitung kunjungan dashboard. Data disimpan sebagai satu JSON di
// Vercel Blob (store "android-ports-views", terhubung ke project ini).
// GET /api/views        -> baca jumlah
// GET /api/views?hit=1  -> tambah 1 lalu kembalikan jumlah baru
import { list, put } from "@vercel/blob";

const PATH = "views.json";

async function readCount() {
  const { blobs } = await list({ prefix: PATH, limit: 1 });
  if (!blobs.length) return 0;
  const res = await fetch(blobs[0].url, { cache: "no-store" });
  if (!res.ok) return 0;
  const data = await res.json().catch(() => ({}));
  return Number(data.views) || 0;
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  // Dashboard yang sama juga hidup di GitHub Pages; izinkan dia
  // membaca/menambah hitungan yang sama dari origin lain.
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "GET, OPTIONS");
  if (req.method === "OPTIONS") return res.status(204).end();
  try {
    let views = await readCount();
    if (req.query && req.query.hit) {
      views += 1;
      await put(PATH, JSON.stringify({ views }), {
        access: "public",
        addRandomSuffix: false,
        allowOverwrite: true,
        contentType: "application/json",
        cacheControlMaxAge: 0,
      });
    }
    res.status(200).json({ views });
  } catch (e) {
    res.status(500).json({ error: "views unavailable" });
  }
}
