#!/bin/bash
# wojtek/render_part.sh <1-6>   renders one computer's share and pushes the frames to branch render/wojtek-<n> every 10 minutes.
# Safe to run again after a restart: it carries on from the frames already on that branch.
set -u; N=$1; cd "$(dirname "$0")/.."; R=$PWD; W=$R/scene/out/part$N; B=render/wojtek-$N; F=$W/wojtek/frames
case $N in # last frame not included; shares are equal in seconds, not in frames
  1) J="open cub"; T=283;;
  6) J="grow wrestle:404:452"; T=169;; # the rest of 1, for the first computer that is free
  2) J="wrestle:452:500 ship desk:646:787"; T=335;;
  3) J="desk:787:801 cassino carry wait:1135:1163"; T=376;;
  4) J="wait:1163:1183 argue badge stripes zoo:1590:1627"; T=464;;
  5) J="zoo:1627:1700 friends end"; T=413;;
  *) echo "part 1-6"; exit 1;; esac
[ -x .venv/bin/python ] || ./setup.sh || exit 1
mkdir -p scene/out; git fetch -q origin "$B" 2>/dev/null && S=FETCH_HEAD || S=HEAD
[ -e "$W/.git" ] || git worktree add -q --detach "$W" $S || exit 1
mkdir -p "$F"
sync() { git -C "$W" add wojtek/frames/[0-9]*.png 2>/dev/null; git -C "$W" diff --cached --quiet || git -C "$W" commit -qm "chore: Wojtek frames part $N"; for i in 2 4 8 16 60; do git -C "$W" push -q origin "HEAD:refs/heads/$B" && return; sleep $i; done; echo "PUSH FAILED"; }
( while sleep 600; do sync; echo "$(ls "$F" | wc -l)/$T frames"; done ) & L=$!
FILM=wojtek ./render.sh "$F" $J; ok=$?; kill $L; wait $L 2>/dev/null; sync
n=$(ls "$F" | wc -l); [ $ok = 0 ] && [ "$n" = "$T" ] && echo "PART $N DONE $n frames" || echo "PART $N FAILED $n/$T"
