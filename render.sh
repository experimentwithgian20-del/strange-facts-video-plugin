#!/bin/bash
# ./render.sh <outdir> [shot | shot:first:last ...]   last frame not included; no shots = whole film
# FILM=wojtek ./render.sh ...   renders the Wojtek film instead of the Emu War
# Safe to stop and restart: finished frames are skipped. One render per computer.
O=$(realpath -m "${1:?outdir}"); shift; cd "$(dirname "$0")/scene"; mkdir -p "$O" out; PY=../.venv/bin/python
exec 9>out/render.lock; flock -n 9 || { echo "already running"; exit 1; }
FILM=${FILM:-shots}; [ $# -gt 0 ] || [ "$FILM" = shots ] || set -- open cub grow wrestle ship desk cassino carry wait argue badge stripes zoo friends end
[ $# -gt 0 ] || set -- opening herd crops beg army range ambush jam chase wait split chicken race home fine emusfine arms
bad=0
for job in "$@"; do
  IFS=: read -r n a b <<< "$job"
  if [ "$n" = opening ]; then $PY -W ignore anim.py "$O" 720 8 ${a:-0} $((${b:-121} - 1))
  else $PY -W ignore $FILM.py "$n" "$O" 720 8 ${a:+$a $b 1}; fi || { echo "FAILED $job"; bad=1; }
done
echo "RENDER DONE $(ls "$O" | wc -l) frames"; exit $bad
