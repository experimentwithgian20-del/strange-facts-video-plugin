#!/bin/bash
# collect the frames of all five computers, check them, then picture + captions + sound -> beavers/beavers.mp4
cd "$(dirname "$0")"; F=../scene/out/beavers; mkdir -p $F
if [ "$(ls $F | wc -l)" != 1965 ]; then # already complete when one computer rendered everything into $F
U=$(git remote get-url origin); T=$(mktemp -d)
for n in 1 2 3 4 5; do git clone -q --depth 1 --single-branch --branch render/beavers-$n "$U" $T/$n & done; wait
for n in 1 2 3 4 5; do cp $T/$n/beavers/frames/*.png $F/ || exit 1; done; rm -rf "$T" # copied one by one: some frames were made twice, computer 3 has the better plane ceiling
fi
../.venv/bin/python ../full/check.py $F 1965 126,333,429,592,702,798,1025,1129,1244,1411,1555,1608,1727,1823
[ "$(ls $F | wc -l)" = 1965 ] || { echo "frames missing"; exit 1; }
ffmpeg -loglevel error -y -framerate 30 -i $F/%04d.png -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709,unsharp=5:5:0.4" -g 15 assets/shot.mp4 || exit 1
../.venv/bin/python mix.py | tail -1 && ../.venv/bin/python build.py || exit 1
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1
[ ! -x /opt/pw-browsers/chromium ] || export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium
npx --prefix .. hyperframes render -o beavers.mp4 2>&1 | grep -E "rendered in|rror"
ffprobe -v error -show_entries format=duration,size:stream=codec_type,width,height,nb_frames -of csv=p=0 beavers.mp4
