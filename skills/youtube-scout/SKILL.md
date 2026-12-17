---
name: youtube-scout
description: Extrae información real de canales y videos de YouTube de forma segura y local con yt-dlp (sin API keys, sin servidores de terceros, sin credenciales). Usar SIEMPRE que se necesite listar los videos de un canal con títulos + vistas + fechas + duración, descargar los thumbnails de un canal para analizarlos visualmente, o bajar la transcripción/subtítulos de un video para entender su estructura (hook, ritmo, CTA). Es la fuente de datos para auditar un canal con clon-eloisa-wolf / clon-paddy-galloway / mesa-youtube — dale a los clones los títulos, las vistas, las tapas y las transcripciones reales para que "naveguen" el canal de verdad. Activar con "traé los videos de mi canal", "sacá los títulos y vistas", "bajá los thumbnails", "leé la transcripción de este video", "qué video funcionó mejor". NO usar para métricas nativas del PROPIO canal del usuario (impresiones, CTR, retención, tráfico) — eso sale de `publer-analytics`, que ya está conectado a su YouTube.
---

# YouTube Scout — datos reales de YouTube, local y seguro

Extrae información de YouTube usando **yt-dlp** (proyecto open-source, estándar de la industria, ~80K estrellas). Todo corre **local en la máquina del usuario**: no usa API keys, no manda datos a terceros, no toca credenciales. Solo lee lo que YouTube ya expone públicamente.

## Cuándo usar esto vs. otras fuentes

| Necesito… | Fuente correcta |
|---|---|
| Títulos + vistas + fechas + duración de TODOS los videos de un canal | **este skill** (`channel_report.py`) |
| Los thumbnails de un canal para analizarlos con la vista | **este skill** (comando de thumbnails) |
| La transcripción de un video para entender su estructura | **este skill** (comando de transcript) |
| Métricas NATIVAS del propio canal del usuario (CTR, retención, impresiones, tráfico, mejores horarios) | **`publer-analytics`** (ya conectado a su YouTube) |
| Auditar el canal en voz de un experto | pasar estos datos a **`clon-eloisa-wolf`** / **`clon-paddy-galloway`** / **`mesa-youtube`** |

## Requisito
`yt-dlp` instalado (una vez): `pip3 install --user --upgrade yt-dlp`. Se invoca siempre como `python3 -m yt_dlp` (evita problemas de PATH).

## 1. Listar los videos de un canal (títulos + métricas públicas)
```bash
python3 scripts/channel_report.py @nombredelcanal
# o una URL completa; salida por defecto en data/channel.tsv + TOP 10 por vistas en pantalla
```
El TSV trae: `view_count · like_count · comment_count · upload_date · duration · id · title`. Es la materia prima para el diagnóstico de nicho/empaque de Eloisa y el de packaging/CTR de Paddy. (Modo completo: fetchea cada video, tarda ~1-3 min para 50 videos. Para solo títulos rápido, usar `--flat-playlist`.)

## 2. Bajar los thumbnails (para VERLOS)
```bash
# de un canal (todos) o de un video puntual:
python3 -m yt_dlp --skip-download --write-thumbnail --convert-thumbnails jpg \
  -o "data/thumbs/%(upload_date)s_%(id)s_%(title).60s.%(ext)s" \
  "https://www.youtube.com/@nombredelcanal/videos"
```
Después, leé las imágenes con la herramienta Read para analizarlas visualmente (contraste, si la idea se lee en 1 segundo, si comunica el dolor del avatar). Esto cierra la auditoría de empaque de Eloisa con las tapas reales.

## 3. Bajar la transcripción de un video (para entender la estructura)
```bash
python3 -m yt_dlp --skip-download --write-auto-subs --write-subs \
  --sub-langs "es.*,en.*" --convert-subs srt \
  -o "data/subs/%(id)s_%(title).60s.%(ext)s" \
  "https://www.youtube.com/watch?v=VIDEO_ID"
```
Leé el `.srt` resultante para mapear: cold open/hook (primeros ~30s), ritmo, cuándo aparece el CTA/medio de salida, y la estructura narrativa. Útil para "¿qué hizo bien el video que más funcionó?" (crúzalo con las vistas del paso 1).

## Flujo recomendado para una auditoría con datos reales
1. `channel_report.py` → ordená por vistas → identificá los 3-5 que más funcionaron.
2. Bajá los thumbnails del canal → miralos → auditá el empaque.
3. Bajá las transcripciones de los top → mapeá su estructura.
4. Pasá todo (títulos+vistas+tapas+estructura) a `clon-eloisa-wolf` y `clon-paddy-galloway` (o a `mesa-youtube` para el debate) para que auditen con evidencia real, no supuestos.
5. Para las métricas nativas del canal (CTR/retención/tráfico), sumá `publer-analytics`.

## Seguridad
- Solo lectura de datos públicos de YouTube. No inicia sesión, no pide contraseñas, no maneja tokens.
- No envía nada a servidores de terceros; yt-dlp habla directo con YouTube (igual que abrir el navegador).
- Respetá el uso: es para analizar el canal propio del usuario y referentes públicos, no para scraping masivo ni republicación.
