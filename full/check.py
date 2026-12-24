# every frame present, right size, not black, not a repeat, no sudden one-frame glitch. usage: check.py [frames dir] [frame count] [first frame of each shot, comma separated]
import sys, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
D = sys.argv[1] if len(sys.argv) > 1 else '../scene/out/full720'; N = int(sys.argv[2]) if len(sys.argv) > 2 else 1690; CUT = set(map(int, sys.argv[3].split(','))) if len(sys.argv) > 3 else {121, 276, 331, 381, 505, 573, 696, 732, 880, 920, 1156, 1228, 1318, 1467, 1502, 1563}
def load(f):
    p = f'{D}/{f:04d}.png'
    if not os.path.exists(p): return None
    try: im = Image.open(p); z = im.size; return z, np.asarray(im.convert('RGB').resize((108, 192), Image.BOX), float)
    except Exception as e: return str(e), None
with ThreadPoolExecutor(2) as ex: X = list(ex.map(load, range(N)))
miss = [f for f, x in enumerate(X) if x is None]; bad = [(f, x[0]) for f, x in enumerate(X) if x and (x[0] != (720, 1280) or x[1].mean() < 25)]
G = [None if x is None or x[1] is None else x[1] for x in X]; d = lambda a, b: np.abs(G[a] - G[b]).mean()
same = [f for f in range(1, N) if G[f] is not None and G[f - 1] is not None and d(f, f - 1) < 1e-3]
spike = [(f, round(d(f, f - 1), 1)) for f in range(1, N - 1) if f not in CUT and f + 1 not in CUT and all(G[k] is not None for k in (f - 1, f, f + 1)) and d(f, f - 1) > 4 and d(f, f + 1) > 4 and d(f - 1, f + 1) < .6 * min(d(f, f - 1), d(f, f + 1))]
print('have', N - len(miss), 'missing', miss[:3], '...' if len(miss) > 3 else '', '| bad', bad, '| repeats', same, '| glitches', spike)
