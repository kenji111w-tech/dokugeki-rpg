# アプリのアイコン（自作の図形：フラスコと「毒劇」の文字）→ icons/
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
S = 1024
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
def draw():
    im = Image.new('RGB', (S, S), '#1a1426')
    d = ImageDraw.Draw(im)
    # 背景のやわらかい光
    glow = Image.new('L', (S, S), 0); ImageDraw.Draw(glow).ellipse((180, 120, 844, 784), fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    im.paste(Image.new('RGB', (S, S), '#3a2a5a'), (0, 0), glow)
    d = ImageDraw.Draw(im)
    # フラスコ（三角フラスコ）
    neck = [(452, 170), (572, 170), (572, 380)]
    body = [(452, 170), (572, 170), (572, 380), (790, 760), (234, 760), (452, 380)]
    d.polygon(body, fill='#e8eef8', outline='#ffffff')
    # 中の液（下半分）
    liq = [(345, 572), (679, 572), (790, 760), (234, 760)]
    d.polygon(liq, fill='#7ad86a')
    d.rectangle((432, 150, 592, 190), fill='#ffffff')
    # 泡
    for x, y, r in [(470, 620, 22), (560, 660, 16), (620, 610, 12), (420, 690, 14)]:
        d.ellipse((x - r, y - r, x + r, y + r), fill='#b8f0a8')
    # ラベル（白地に赤で「劇」、赤地に白で「毒」）
    d.rounded_rectangle((318, 410, 512, 540), 14, fill='#c8202a')
    d.rounded_rectangle((512, 410, 706, 540), 14, fill='#ffffff', outline='#c8202a', width=10)
    f = ImageFont.truetype(FONT, 110)
    d.text((415, 475), '毒', font=f, fill='#ffffff', anchor='mm')
    d.text((609, 475), '劇', font=f, fill='#c8202a', anchor='mm')
    # 下の文字
    f2 = ImageFont.truetype(FONT, 120)
    d.text((512, 880), '毒物劇物', font=f2, fill='#ffffff', anchor='mm')
    return im
im = draw()
for name, size in [('icon-512.png', 512), ('icon-192.png', 192), ('apple-touch-icon.png', 180)]:
    im.resize((size, size), Image.LANCZOS).save(ROOT / 'icons' / name)
print('icons ok')
