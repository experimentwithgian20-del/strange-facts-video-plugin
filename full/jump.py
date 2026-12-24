# finds one-frame jumps (something teleports) that check.py does not see. usage: jump.py <frames dir> <first frame of each shot, comma separated>
import sys, glob, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
C = set(map(int, sys.argv[2].split(','))); F = {int(os.path.basename(p)[:4]): p for p in sorted(glob.glob(sys.argv[1] + '/[0-9]*.png'))}
with ThreadPoolExecutor(3) as ex: I = dict(zip(F, ex.map(lambda p: np.asarray(Image.open(p).convert('L').resize((90, 160)), float), F.values())))
D = {n: abs(I[n] - I[n - 1]).mean() for n in I if n - 1 in I and n not in C}
print(len(I), 'frames, jumps', [(n, round(d, 1)) for n, d in D.items() if d > 4 and d > 2.2 * max(D.get(n - 1, 9e9), D.get(n + 1, 9e9))])
