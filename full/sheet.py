# contact sheet with frame numbers, for looking at many frames at once. usage: sheet.py <frames dir> <out.png> [f,f,f]
import sys, glob
from PIL import Image, ImageDraw
d, o = sys.argv[1:3]; F = [f'{d}/{int(x):04d}.png' for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else sorted(glob.glob(d + '/[0-9]*.png'))
n = min(8, len(F)); s = Image.new('RGB', (n * 300, -(-len(F) // n) * 534))
for i, f in enumerate(F): im = Image.open(f).convert('RGB').resize((298, 530)); ImageDraw.Draw(im).text((6, 6), f[-8:-4], fill='red'); s.paste(im, (i % n * 300, i // n * 534))
s.save(o)
