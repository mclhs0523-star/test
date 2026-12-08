# 변형_4회차 그림 (r4_01~r4_24, 14·16번 없음). 사용법: MOCK_FIGS=그림폴더 python figs.py [r4_01 ...]
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figkit import *

def cyl(ax, x0, w, H, yp, weight=None, dots=16, seed=1, lab=None):
    ax.plot([x0, x0, x0 + w, x0 + w], [H, 0, 0, H], 'k', lw=1.6)
    ax.add_patch(Rectangle((x0 + 0.03, yp), w - 0.06, 0.16, fc='0.55', ec='k', lw=0.8))
    if weight: ax.add_patch(Rectangle((x0 + w / 2 - 0.3, yp + 0.16), 0.6, 0.4, fc='0.8', ec='k', lw=0.8)); T(ax, x0 + w / 2, yp + 0.36, weight, fontsize=7.5)
    gasdots(ax, x0, 0, w, yp, n=dots, seed=seed)
    if lab: T(ax, x0 + w / 2, yp / 2, lab, fontsize=9, bbox=WB)

# 1. 따뜻한 물 속 페트병
def r4_01():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(3.6, 1.8), gridspec_kw={'width_ratios': [1, 1.5]})
    for a in (a1, a2): a.set_axis_off(); a.set_aspect('equal')
    def bottle(ax, x0, y0, crumple):
        w, h = 0.7, 1.3
        xs = [x0, x0, x0 + 0.2, x0 + 0.2, x0 + w - 0.2, x0 + w - 0.2, x0 + w, x0 + w]
        ys = [y0, y0 + h, y0 + h + 0.2, y0 + h + 0.32, y0 + h + 0.32, y0 + h + 0.2, y0 + h, y0]
        if crumple:
            left = [(x0, y0), (x0 + 0.12, y0 + 0.35), (x0 - 0.02, y0 + 0.65), (x0 + 0.15, y0 + 1.0), (x0, y0 + h)]
            right = [(x0 + w, y0 + h), (x0 + w - 0.14, y0 + 0.95), (x0 + w + 0.02, y0 + 0.6), (x0 + w - 0.12, y0 + 0.3), (x0 + w, y0)]
            poly = left + [(x0 + 0.2, y0 + h + 0.2), (x0 + 0.2, y0 + h + 0.32), (x0 + w - 0.2, y0 + h + 0.32), (x0 + w - 0.2, y0 + h + 0.2)] + right
        else:
            poly = list(zip(xs, ys))
        ax.add_patch(Polygon(poly, fc='#eef4fa', ec='k', lw=0.9))
        ax.add_patch(Rectangle((x0 + 0.18, y0 + h + 0.32), w - 0.36, 0.14, fc='0.35', ec='k', lw=0.7))
    bottle(a1, 0.2, 0.2, True); T(a1, 0.55, -0.15, '마개를 닫은 병', fontsize=7.5)
    a1.set_xlim(-0.1, 1.2); a1.set_ylim(-0.35, 2.1)
    ax = a2
    ax.plot([0, 0, 1.9, 1.9], [1.6, 0, 0, 1.6], 'k', lw=1.4)
    ax.add_patch(Rectangle((0.02, 0.02), 1.86, 1.35, fc='#f3d9cc', ec='none'))
    bottle(ax, 0.6, 0.12, False)
    T(ax, 0.95, -0.15, '따뜻한 물', fontsize=7.5)
    ax.set_xlim(-0.1, 2.0); ax.set_ylim(-0.35, 2.1)
    save(fig, 'r4_01')

# 2. 단열 팽창 (가)→(나)
def r4_02():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(3.0, 1.7))
    for a, yp, lab, seed in ((a1, 0.8, '(가)', 2), (a2, 1.4, '(나)', 4)):
        a.set_axis_off(); a.set_aspect('equal')
        a.add_patch(Rectangle((0.12, -0.12), 1.56, 0.12, fc='white', ec='k', hatch='////', lw=0.5))
        for x in (0.12, 1.56): a.add_patch(Rectangle((x, 0), 0.12, 2.0, fc='white', ec='k', hatch='////', lw=0.5))
        cyl(a, 0.24, 1.32, 2.0, yp, dots=14, seed=seed)
        T(a, 0.9, -0.45, lab, fontsize=10)
        a.set_xlim(0, 1.8); a.set_ylim(-0.6, 2.1)
    T(a1, 2.05, 1.0, '→', fontsize=14)
    T(a2, 0.9, 2.2, '단열', fontsize=7.5) if False else None
    save(fig, 'r4_02')

