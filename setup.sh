#!/bin/bash
# one time per computer: Blender 5.3.1 as a Python module, plus the caption tools
set -e; cd "$(dirname "$0")"
[ -d .venv ] || uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python bpy==5.3.1 numpy scipy pillow
npm ci --no-audit --no-fund
for f in full wojtek mike beavers; do mkdir -p $f/assets/fonts; cp node_modules/gsap/dist/gsap.min.js $f/assets/; cp node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2 $f/assets/fonts/; done
.venv/bin/python -c "import bpy; print('ready: Blender', bpy.app.version_string)"
