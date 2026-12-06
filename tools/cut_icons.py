# 투명 배경 아이콘·캐릭터 시트와 배경 시트(2×2)를 칸별로 잘라 webp로 저장.
# 사용: python3 tools/cut_icons.py   (pip install numpy pillow)
# 원본: assets/sheets/sheet2~6 (ChatGPT 공유 링크의 원본 PNG). sheet5는 투명 캐릭터 시트(3×2), sheet6은 아이콘(5×4), sheet7~10은 이야기 그림·초상화·훈련 교관
import os, numpy as np
from scipy import ndimage as nd
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..')
def P(*a): return os.path.join(R, *a)

def grid(src, names, outdir, size, cols=4, rows=3, bottom=False):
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
        sq = Image.new('RGBA', (s, s)); sq.paste(cell, ((s - w) // 2, s - h if bottom else (s - h) // 2))   # bottom: 상반신 초상화는 아래에 붙임
        sq.resize((size, size), Image.LANCZOS).save(P(outdir, n + '.webp'), quality=88, method=6)

grid('sheet3_card_art.png', ['sword', 'hammer', 'shield', 'counter', 'swap', 'eye', 'fang', 'wall', 'dice', 'boot', 'armor', 'chest'], 'assets/cards', 192)
grid('sheet4_relics_nodes.png', ['lens', 'abacus', 'coin', 'thorns', 'chalice', 'seven', None, None], 'assets/relics', 128)
grid('sheet4_relics_nodes.png', [None] * 7 + ['F', 'E', 'R', 'T', 'B'], 'assets/nodes', 128)
grid('sheet6_icons2.png', ['dagger', 'scalpel', 'cards', 'mask', 'chip', 'scroll', 'quill', 'mirror', 'flask', 'smoke',
     'drop', 'skull', 'beak', 'cross', 'banner', 'claw'], 'assets/cards', 192, 5, 4)
grid('sheet6_icons2.png', [None] * 16 + ['crest', 'whet', 'glass', 'herb'], 'assets/relics', 128, 5, 4)

# 투명 캐릭터 시트: 칸마다 큰 덩어리(작은 티끌 제외)만 남기고 딱 맞게 자름. 크기는 그대로(index.html의 CH에 가로·세로를 적음)
def chars(src, names, cols, rows, height=None):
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
        if height: out = out.resize((round(out.width * height / out.height), height), Image.LANCZOS)   # 다른 캐릭터와 같은 해상도로
        out.save(P('assets/chars', n + '.webp'), quality=88, method=6); print(n, out.size)
chars('sheet5_chars2.png', ['gambler', 'forger', 'plague', 'skel', 'garg'], 3, 2)

# 배경: 2×2, 검은 테두리 안쪽만
bg = Image.open(P('assets/sheets/sheet2_backgrounds.png')).convert('RGB')
os.makedirs(P('assets/bg'), exist_ok=True)
for n, box in [('hall', (21, 20, 756, 499)), ('castle', (780, 20, 1515, 500)), ('parchment', (21, 523, 756, 1001)), ('campfire', (780, 523, 1515, 1001))]:
    bg.crop(box).save(P('assets/bg', n + '.webp'), quality=84, method=6)
print('ok')

# 이야기 그림(불투명 16:9 장면, 2×2): 검은 칸 사이 여백을 찾아 그 안쪽만 잘라 가로 960으로 저장
def _spans(m, n):
    dark = m < 30; out = []; i = 0                         # 어두운 줄(여백)이 아닌 구간들
    while i < len(m):
        if dark[i]: i += 1; continue
        j = i
        while j < len(m) and not dark[j]: j += 1
        if j - i > len(m) // (n * 3): out.append((i, j))
        i = j
    if len(out) != n: out = [(k * len(m) // n, (k + 1) * len(m) // n) for k in range(n)]
    return out
def panels(src, names, outdir, cols=2, rows=2, w=960):
    if not os.path.exists(P('assets/sheets', src)): return
    im = Image.open(P('assets/sheets', src)).convert('RGB'); os.makedirs(P(outdir), exist_ok=True)
    g = np.asarray(im.convert('L')).astype(float)
    xs, ys = _spans(g.mean(0), cols), _spans(g.mean(1), rows)
    for i, n in enumerate(names):
        (x0, x1), (y0, y1) = xs[i % cols], ys[i // cols]
        cell = im.crop((x0 + 4, y0 + 4, x1 - 4, y1 - 4))        # 칸 테두리 선 몇 px 제외
        cell.resize((w, round(w * cell.height / cell.width)), Image.LANCZOS).save(P(outdir, n + '.webp'), quality=84, method=6); print(n, cell.size)

# 이야기용 시트 (docs/ASSETS.md의 프롬프트로 받은 뒤 이 이름으로 assets/sheets에 넣으면 잘림)
panels('sheet7_prologue.png', ['p1', 'p2', 'p3', 'p4'], 'assets/story')
panels('sheet9_endings.png', ['end_knight', 'end_gambler', 'end_forger', 'end_plague'], 'assets/story')
if os.path.exists(P('assets/sheets/sheet8_busts.png')):
    grid('sheet8_busts.png', ['hero', 'gambler', 'forger', 'plague', 'knight', 'garg', 'lord', 'drill'], 'assets/busts', 256, 4, 2, bottom=True)
if os.path.exists(P('assets/sheets/sheet10_drill.png')):
    chars('sheet10_drill.png', ['drill'], 1, 1, 470)