def r4_03(): engine('r4_03', '고열원', '저열원', '5Q', 'Q_{\\rm L}', '2Q')
def r4_04(): engine('r4_04', '온도 ' + M('T_1') + '인 열원', '온도 ' + M('T_2') + '인 열원', '7Q', '4Q', 'W')

# 5. 등압 냉각
def r4_05():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(3.2, 1.9))
    for a in (a1, a2): a.set_axis_off(); a.set_aspect('equal')
    cyl(a1, 0.2, 1.4, 2.0, 1.25, weight='추', seed=3)
    T(a1, 0.9, 0.62, M('T, V'), fontsize=9, bbox=WB); T(a1, 0.9, -0.4, '(가)', fontsize=10)
    a1.set_xlim(0, 1.8); a1.set_ylim(-0.6, 2.1)
    a2.add_patch(Rectangle((0.0, -0.3), 1.8, 0.28, fc='#d8e4f0', ec='k', lw=0.8)); T(a2, 0.9, -0.16, '차가운 물체', fontsize=6.5)
    cyl(a2, 0.2, 1.4, 2.0, 0.75, weight='추', seed=5)
    T(a2, 0.9, 0.38, M('\\frac{3}{5}V'), fontsize=9, bbox=WB); T(a2, 0.9, -0.6, '(나)', fontsize=10)
    a2.set_xlim(0, 1.8); a2.set_ylim(-0.75, 2.1)
    save(fig, 'r4_05')

# 6. 다가오는 음원, 정지한 S
def r4_06():
    fig, ax = new(3.2, 1.25)
    ax.plot([-0.3, 4.3], [0, 0], 'k', lw=1.2)
    speaker(ax, 0.6, 0.55, s=0.6); T(ax, 0.55, 1.12, '음원', fontsize=8.5)
    soundarcs(ax, 0.9, 0.55, right=True, r0=0.15, dr=0.1)
    arrow(ax, 1.55, 0.95, 2.25, 0.95, ms=9); T(ax, 1.9, 1.15, M('v'), fontsize=10)
    detector(ax, 3.6, 0, 0.95, 'S'); T(ax, 3.6, -0.2, '(정지)', fontsize=7.5)
    ax.set_xlim(-0.35, 4.35); ax.set_ylim(-0.35, 1.3); save(fig, 'r4_06')

def ab_scene(name, mid):
    fig, ax = new(3.4, 1.3)
    ax.plot([-0.4, 4.6], [0, 0], 'k', lw=1.2)
    detector(ax, 0.1, 0, 0.95, 'A'); detector(ax, 4.0, 0, 0.95, 'B')
    speaker(ax, 1.95, 0.5, s=0.55); T(ax, 1.9, 1.05, mid, fontsize=8.5)
    arrow(ax, 2.4, 0.5, 3.1, 0.5, ms=9); T(ax, 2.75, 0.7, M('v'), fontsize=10)
    ax.set_xlim(-0.45, 4.65); ax.set_ylim(-0.1, 1.3); save(fig, name)

def r4_07(): ab_scene('r4_07', '음원')
# 18. 관찰자 A(u) → 음원 S(v) → 벽
def r4_18():
    fig, ax = new(3.6, 1.3)
    ax.plot([-0.4, 4.5], [0, 0], 'k', lw=1.2)
    detector(ax, 0.1, 0, 0.95, 'A'); arrow(ax, 0.35, 0.55, 0.95, 0.55, ms=8, lw=0.9); T(ax, 0.65, 0.75, M('u'), fontsize=10)
    speaker(ax, 1.95, 0.5, s=0.55); T(ax, 1.9, 1.05, 'S', fontsize=9)
    arrow(ax, 2.4, 0.5, 3.1, 0.5, ms=9); T(ax, 2.75, 0.7, M('v'), fontsize=10)
    ax.add_patch(Rectangle((4.0, 0), 0.2, 1.2, fc='white', ec='k', hatch='////', lw=0.7)); T(ax, 3.85, 1.05, '벽', fontsize=8.5, ha='right')
    ax.set_xlim(-0.45, 4.55); ax.set_ylim(-0.1, 1.3); save(fig, 'r4_18')
