# 투명 배경 아이콘 시트(4칸×3줄)와 배경 시트(2×2)를 칸별로 잘라 webp로 저장.
# 사용: python3 tools/cut_icons.py   (pip install numpy pillow)
# 원본: assets/sheets/sheet2_backgrounds.png, sheet3_card_art.png, sheet4_relics_nodes.png (ChatGPT 공유 링크의 원본 PNG)
import os, numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..')
def P(*a): return os.path.join(R, *a)

def grid(src, names, outdir, size):
    im = Image.open(P('assets/sheets', src)).convert('RGBA'); W, H = im.size
    os.makedirs(P(outdir), exist_ok=True)
    for i, n in enumerate(names):
        if not n: continue
        c, r = i % 4, i // 4
        cell = im.crop((c * W // 4, r * H // 3, (c + 1) * W // 4, (r + 1) * H // 3))
        a = np.asarray(cell)[..., 3]; ys, xs = np.where(a > 24)
        cell = cell.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        w, h = cell.size; s = int(max(w, h) * 1.04)              # 정사각 + 여백 2%
        sq = Image.new('RGBA', (s, s)); sq.paste(cell, ((s - w) // 2, (s - h) // 2))
        sq.resize((size, size), Image.LANCZOS).save(P(outdir, n + '.webp'), quality=88, method=6)

grid('sheet3_card_art.png', ['sword', 'hammer', 'shield', 'counter', 'swap', 'eye', 'fang', 'wall', 'dice', 'boot', 'armor', 'chest'], 'assets/cards', 192)
grid('sheet4_relics_nodes.png', ['lens', 'abacus', 'coin', 'thorns', 'chalice', 'seven', None, None], 'assets/relics', 128)
grid('sheet4_relics_nodes.png', [None] * 7 + ['F', 'E', 'R', 'T', 'B'], 'assets/nodes', 128)

# 배경: 2×2, 검은 테두리 안쪽만
bg = Image.open(P('assets/sheets/sheet2_backgrounds.png')).convert('RGB')
os.makedirs(P('assets/bg'), exist_ok=True)
for n, box in [('hall', (21, 20, 756, 499)), ('castle', (780, 20, 1515, 500)), ('parchment', (21, 523, 756, 1001)), ('campfire', (780, 523, 1515, 1001))]:
    bg.crop(box).save(P('assets/bg', n + '.webp'), quality=84, method=6)
print('ok')
