#!/bin/bash
# collect the frames of all five computers, check them, then picture + captions + sound -> wojtek/wojtek.mp4
# the redone flash frames (wojtek/fix) go on top
cd "$(dirname "$0")"; F=../scene/out/wojtek; mkdir -p $F
U=$(git remote get-url origin); T=$(mktemp -d)
for n in 1 2 3 4 5; do git clone -q --depth 1 --single-branch --branch render/wojtek-$n "$U" $T/$n & done; wait
cp $T/*/wojtek/frames/*.png $F/ && cp $T/*/wojtek/fix/*.png $F/ || exit 1; rm -rf $T
../.venv/bin/python ../full/check.py $F 2040 125,283,404,500,646,801,970,1135,1183,1373,1510,1590,1700,1893
[ "$(ls $F | wc -l)" = 2040 ] || { echo "frames missing"; exit 1; }
ffmpeg -loglevel error -y -framerate 30 -i $F/%04d.png -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709,unsharp=5:5:0.4" -g 15 assets/shot.mp4 || exit 1
../.venv/bin/python mix.py | tail -1 && ../.venv/bin/python build.py || exit 1
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1
[ ! -x /opt/pw-browsers/chromium ] || export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium
npx --prefix .. hyperframes render -o wojtek.mp4 2>&1 | grep -E "rendered in|rror"
ffprobe -v error -show_entries format=duration,size:stream=codec_type,width,height,nb_frames -of csv=p=0 wojtek.mp4