# 8. 원점을 지나는 직선
def r4_08():
    fig, ax = new(2.3, 2.1, eq=False)
    axes(ax, 3.7, 3.3, '부피', '압력')
    u = 0.85; A = (u, u); B = (3 * u, 3 * u)
    dashed(ax, [0, u], [0, u], c='0.5')
    seg(ax, *A, *B, frac=0.55)
    dot(ax, *A, 'A', 0.15, -0.15, fontsize=9); dot(ax, *B, 'B', 0.15, -0.12, fontsize=9)
    dashed(ax, [u, u], [0, u], c='0.6', lw=0.5); dashed(ax, [3 * u, 3 * u], [0, 3 * u], c='0.6', lw=0.5)
    dashed(ax, [0, u], [u, u], c='0.6', lw=0.5); dashed(ax, [0, 3 * u], [3 * u, 3 * u], c='0.6', lw=0.5)
    lab_x(ax, u, 'V', fs=9); lab_x(ax, 3 * u, '3V', fs=9); lab_y(ax, u, 'P', fs=9); lab_y(ax, 3 * u, '3P', fs=9)
    ax.set_xlim(-0.5, 3.8); ax.set_ylim(-0.45, 3.35); save(fig, 'r4_08')

def r4_09(): standing('r4_09', 6, 'zero')

# 10. 관 A(열림), B(한쪽 닫힘)
def r4_10():
    fig, ax = new(3.2, 1.6)
    L = 3.0
    tube_h(ax, 0, 1.2, L, 0.5); T(ax, -0.25, 1.2, 'A', fontsize=10, ha='right')
    tube_h(ax, 0, 0.0, L, 0.5, closed_right=True); T(ax, -0.25, 0.0, 'B', fontsize=10, ha='right')
    dim(ax, 0, 1.62, L, 1.62, M('L'), off=(0, 0.17)); dim(ax, 0, -0.42, L, -0.42, M('L'), off=(0, -0.2))
    T(ax, L + 0.12, 0.0, '닫힘', fontsize=7.5, ha='left')
    ax.set_xlim(-0.55, 3.7); ax.set_ylim(-0.8, 1.95); save(fig, 'r4_10')

def r4_11(): pv_fig('r4_11', lambda ax: iso_v_adiab(ax, 122.208, 95, 45, V1=1.1, top=2.7), xmax=2.8, w=2.3)

# 12. 부피–절대 온도: A(T0,V0)→B(2T0,V0)→C(6T0,3V0)→D(3T0,3V0)→A, B→C·D→A 연장선은 원점
def r4_12():
    fig, ax = new(2.5, 2.2, eq=False)
    sx, sy = 0.58, 0.85
    axes(ax, 4.0, 3.2, '', '부피'); T(ax, 4.05, 0, '절대 온도', fontsize=9, ha='left')
    A, B, C, D = (1 * sx, 1 * sy), (2 * sx, 1 * sy), (6 * sx, 3 * sy), (3 * sx, 3 * sy)
    dashed(ax, [0, B[0]], [0, B[1]], c='0.5'); dashed(ax, [0, A[0]], [0, A[1]], c='0.5')
    seg(ax, *A, *B, frac=0.6); seg(ax, *B, *C, frac=0.55); seg(ax, *C, *D, frac=0.55); seg(ax, *D, *A, frac=0.55)
    pts(ax, dict(A=(*A, -0.17, 0.08), B=(*B, 0.15, -0.13), C=(*C, 0.15, 0.1), D=(*D, -0.05, 0.17)))
    for x, l in ((1, 'T_0'), (2, '2T_0'), (3, '3T_0'), (6, '6T_0')):
        dashed(ax, [x * sx] * 2, [0, (1 if x <= 2 else 3) * sy], c='0.7', lw=0.5); lab_x(ax, x * sx, l, fs=7.5)
    dashed(ax, [0, A[0]], [sy, sy], c='0.7', lw=0.5); dashed(ax, [0, D[0]], [3 * sy, 3 * sy], c='0.7', lw=0.5)
    lab_y(ax, sy, 'V_0'); lab_y(ax, 3 * sy, '3V_0')
    ax.set_xlim(-0.55, 5.0); ax.set_ylim(-0.45, 3.25); save(fig, 'r4_12')
