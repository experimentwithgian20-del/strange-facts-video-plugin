#!/bin/bash
# beavers/render_part.sh <1-5>   renders one computer's share and pushes the frames to branch render/beavers-<n> every 10 minutes.
# Safe to run again after a restart: it carries on from the frames already on that branch.
set -u; N=$1; cd "$(dirname "$0")/.."; R=$PWD; W=$R/scene/out/bpart$N; B=render/beavers-$N; F=$W/beavers/frames
case $N in # shares are even by measured seconds per frame, not by frame count
  1) J="open homes count end:1823:1915"; T=478;;
  2) J="willow end:1915:1965"; T=277;; # inside the plane is the slowest
  3) J="map mule idea surplus"; T=465;;
  4) J="pops name again"; T=386;;
  5) J="real reward dams"; T=359;;
  *) echo "part 1-5"; exit 1;; esac
[ -x .venv/bin/python ] || ./setup.sh || exit 1
mkdir -p scene/out; git fetch -q origin "$B" 2>/dev/null && S=FETCH_HEAD || S=HEAD
[ -e "$W/.git" ] || git worktree add -q --detach "$W" $S || exit 1
mkdir -p "$F"
sync() { git -C "$W" add beavers/frames/[0-9]*.png 2>/dev/null; git -C "$W" diff --cached --quiet || git -C "$W" commit -qm "chore: Beaver frames part $N"; for i in 2 4 8 16 60; do git -C "$W" push -q origin "HEAD:refs/heads/$B" && return; sleep $i; done; echo "PUSH FAILED"; }
( while sleep 600; do sync; echo "$(ls "$F" | wc -l)/$T frames"; done ) & L=$!
FILM=beavers ./render.sh "$F" $J; ok=$?; kill $L; wait $L 2>/dev/null; sync
n=$(ls "$F" | wc -l); [ $ok = 0 ] && [ "$n" = "$T" ] && echo "PART $N DONE $n frames" || echo "PART $N FAILED $n/$T"
