# 캐릭터 시트에서 흰 배경을 지우고 캐릭터별로 잘라내는 스크립트. 사용: python3 tools/cut_sheet.py 시트.png 출력폴더 hero,guard,rogue,seer,golem,knight,lord (pip install numpy scipy pillow)
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src, outdir = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H, W, _ = im.shape
mn, mx = im.min(2), im.max(2)
cand = (mn > 200) & (mx - mn < 28)                     # near-white, low saturation
lab, n = nd.label(cand)
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
bg = np.isin(lab, list(border))
# enclosed pure-white pockets
pure = cand & ~bg & (mn >= 243) & (mx - mn < 10)
pl, pn = nd.label(pure)
if pn:
    sizes = nd.sum(np.ones_like(pl), pl, range(1, pn + 1))
    bg |= np.isin(pl, [i + 1 for i, s in enumerate(sizes) if s > 2000])
fg = ~bg
fg = nd.binary_opening(fg, iterations=1)
# drop tiny specks
fl, fn = nd.label(fg); fs = nd.sum(np.ones_like(fl), fl, range(1, fn + 1))
fg = np.isin(fl, [i + 1 for i, s in enumerate(fs) if s > 80])
# alpha: solid fg, soft edge band un-blended from white
dist = nd.distance_transform_edt(~fg)
band = (~fg) & (dist <= 3)
a = np.zeros((H, W), np.float32); a[fg] = 1
ab = np.clip((250 - mn) / 70.0, 0, 1)
a[band] = ab[band] * np.clip(1 - (dist[band] - 1) / 3, 0, 1)
rgb = im.copy()
m = band & (a > 0.02)
rgb[m] = np.clip((im[m] - (1 - a[m, None]) * 255) / a[m, None], 0, 255)
rgba = np.dstack([rgb, a * 255]).astype(np.uint8)
# group parts: plain connectivity, then attach small parts to nearest big one
grp, gn = nd.label(fg, structure=np.ones((3,3)))
areas = nd.sum(fg, grp, range(1, gn + 1))
cms = nd.center_of_mass(fg, grp, range(1, gn + 1))
big = [i + 1 for i in range(gn) if areas[i] > 15000]
sl = nd.find_objects(grp)
def bdist(b, cy, cx):
    y, x = sl[b-1]
    return max(y.start - cy, 0, cy - y.stop) ** 2 + max(x.start - cx, 0, cx - x.stop) ** 2
for i in range(gn):
    if i + 1 in big: continue
    cy, cx = cms[i]
    j = min(big, key=lambda b: bdist(b, cy, cx))
    grp[grp == i + 1] = j if bdist(j, cy, cx) < 90 ** 2 else 0
objs = []
for gi in big:
    ys, xs = np.nonzero((grp == gi) & (a > 0))
    objs.append((ys.min(), ys.max() + 1, xs.min(), xs.max() + 1, gi))
objs.sort(key=lambda o: (round(((o[0]+o[1])/2) / (H/2) - .5), (o[2]+o[3])/2))
names = sys.argv[3].split(',')
print(len(objs), 'objects')
for nm, (y0, y1, x0, x1, gi) in zip(names, objs):
    crop = rgba[y0:y1, x0:x1].copy()
    crop[..., 3] = np.where(grp[y0:y1, x0:x1] == gi, crop[..., 3], 0)
    Image.fromarray(crop).save(f'{outdir}/{nm}.png')
    print(nm, 'x', x0, x1, 'y', y0, y1, 'size', x1 - x0, y1 - y0)