def r4_13(): pv_fig('r4_13', lambda ax: two_iso(ax, math.e, 5 / 7, V1=0.75, Th=2.55, roman=False, labels='ABCD'))
def r4_15(): pv_fig('r4_15', lambda ax: carnot(ax, VA=0.5, PA=2.8, VB=1.3, ratio=5 / 8), xmax=3.3)

# 17. 닫힌 관 A ← 음원 → 열린 관 B
def r4_17():
    fig, ax = new(4.4, 1.25)
    tube_h(ax, 0, 0.4, 1.2, 0.45, closed_left=True); T(ax, 0.6, 0.85, 'A', fontsize=10)
    dim(ax, 0, -0.05, 1.2, -0.05, M('L'), off=(0, -0.18), fs=9)
    speaker(ax, 2.1, 0.4, s=0.5, right=False); T(ax, 2.0, 0.88, '음원', fontsize=8)
    arrow(ax, 2.0, 0.0, 1.45, 0.0, ms=8, lw=0.9)
    tube_h(ax, 2.6, 0.4, 2.4, 0.45); T(ax, 3.8, 0.85, 'B', fontsize=10)
    dim(ax, 2.6, -0.05, 5.0, -0.05, M('2L'), off=(0, -0.18), fs=9)
    ax.set_xlim(-0.15, 5.1); ax.set_ylim(-0.4, 1.05); save(fig, 'r4_17')

# 19. 비행기 (가) A 3v → B v, (나) C 2v → D v
def r4_19():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 1.9))
    for a, (n1, v1), (n2, v2), lab in ((a1, ('A', '3v'), ('B', 'v'), '(가)'), (a2, ('C', '2v'), ('D', 'v'), '(나)')):
        a.set_axis_off(); a.set_aspect('equal')
        for x, n, v in ((0.8, n1, v1), (3.0, n2, v2)):
            plane(a, x, 0.2, s=0.75)
            T(a, x - 0.1, -0.12, n, fontsize=8.5)
            arrow(a, x + 0.55, 0.22, x + 1.05, 0.22, ms=7, lw=0.9); T(a, x + 0.8, 0.45, M(v), fontsize=9)
        T(a, -0.25, 0.2, lab, fontsize=9.5, ha='right')
        a.set_xlim(-0.75, 4.2); a.set_ylim(-0.3, 0.6)
    save(fig, 'r4_19')

# 20. (가) 서로 다가감, (나) 지나친 뒤 멀어짐
def r4_20():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.6, 2.4))
    for ax, lab, approach in ((a1, '(가)', True), (a2, '(나)', False)):
        ax.set_axis_off(); ax.set_aspect('equal')
        ax.plot([-0.2, 5.6], [0, 0], 'k', lw=1.1)
        if approach:
            car(ax, 0.3, 0, 1.0, '경찰차', siren=True, right=True); arrow(ax, 0.6, 0.98, 1.25, 0.98, ms=8, lw=0.9)
            car(ax, 3.7, 0, 1.0, '철수', right=False); arrow(ax, 4.9, 0.98, 4.25, 0.98, ms=8, lw=0.9)
        else:
            car(ax, 0.3, 0, 1.0, '철수', right=False); arrow(ax, 1.15, 0.98, 0.5, 0.98, ms=8, lw=0.9)
            car(ax, 3.7, 0, 1.0, '경찰차', siren=True, right=True); arrow(ax, 4.0, 0.98, 4.65, 0.98, ms=8, lw=0.9)
        T(ax, -0.35, 0.4, lab, fontsize=9.5, ha='right')
        ax.set_xlim(-0.9, 5.65); ax.set_ylim(-0.1, 1.15)
    save(fig, 'r4_20')
