#!/usr/bin/env bash
# build_zips.sh — arma el .zip de cada skill, igual todas las veces.
#
# POR QUÉ EXISTE. Los zips se venían haciendo a mano, uno por uno y con métodos distintos: en el
# disco llegaron a convivir tres builds de `clon-mcdonalds.zip` con md5 distinto, y el de
# `youtube-scout` estaba comprimido con el Finder, así que traía basura `__MACOSX/`. Sin un build
# reproducible no hay forma de saber cuál es el artefacto que se entrega.
#
# LO QUE GARANTIZA:
#   · la carpeta del skill queda en la raíz del zip, que es lo que exige claude.ai;
#   · no entra `_build/` (material crudo de construcción) ni `data/` (cache de scraping);
#   · no entra basura de macOS (`.DS_Store`, `__MACOSX`, `._*`);
#   · timestamps normalizados, así que el mismo contenido da siempre el mismo md5.
#
#   ./build_zips.sh            # arma todos
#   ./build_zips.sh clon-hormozi   # arma uno
set -euo pipefail
cd "$(dirname "$0")"

SKILLS=("${@:-}")
if [ -z "${SKILLS[0]:-}" ]; then
  SKILLS=()
  for d in skills/*/; do SKILLS+=("$(basename "$d")"); done
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

for s in "${SKILLS[@]}"; do
  src="skills/$s"
  [ -d "$src" ] || { echo "no existe $src"; exit 1; }
  rm -rf "${TMP:?}/$s"
  rsync -a --exclude '_build' --exclude 'data' --exclude '.DS_Store' --exclude '._*' "$src/" "$TMP/$s/"
  # Fecha fija: el zip no puede cambiar de md5 solo porque se corrió otro día.
  find "$TMP/$s" -exec touch -t 202001010000 {} +
  rm -f "skills/$s.zip"
  ( cd "$TMP" && zip -q -r -X "$OLDPWD/skills/$s.zip" "$s" )
  n=$(unzip -Z1 "skills/$s.zip" | grep -vc '/$' || true)
  printf '%-22s %8s b  %3s archivos  md5 %s\n' "$s" \
    "$(stat -f%z "skills/$s.zip")" "$n" "$(md5 -q "skills/$s.zip")"
done
