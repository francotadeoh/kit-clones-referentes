#!/usr/bin/env python3
"""
youtube-scout · channel_report.py
Lista TODOS los videos de un canal de YouTube con métricas públicas usando yt-dlp (local, sin API key).
Salida: TSV (view_count, like_count, comment_count, upload_date, duration, id, title) + TOP por vistas en pantalla.

Uso:
  python3 channel_report.py @handle
  python3 channel_report.py https://www.youtube.com/@handle/videos salida.tsv
"""
import subprocess, sys
from pathlib import Path

FIELDS = "%(view_count)s\t%(like_count)s\t%(comment_count)s\t%(upload_date)s\t%(duration)s\t%(id)s\t%(title)s"
HEADER = "view_count\tlike_count\tcomment_count\tupload_date\tduration\tid\ttitle"


def normalize(url: str) -> str:
    if url.startswith("@"):
        return f"https://www.youtube.com/{url}/videos"
    if "watch?v=" in url or "/shorts/" in url:
        return url
    if "/videos" not in url:
        return url.rstrip("/") + "/videos"
    return url


def to_int(x: str) -> int:
    try:
        return int(x)
    except (ValueError, TypeError):
        return 0


def main() -> None:
    if len(sys.argv) < 2:
        print("uso: channel_report.py <@handle | url> [salida.tsv]")
        sys.exit(1)
    url = normalize(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "data" / "channel.tsv"
    out.parent.mkdir(parents=True, exist_ok=True)

    # player_client=android_vr esquiva el error "The page needs to be reloaded" del cliente web
    # (YouTube bloquea el default). --sleep-requests evita el throttling al pedir muchos videos.
    cmd = ["python3", "-m", "yt_dlp", "--skip-download", "--ignore-errors", "--no-warnings",
           "--extractor-args", "youtube:player_client=android_vr",
           "--sleep-requests", "1.0", "--print", FIELDS, url]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    rows = [ln.split("\t") for ln in res.stdout.splitlines() if ln.strip() and "\t" in ln]

    with open(out, "w") as f:
        f.write(HEADER + "\n")
        for r in rows:
            f.write("\t".join(r) + "\n")

    ranked = sorted(rows, key=lambda r: to_int(r[0]), reverse=True)
    total_views = sum(to_int(r[0]) for r in rows)
    print(f"{len(rows)} videos -> {out}")
    print(f"vistas totales: {total_views:,} | promedio: {total_views // max(len(rows),1):,}/video")
    print("\nTOP 10 por vistas:")
    for r in ranked[:10]:
        print(f"  {to_int(r[0]):>7,} | {r[3]} | {r[6][:66]}")
    print("\nBOTTOM 5 por vistas:")
    for r in ranked[-5:]:
        print(f"  {to_int(r[0]):>7,} | {r[3]} | {r[6][:66]}")


if __name__ == "__main__":
    main()