# 21. 두 용수철 진자 + 운동 에너지–위치 그래프
def r4_21():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.5, 1.9), gridspec_kw={'width_ratios': [1, 1.3]})
    for a in (a1, a2): a.set_axis_off()
    a1.set_aspect('equal'); springs_two(a1, ['A', 'B'])
    T(a1, 1.4, -0.45, '(가)', fontsize=10); a1.set_xlim(-0.2, 3.0); a1.set_ylim(-0.65, 2.1)
    ax = a2
    arrow(ax, -2.6, 0, 2.8, 0); arrow(ax, 0, -0.15, 0, 2.6)
    x = np.linspace(-1, 1, 200); ax.plot(x, 1.8 * (1 - x ** 2), 'k', lw=1.1)
    x = np.linspace(-2, 2, 200); ax.plot(x, 0.45 * (1 - (x / 2) ** 2), 'k', lw=1.1, ls=(0, (4, 2)))
    for xv, l in ((-2, '-2d'), (-1, '-d'), (1, 'd'), (2, '2d')):
        ax.plot([xv, xv], [-0.04, 0.04], 'k', lw=0.6); T(ax, xv, -0.1, M(l), fontsize=7.5, va='top', bbox=WB)
    for yv, l in ((1.8, '4E_0'), (0.45, 'E_0')):
        ax.plot([-0.06, 0.06], [yv, yv], 'k', lw=0.6); T(ax, -0.12, yv, M(l), fontsize=7.5, ha='right', bbox=WB)
    T(ax, 0.55, 1.45, 'A', fontsize=8.5, bbox=WB); T(ax, 1.65, 0.38, 'B', fontsize=8.5, bbox=WB)
    T(ax, 2.85, 0, M('x'), fontsize=9, ha='left'); T(ax, 0.1, 2.6, '운동 에너지', fontsize=7, ha='left', va='top')
    T(ax, 0, -0.7, '(나)', fontsize=10)
    ax.set_xlim(-2.8, 3.2); ax.set_ylim(-0.95, 2.7)
    save(fig, 'r4_21')

# 22. (가) 속도–시간, (나) 알짜힘–위치
def r4_22():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.5, 1.7))
    for a in (a1, a2): a.set_axis_off()
    ax = a1; pi_ = math.pi; tmax = 0.8 * pi_
    arrow(ax, 0, 0, tmax * 1.12, 0); arrow(ax, 0, -1.45, 0, 1.6)
    t = np.linspace(0, tmax, 400); ax.plot(t, np.cos(5 * t), 'k', lw=1.1)
    for k, l in ((0.2, '0.2\\pi'), (0.4, '0.4\\pi'), (0.6, '0.6\\pi'), (0.8, '0.8\\pi')):
        ax.plot([k * pi_] * 2, [-0.05, 0.05], 'k', lw=0.6); T(ax, k * pi_, -0.1, M(l), fontsize=7, va='top', bbox=WB)
    for yv, l in ((1, '0.6'), (-1, '-0.6')):
        ax.plot([-0.03 * tmax, 0.03 * tmax], [yv, yv], 'k', lw=0.6); T(ax, -0.05 * tmax, yv, l, fontsize=7, ha='right')
        dashed(ax, [0, tmax], [yv, yv], c='0.7', lw=0.4)
    T(ax, -0.05 * tmax, -0.12, '0', fontsize=7, ha='right')
    T(ax, tmax * 1.13, 0, M('t') + '(s)', fontsize=7, ha='left'); T(ax, 0.04 * tmax, 1.62, M('v') + '(m/s)', fontsize=7, ha='left', va='top')
    T(ax, tmax / 2, -1.95, '(가)', fontsize=10); ax.set_xlim(-0.3 * tmax, tmax * 1.4); ax.set_ylim(-2.2, 1.7)
    ax = a2
    arrow(ax, -1.6, 0, 1.7, 0); arrow(ax, 0, -1.45, 0, 1.6)
    ax.plot([-1.1, 1.1], [1.1, -1.1], 'k', lw=1.2)
    for xv, l in ((-1.1, '-0.12'), (1.1, '0.12')):
        ax.plot([xv, xv], [-0.05, 0.05], 'k', lw=0.6); T(ax, xv, 0.12 if xv > 0 else -0.12, l, fontsize=7, va='bottom' if xv > 0 else 'top')
    for yv, l in ((1.1, '3'), (-1.1, '-3')):
        ax.plot([-0.05, 0.05], [yv, yv], 'k', lw=0.6); T(ax, 0.1 if yv < 0 else -0.1, yv, l, fontsize=7, ha='left' if yv < 0 else 'right')
    dashed(ax, [-1.1, -1.1], [0, 1.1], c='0.6', lw=0.5); dashed(ax, [-1.1, 0], [1.1, 1.1], c='0.6', lw=0.5)
    dashed(ax, [1.1, 1.1], [0, -1.1], c='0.6', lw=0.5); dashed(ax, [0, 1.1], [-1.1, -1.1], c='0.6', lw=0.5)
    T(ax, 1.72, 0, M('x') + '(m)', fontsize=7, ha='left'); T(ax, 0.08, 1.62, M('F') + '(N)', fontsize=7, ha='left', va='top')
    T(ax, 0, -1.95, '(나)', fontsize=10); ax.set_xlim(-1.8, 2.3); ax.set_ylim(-2.2, 1.7)
    save(fig, 'r4_22')

