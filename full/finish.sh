#!/bin/bash
# all frames ready -> picture, captions, labels, sound -> emu_war_full.mp4
cd "$(dirname "$0")"; F=../scene/out/full720; [ "$(ls $F | wc -l)" -ge 1690 ] || { echo "frames missing"; exit 1; }
ffmpeg -loglevel error -y -framerate 30 -i $F/%04d.png -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709,unsharp=5:5:0.4" -g 15 assets/shot.mp4 || exit 1
../.venv/bin/python mix.py | tail -1 && ../.venv/bin/python build.py || exit 1
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1
[ ! -x /opt/pw-browsers/chromium ] || export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium
npx --prefix .. hyperframes render -o emu_war_full.mp4 2>&1 | grep -E "rendered in|rror"
ffprobe -v error -show_entries format=duration,size:stream=codec_type,width,height,nb_frames -of csv=p=0 emu_war_full.mp4
