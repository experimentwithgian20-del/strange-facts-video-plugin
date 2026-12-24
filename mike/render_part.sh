#!/bin/bash
# mike/render_part.sh <1-5>   renders one computer's share and pushes the frames to branch render/mike-<n> every 10 minutes.
# Safe to run again after a restart: it carries on from the frames already on that branch.
set -u; N=$1; cd "$(dirname "$0")/.."; R=$PWD; W=$R/scene/out/mpart$N; B=render/mike-$N; F=$W/mike/frames
case $N in # last frame not included; computer 1 is the slowest, so it gets less
  1) J="open dinner axe:288:320"; T=320;;
  2) J="axe:320:396 morning feed:452:530"; T=210;; # slow computer, so 4 takes the rest
  3) J="lab:730:860 stem tour:978:1137"; T=407;;
  4) J="tour:1137:1169 grow night forgot:1509:1545 feed:530:604 how lab:657:730"; T=608;;
  5) J="forgot:1545:1563 festival record end"; T=405;;
  *) echo "part 1-5"; exit 1;; esac
[ -x .venv/bin/python ] || ./setup.sh || exit 1
mkdir -p scene/out; git fetch -q origin "$B" 2>/dev/null && S=FETCH_HEAD || S=HEAD
[ -e "$W/.git" ] || git worktree add -q --detach "$W" $S || exit 1
mkdir -p "$F"
sync() { git -C "$W" add mike/frames/[0-9]*.png 2>/dev/null; git -C "$W" diff --cached --quiet || git -C "$W" commit -qm "chore: Mike frames part $N"; for i in 2 4 8 16 60; do git -C "$W" push -q origin "HEAD:refs/heads/$B" && return; sleep $i; done; echo "PUSH FAILED"; }
( while sleep 600; do sync; echo "$(ls "$F" | wc -l)/$T frames"; done ) & L=$!
FILM=mike ./render.sh "$F" $J; ok=$?; kill $L; wait $L 2>/dev/null; sync
n=$(ls "$F" | wc -l); [ $ok = 0 ] && [ "$n" = "$T" ] && echo "PART $N DONE $n frames" || echo "PART $N FAILED $n/$T"