# 23. 공명관
def r4_23():
    fig, ax = new(2.2, 2.4)
    x0, w, H = 0.6, 0.5, 2.6
    ax.plot([x0, x0], [0, H], 'k', lw=1.5); ax.plot([x0 + w, x0 + w], [0, H], 'k', lw=1.5); ax.plot([x0, x0 + w], [0, 0], 'k', lw=1.5)
    yw = 1.5
    ax.add_patch(Rectangle((x0 + 0.02, 0.02), w - 0.04, yw - 0.02, fc='#cfe0f0', ec='none')); ax.plot([x0, x0 + w], [yw, yw], 'k', lw=0.8)
    T(ax, x0 + w / 2, 0.6, '물', fontsize=8)
    # 소리굽쇠
    fx = x0 + w / 2
    ax.plot([fx - 0.12, fx - 0.12, fx + 0.12, fx + 0.12], [H + 0.65, H + 0.15, H + 0.15, H + 0.65], 'k', lw=1.6)
    ax.plot([fx, fx], [H + 0.15, H - 0.05 + 0.15 - 0.2], 'k', lw=1.6)
    T(ax, fx + 0.3, H + 0.45, '소리굽쇠\n425 Hz', fontsize=7, ha='left')
    arrow(ax, x0 + w + 0.25, yw + 0.3, x0 + w + 0.25, yw - 0.4, ms=8, lw=0.9); T(ax, x0 + w + 0.35, yw - 0.05, '수면을\n내림', fontsize=7, ha='left')
    dim(ax, x0 - 0.2, yw, x0 - 0.2, H, M('L'), off=(-0.15, 0), fs=9)
    ax.set_xlim(-0.05, 2.3); ax.set_ylim(-0.1, H + 0.75); save(fig, 'r4_23')

# 24. 이어 붙인 두 열기관
def r4_24():
    fig, ax = new(2.4, 2.6)
    ax.add_patch(Rectangle((0, 3.6), 2.0, 0.5, fc='#f1d9d4', ec='k', lw=0.9)); T(ax, 1.0, 3.85, '고열원', fontsize=9)
    ax.add_patch(Rectangle((0, -0.05), 2.0, 0.5, fc='#d8e4f0', ec='k', lw=0.9)); T(ax, 1.0, 0.2, '저열원', fontsize=9)
    for y, n in ((2.75, 'A'), (1.3, 'B')):
        ax.add_patch(Circle((1.0, y), 0.36, fc='white', ec='k', lw=1.0)); T(ax, 1.0, y, n, fontsize=10)
    arrow(ax, 1.0, 3.6, 1.0, 3.12, ms=9, lw=1.3); T(ax, 1.15, 3.36, M('Q'), fontsize=10, ha='left')
    arrow(ax, 1.0, 2.38, 1.0, 1.67, ms=9, lw=1.3)
    arrow(ax, 1.0, 0.93, 1.0, 0.47, ms=9, lw=1.3)
    for y, l in ((2.75, 'W_{\\rm A}'), (1.3, 'W_{\\rm B}')):
        arrow(ax, 1.37, y, 2.05, y, ms=9, lw=1.3); T(ax, 2.15, y, M(l), fontsize=10, ha='left')
    ax.set_xlim(-0.1, 2.75); ax.set_ylim(-0.15, 4.2); save(fig, 'r4_24')

ALL = [r4_01, r4_02, r4_03, r4_04, r4_05, r4_06, r4_07, r4_08, r4_09, r4_10, r4_11, r4_12,
       r4_13, r4_15, r4_17, r4_18, r4_19, r4_20, r4_21, r4_22, r4_23, r4_24]
if __name__ == '__main__':
    run(ALL, sys.argv[1:])
