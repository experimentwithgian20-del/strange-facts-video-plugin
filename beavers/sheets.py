# three sheets with one labelled sample picture per scene, for approval: python beavers/sheets.py <frames dir>
import sys, glob
from PIL import Image, ImageDraw, ImageFont
N = ['Beavers from the sky', 'Homes by the lake', 'The plan', 'The angry mule ride', 'What if they fly?', 'Army parachutes', 'The willow box', 'The pop-open box', 'Meet Geronimo', 'Again and again', '76 beavers', '75 made it', 'Three lady beavers', 'One year later', 'Best flight ever']
F = sorted(glob.glob(sys.argv[1] + '/[0-9]*.png')); assert len(F) == 15; ft = ImageFont.truetype('wojtek/assets/fonts/lilita-one-latin-400-normal.woff2', 34)
for s in range(3):
    im = Image.new('RGB', (5 * 560, 1040), 'white'); d = ImageDraw.Draw(im)
    for i in range(5): k = s * 5 + i; im.paste(Image.open(F[k]).convert('RGB').resize((540, 960), Image.LANCZOS), (i * 560 + 10, 10)); d.text((i * 560 + 280, 1005), f'{k + 1}. {N[k]}', font=ft, fill='#241726', anchor='mm')
    im.save(f'beavers/samples_{s + 1}.jpg', quality=90)
