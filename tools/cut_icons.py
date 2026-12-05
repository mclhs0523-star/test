# 투명 배경 아이콘·캐릭터 시트와 배경 시트(2×2)를 칸별로 잘라 webp로 저장.
# 사용: python3 tools/cut_icons.py   (pip install numpy pillow)
# 원본: assets/sheets/sheet2~6 (ChatGPT 공유 링크의 원본 PNG). sheet5는 투명 캐릭터 시트(3×2), sheet6은 아이콘(5×4)
import os, numpy as np
from scipy import ndimage as nd
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..')
def P(*a): return os.path.join(R, *a)

def grid(src, names, outdir, size, cols=4, rows=3):
    im = Image.open(P('assets/sheets', src)).convert('RGBA'); W, H = im.size
    os.makedirs(P(outdir), exist_ok=True)
    for i, n in enumerate(names):
        if not n: continue
        c, r = i % cols, i // cols
        cell = im.crop((c * W // cols, r * H // rows, (c + 1) * W // cols, (r + 1) * H // rows))
        a = np.asarray(cell)[..., 3].copy()
        lab, k = nd.label(a > 24, structure=np.ones((3, 3)))          # 옆 칸에서 넘어온 가장자리 티끌·아주 작은 점 제거
        for j, sl in enumerate(nd.find_objects(lab)):
            sz = (lab[sl] == j + 1).sum()
            edge = sl[0].start == 0 or sl[1].start == 0 or sl[0].stop == a.shape[0] or sl[1].stop == a.shape[1]
            if sz < 25 or (edge and sz < 3000): a[lab == j + 1] = 0
        cell = Image.fromarray(np.dstack([np.asarray(cell)[..., :3], np.minimum(np.asarray(cell)[..., 3], np.where(nd.binary_dilation(a > 0, iterations=2), 255, 0))]).astype(np.uint8))
        ys, xs = np.where(a > 24)
        cell = cell.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        w, h = cell.size; s = int(max(w, h) * 1.04)              # 정사각 + 여백 2%
        sq = Image.new('RGBA', (s, s)); sq.paste(cell, ((s - w) // 2, (s - h) // 2))
        sq.resize((size, size), Image.LANCZOS).save(P(outdir, n + '.webp'), quality=88, method=6)

grid('sheet3_card_art.png', ['sword', 'hammer', 'shield', 'counter', 'swap', 'eye', 'fang', 'wall', 'dice', 'boot', 'armor', 'chest'], 'assets/cards', 192)
grid('sheet4_relics_nodes.png', ['lens', 'abacus', 'coin', 'thorns', 'chalice', 'seven', None, None], 'assets/relics', 128)
grid('sheet4_relics_nodes.png', [None] * 7 + ['F', 'E', 'R', 'T', 'B'], 'assets/nodes', 128)
grid('sheet6_icons2.png', ['dagger', 'scalpel', 'cards', 'mask', 'chip', 'scroll', 'quill', 'mirror', 'flask', 'smoke',
     'drop', 'skull', 'beak', 'cross', 'banner', 'claw'], 'assets/cards', 192, 5, 4)
grid('sheet6_icons2.png', [None] * 16 + ['crest', 'whet', 'glass', 'herb'], 'assets/relics', 128, 5, 4)

# 투명 캐릭터 시트: 칸마다 큰 덩어리(작은 티끌 제외)만 남기고 딱 맞게 자름. 크기는 그대로(index.html의 CH에 가로·세로를 적음)
def chars(src, names, cols, rows):
    im = Image.open(P('assets/sheets', src)).convert('RGBA'); W, H = im.size
    for i, n in enumerate(names):
        if not n: continue
        c, r = i % cols, i // cols
        cell = np.asarray(im.crop((c * W // cols, r * H // rows, (c + 1) * W // cols, (r + 1) * H // rows))).copy()
        lab, k = nd.label(cell[..., 3] > 24, structure=np.ones((3, 3)))
        sz = nd.sum(np.ones_like(lab), lab, range(1, k + 1))
        keep = np.isin(lab, [j + 1 for j, v in enumerate(sz) if v > 150])
        cell[..., 3] = np.where(nd.binary_dilation(keep, iterations=2), cell[..., 3], 0)
        ys, xs = np.where(cell[..., 3] > 24)
        out = Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        out.save(P('assets/chars', n + '.webp'), quality=88, method=6); print(n, out.size)
chars('sheet5_chars2.png', ['gambler', 'forger', 'plague', 'skel', 'garg'], 3, 2)

# 배경: 2×2, 검은 테두리 안쪽만
bg = Image.open(P('assets/sheets/sheet2_backgrounds.png')).convert('RGB')
os.makedirs(P('assets/bg'), exist_ok=True)
for n, box in [('hall', (21, 20, 756, 499)), ('castle', (780, 20, 1515, 500)), ('parchment', (21, 523, 756, 1001)), ('campfire', (780, 523, 1515, 1001))]:
    bg.crop(box).save(P('assets/bg', n + '.webp'), quality=84, method=6)
print('ok')
