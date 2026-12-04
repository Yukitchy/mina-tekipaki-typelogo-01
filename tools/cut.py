# gen/N.png（ChatGPT生成）→ 透過のタイプロゴ out/N-word.png と、正本アイコンと横に並べた out/N-lockup.png。形は触らない
# 透過: 白地で出た画像は「白からの色抜き」で全体を透過に（黒・赤のフラットな文字なので内側の白も抜けて紙色が透ける＝正）
import sys
from PIL import Image
def unwhite(im):
    im = im.convert('RGBA'); px = im.load(); W, H = im.size
    if im.getextrema()[3][0] < 250: return im  # 既に透過で出ている
    for y in range(H):
        for x in range(W):
            r, g, b, _ = px[x, y]; a = max(255 - r, 255 - g, 255 - b)
            if a < 8: px[x, y] = (0, 0, 0, 0); continue
            k = a / 255; un = lambda c: max(0, min(255, round((c - 255 * (1 - k)) / k)))
            px[x, y] = (un(r), un(g), un(b), a)
    return im
def trim(im): return im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
ICON = trim(Image.open('assets/tekipaki-icon.png').convert('RGBA'))
def run(n):
    w = trim(unwhite(Image.open(f'gen/{n}.png'))); w.save(f'out/{n}-word.png')
    H = 400; ic = ICON.resize((round(ICON.width * H / ICON.height), H), Image.LANCZOS)
    wh = round(H * .46); wd = w.resize((round(w.width * wh / w.height), wh), Image.LANCZOS)  # ponytail: 文字高=アイコンの46%固定。案ごとに目で直すなら notes.json に倍率を足す
    gap = round(H * .14); L = Image.new('RGBA', (ic.width + gap + wd.width, H))
    L.alpha_composite(ic, (0, 0)); L.alpha_composite(wd, (ic.width + gap, (H - wh) // 2)); L.save(f'out/{n}-lockup.png')
    og = Image.new('RGB', (1200, 630), '#F1EFEA'); l = L.copy(); l.thumbnail((1040, 420), Image.LANCZOS)
    og.paste(l, ((1200 - l.width) // 2, (630 - l.height) // 2), l); og.save(f'out/{n}-og.jpg', quality=90)
    print(n, 'ok', w.size, L.size)
for n in sys.argv[1:]: run(n)
