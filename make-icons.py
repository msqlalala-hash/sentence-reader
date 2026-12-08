from PIL import Image, ImageDraw
from pathlib import Path
p = Path('C:/Users/33509/WorkBuddy/2026-12-02-15-43-43/reader')
for size in (192, 512):
    im = Image.new('RGB', (size, size), '#2e302d')
    d = ImageDraw.Draw(im)
    m = size // 16
    d.rounded_rectangle((m*2, m*2, size-m*2, size-m*2), radius=size//10, fill='#fffdf8')
    for j, y in enumerate((5, 7, 9)):
        w = 10 if j < 2 else 7
        d.line((m*3, m*y, m*(3+w), m*y), fill='#b98a4b', width=max(4, size//40))
    d.ellipse((size-m*10, size-m*10, size-m*4, size-m*4), fill='#f1e4cd')
    d.line((size-m*8, size-m*7, size-m*7, size-m*6, size-m*5, size-m*8), fill='#b98a4b', width=max(4, size//40), joint='curve')
    im.save(p / f'icon-{size}.png')
print('ICONS_OK')
