"""our own made-up magazine cover, with the sample render as its photo -> scene/cards/magazine.png"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
ft = lambda s: ImageFont.truetype('../../wojtek/assets/fonts/lilita-one-latin-400-normal.woff2', s)
im = Image.new('RGBA', (1000, 1300), '#c23a30'); d = ImageDraw.Draw(im); ph = Image.open('../../mike/sample_3d.png').convert('RGB').crop((420, 860, 1080, 1470)).resize((900, 832)); ph = ImageOps.colorize(ImageOps.autocontrast(ImageOps.grayscale(ph)), '#1d1a1c', '#f7f0e0'); im.paste(ph, (50, 235))
d.rectangle((0, 0, 999, 1299), outline='#241726', width=16); d.rectangle((50, 235, 950, 1067), outline='#f7f0e0', width=8)
d.text((500, 125), 'MAGAZINE', font=ft(150), fill='#fff6e4', anchor='mm', stroke_width=6, stroke_fill='#241726'); d.text((500, 1135), 'THE HEADLESS CHICKEN', font=ft(72), fill='#ffd84a', anchor='mm', stroke_width=5, stroke_fill='#241726'); d.text((500, 1220), 'OCTOBER 1945', font=ft(50), fill='#fff6e4', anchor='mm'); im.save('../../scene/cards/magazine.png')
