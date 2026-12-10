# 변형_6회차 그림 (r6_02~r6_24, 1번 없음). 사용법: MOCK_FIGS=그림폴더 python figs.py [r6_02 ...]
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figkit import *

def cyl(ax, x0, w, H, yp, weights=1, dots=16, seed=1):
    ax.plot([x0, x0, x0 + w, x0 + w], [H, 0, 0, H], 'k', lw=1.6)
    ax.add_patch(Rectangle((x0 + 0.03, yp), w - 0.06, 0.16, fc='0.55', ec='k', lw=0.8))
    for i in range(weights):
        y = yp + 0.16 + 0.34 * i
        ax.add_patch(Rectangle((x0 + w / 2 - 0.3, y), 0.6, 0.34, fc='0.82', ec='k', lw=0.8)); T(ax, x0 + w / 2, y + 0.17, '추', fontsize=7)
    gasdots(ax, x0, 0, w, yp, n=dots, seed=seed)

# 2. 같은 처음 상태에서 등온 팽창(A→B)과 단열 팽창(A→C)
def r6_02():
    def d(ax):
        VA, PA, V2 = 0.7, 2.8, 2.3
        v = np.linspace(VA, V2, 200); curve(ax, v, PA * VA / v, 0.45)
        curve(ax, v, PA * (VA / v) ** (5 / 3), 0.55)
        PB, PC = PA * VA / V2, PA * (VA / V2) ** (5 / 3)
        pts(ax, dict(A=(VA, PA, 0.15, 0.12), B=(V2, PB, 0.15, 0.1), C=(V2, PC, 0.15, 0.02)))
        dashed(ax, [V2, V2], [0, PB], c='0.5', lw=0.6); lab_x(ax, V2, 'V_2', fs=9)
        T(ax, 1.5, 1.6, '등온', fontsize=7); T(ax, 0.95, 0.62, '단열', fontsize=7)
    pv_fig('r6_02', d, xmax=3.3)

def r6_03(): engine('r6_03', '온도 ' + M('T_1') + '인 열원', '온도 ' + M('T_2') + '인 열원', 'Q_1', '5Q', 'W')

# 4. (가) 추 1개, T·V / (나) 추 2개, 가열, 압력 2배·온도 3/2배
def r6_04():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(3.9, 2.0))
    for a in (a1, a2): a.set_axis_off(); a.set_aspect('equal')
    cyl(a1, 0.2, 1.4, 2.0, 1.2, weights=1, seed=3)
    T(a1, 1.68, 0.6, M('T,\\ V'), fontsize=9, ha='left'); T(a1, 0.9, -0.62, '(가)', fontsize=10)
    a1.set_xlim(0, 2.4); a1.set_ylim(-0.8, 2.2)
    cyl(a2, 0.2, 1.4, 2.0, 0.9, weights=2, seed=5, dots=18)
    a2.add_patch(Rectangle((0.45, -0.34), 0.9, 0.24, fc='#f1d9d4', ec='k', lw=0.8)); T(a2, 0.9, -0.22, '가열 장치', fontsize=6)
    T(a2, 1.68, 0.45, M('\\frac{3}{2}P,\\ \\frac{6}{5}T'), fontsize=8.5, ha='left'); T(a2, 0.9, -0.62, '(나)', fontsize=10)
    a2.set_xlim(0, 2.4); a2.set_ylim(-0.8, 2.2)
    save(fig, 'r6_04')

# 5. 정지한 음원, 멀어지는 측정기 S
def r6_05():
    fig, ax = new(3.2, 1.3)
    ax.plot([-0.3, 4.4], [0, 0], 'k', lw=1.2)
    speaker(ax, 0.6, 0.55, s=0.6); T(ax, 0.55, 1.12, '음원(정지)', fontsize=8)
    soundarcs(ax, 0.9, 0.55, right=True, r0=0.15, dr=0.1)
    detector(ax, 2.9, 0, 0.95, 'S')
    arrow(ax, 3.25, 0.5, 4.0, 0.5, ms=9); T(ax, 3.62, 0.78, M('\\frac{1}{10}V'), fontsize=9)
    ax.set_xlim(-0.35, 4.45); ax.set_ylim(-0.35, 1.3); save(fig, 'r6_05')

def ab_scene(name, mid):
    fig, ax = new(3.4, 1.3)
    ax.plot([-0.4, 4.6], [0, 0], 'k', lw=1.2)
    detector(ax, 0.1, 0, 0.95, 'A'); detector(ax, 4.0, 0, 0.95, 'B')
    speaker(ax, 1.95, 0.5, s=0.55); T(ax, 1.9, 1.05, mid, fontsize=8.5)
    arrow(ax, 2.4, 0.5, 3.1, 0.5, ms=9); T(ax, 2.75, 0.7, M('v'), fontsize=10)
    ax.set_xlim(-0.45, 4.65); ax.set_ylim(-0.1, 1.3); save(fig, name)

def r6_06(): ab_scene('r6_06', '음원')
def r6_16(): ab_scene('r6_16', 'S')

# 7. 같은 길이 l 의 열린 관 A, 닫힌 관 B (기본 진동)
def r6_07():
    fig, ax = new(3.3, 1.75)
    l = 3.0
    tube_env(ax, 0, 1.25, l, 2 * l); T(ax, -0.25, 1.25, 'A', fontsize=10, ha='right')
    tube_env(ax, 0, 0.0, l, 4 * l, closed_right=True); T(ax, -0.25, 0.0, 'B', fontsize=10, ha='right')
    dim(ax, 0, 1.67, l, 1.67, M('l'), off=(0, 0.16)); dim(ax, 0, -0.42, l, -0.42, M('l'), off=(0, -0.2))
    ax.set_xlim(-0.6, 3.3); ax.set_ylim(-0.8, 1.95); save(fig, 'r6_07')

# 8. A(V,3P) → B(3V,P) 직선
def r6_08():
    fig, ax = new(2.3, 2.1, eq=False)
    axes(ax, 3.7, 3.3, '부피', '압력')
    u = 0.68; A = (u, 4 * u); B = (4 * u, u)
    seg(ax, *A, *B, frac=0.55)
    dot(ax, *A, 'A', 0.15, 0.13, fontsize=9); dot(ax, *B, 'B', 0.15, 0.12, fontsize=9)
    dashed(ax, [u, u], [0, 4 * u], c='0.6', lw=0.5); dashed(ax, [4 * u, 4 * u], [0, u], c='0.6', lw=0.5)
    dashed(ax, [0, u], [4 * u, 4 * u], c='0.6', lw=0.5); dashed(ax, [0, 4 * u], [u, u], c='0.6', lw=0.5)
    lab_x(ax, u, 'V', fs=9); lab_x(ax, 4 * u, '4V', fs=9); lab_y(ax, u, 'P', fs=9); lab_y(ax, 4 * u, '4P', fs=9)
    ax.set_xlim(-0.5, 3.8); ax.set_ylim(-0.45, 3.35); save(fig, 'r6_08')

def r6_09(): snapshots('r6_09', 3, 4, ticks=(1, 2, 3, 4, 5), xmax=5.75)

# 10. 매질 A(λ=6 cm, 0~12 cm) → 매질 B(λ=10 cm), P는 x=3 cm의 마루
def r6_10():
    fig, ax = new(4.2, 1.45, eq=False)
    sx = 0.115
    arrow(ax, 0, 0, 33.5 * sx, 0); arrow(ax, 0, -1.25, 0, 1.4)
    x = np.linspace(0, 12, 300); ax.plot(x * sx, np.cos(2 * np.pi * (x - 3) / 6), 'k', lw=1.1)
    x = np.linspace(12, 32, 400); ax.plot(x * sx, -np.cos(2 * np.pi * (x - 12) / 10), 'k', lw=1.1)
    dashed(ax, [12 * sx, 12 * sx], [-1.25, 1.3], c='0.3', lw=0.7)
    T(ax, 6 * sx, 1.3, '매질 A', fontsize=8); T(ax, 22 * sx, 1.3, '매질 B', fontsize=8)
    for k in (3, 6, 12, 17, 22, 27, 32):
        ax.plot([k * sx, k * sx], [-0.05, 0.05], 'k', lw=0.6); T(ax, k * sx, -0.1, str(k), fontsize=7, va='top', bbox=WB)
    T(ax, -0.05, -0.1, '0', fontsize=7, ha='right', va='top')
    dot(ax, 3 * sx, 1.0, 'P', 0.0, 0.22, fontsize=8.5)
    T(ax, 33.6 * sx, 0, M('x') + '(cm)', fontsize=7.5, ha='left'); T(ax, 0.06, 1.42, M('y'), fontsize=8.5, ha='left', va='top')
    arrow(ax, 13.5 * sx, -1.2, 18.0 * sx, -1.2, ms=7, lw=0.8); T(ax, 15.75 * sx, -1.42, '진행 방향', fontsize=7)
    ax.set_xlim(-0.3, 4.55); ax.set_ylim(-1.6, 1.55); save(fig, 'r6_10')

# 11. P: S1 마루(1.25)∩S2 골(1.75), R: 골∩골(1.75)
def r6_11():
    r1, r2 = 1.25, 1.75
    px = (r1 ** 2 - r2 ** 2) / 4; P = (px, math.sqrt(r1 ** 2 - (px + 1) ** 2))
    R = (0.0, math.sqrt(1.75 ** 2 - 1.0))
    interference('r6_11', P=P, R=R)

def r6_12(): vt_rect('r6_12', VL=0.8, VH=0.8 * math.e, TL=1.25, TH=2.25)
def r6_13(): pv_fig('r6_13', lambda ax: two_iso(ax, math.e, 2 / 3, V1=0.75, Th=2.55, roman=False, labels='ABCD'))
def r6_14(): pv_fig('r6_14', lambda ax: iso_v_adiab(ax, 153.18, 120, 150, V1=1.1, top=2.7), xmax=2.8, w=2.3)

# 15. 경찰차가 달아나는 철수를 뒤따름
def r6_15():
    fig, ax = new(3.6, 1.25)
    ax.plot([-0.2, 5.2], [0, 0], 'k', lw=1.1)
    car(ax, 0.2, 0, 1.0, '경찰차', siren=True, right=True); arrow(ax, 0.5, 1.0, 1.25, 1.0, ms=8, lw=0.9)
    soundarcs(ax, 1.85, 0.35, right=True, r0=0.12, dr=0.1)
    bike(ax, 3.6); arrow(ax, 4.45, 0.55, 5.05, 0.55, ms=8, lw=0.9)
    ax.set_xlim(-0.25, 5.25); ax.set_ylim(-0.1, 1.45); save(fig, 'r6_15')

# 17. 닫힌 관 A(L), 음원 → 열린 관 B(3L/2)
def r6_17():
    fig, ax = new(4.2, 1.25)
    tube_h(ax, 0, 0.4, 1.0, 0.45, closed_left=True); T(ax, 0.5, 0.85, 'A', fontsize=10)
    dim(ax, 0, -0.05, 1.0, -0.05, M('L'), off=(0, -0.18), fs=9)
    speaker(ax, 1.55, 0.4, s=0.5, right=True); T(ax, 1.5, 0.88, '음원', fontsize=8)
    arrow(ax, 1.4, 0.0, 1.95, 0.0, ms=8, lw=0.9); T(ax, 2.05, 0.0, M('v_s'), fontsize=8.5, ha='left')
    tube_h(ax, 2.5, 0.4, 1.5, 0.45); T(ax, 3.25, 0.85, 'B', fontsize=10)
    dim(ax, 2.5, -0.05, 4.0, -0.05, M('\\frac{3}{2}L'), off=(0, -0.22), fs=9)
    ax.set_xlim(-0.15, 4.15); ax.set_ylim(-0.45, 1.05); save(fig, 'r6_17')

# 18. 비행기 (가) A 3v → B v, (나) C v → D 2v
def r6_18():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 1.9))
    for a, (n1, v1), (n2, v2), lab in ((a1, ('A', '3v'), ('B', 'v'), '(가)'), (a2, ('C', 'v'), ('D', '2v'), '(나)')):
        a.set_axis_off(); a.set_aspect('equal')
        for x, n, v in ((0.8, n1, v1), (3.0, n2, v2)):
            plane(a, x, 0.2, s=0.75)
            T(a, x - 0.1, -0.12, n, fontsize=8.5)
            arrow(a, x + 0.55, 0.22, x + 1.05, 0.22, ms=7, lw=0.9); T(a, x + 0.8, 0.45, M(v), fontsize=9)
        T(a, -0.25, 0.2, lab, fontsize=9.5, ha='right')
        a.set_xlim(-0.75, 4.2); a.set_ylim(-0.3, 0.6)
    save(fig, 'r6_18')

def r6_19(): pv_fig('r6_19', lambda ax: v_iso_p(ax, 4.1506, VA=0.6, PA=0.55), xmax=3.1)
def r6_20():
    x = 1.4946
    pv_fig('r6_20', lambda ax: iso_p(ax, x, x ** 2.5, span=2.9), xmax=3.3, w=2.4)

def wall(ax, x, y0, h, right=False):
    ax.add_patch(Rectangle((x - (0 if right else 0.12), y0), 0.12, h, fc='white', ec='k', hatch='////', lw=0.6))

# 21. (가) 벽–k–A(m)–실–B(4m)–2k–벽 / (나) A의 속도–시간
def r6_21():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.5, 2.9), gridspec_kw={'height_ratios': [1, 1.25]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1; ax.set_aspect('equal')
    ax.plot([-0.1, 4.6], [0, 0], 'k', lw=1)
    wall(ax, 0, 0, 0.75); wall(ax, 4.5, 0, 0.75, right=True)
    spring(ax, 0, 1.2, 0.22, n=7, amp=0.08); ax.add_patch(Rectangle((1.2, 0), 0.44, 0.44, fc='0.75', ec='k', lw=0.8)); T(ax, 1.42, 0.22, 'A', fontsize=8)
    ax.plot([1.64, 2.7], [0.22, 0.22], 'k', lw=0.8); T(ax, 2.17, 0.36, '실', fontsize=7)
    ax.add_patch(Rectangle((2.7, 0), 0.5, 0.5, fc='0.75', ec='k', lw=0.8)); T(ax, 2.95, 0.25, 'B', fontsize=8)
    spring(ax, 3.2, 4.5, 0.25, n=7, amp=0.08)
    T(ax, 0.6, 0.48, M('k'), fontsize=8.5); T(ax, 3.85, 0.5, M('2k'), fontsize=8.5)
    T(ax, 1.42, 0.62, M('m'), fontsize=8.5); T(ax, 2.95, 0.68, M('4m'), fontsize=8.5)
    T(ax, 2.25, -0.32, '(가)', fontsize=10); ax.set_xlim(-0.2, 4.7); ax.set_ylim(-0.5, 0.95)
    ax = a2; tm = 2.0
    arrow(ax, 0, 0, tm * 1.12, 0); arrow(ax, 0, -1.45, 0, 1.55)
    t = np.linspace(0, tm, 400); ax.plot(t, -np.sin(2 * np.pi * t), 'k', lw=1.1)
    for k, l in ((1.0, 'T_0'), (2.0, '2T_0')):
        ax.plot([k, k], [-0.05, 0.05], 'k', lw=0.6); T(ax, k + 0.05, 0.1, M(l), fontsize=8, va='bottom', ha='left', bbox=WB)
    for yv, l in ((1, 'v_0'), (-1, '-v_0')):
        ax.plot([-0.03, 0.03], [yv, yv], 'k', lw=0.6); T(ax, -0.06, yv, M(l), fontsize=8, ha='right')
        dashed(ax, [0, tm], [yv, yv], c='0.7', lw=0.4)
    T(ax, -0.06, 0, '0', fontsize=7.5, ha='right')
    T(ax, tm * 1.13, 0, M('t'), fontsize=8.5, ha='left'); T(ax, 0.05, 1.55, '속도', fontsize=7.5, ha='left', va='top')
    T(ax, tm / 2, -1.85, '(나) A의 속도', fontsize=9.5); ax.set_xlim(-0.45, tm * 1.25); ax.set_ylim(-2.05, 1.65)
    save(fig, 'r6_21')

# 22. A: 최대 2v0·주기 T, B: 최대 v0·주기 3T/2 의 속도–시간
def r6_22():
    fig, ax = new(3.5, 1.9, eq=False)
    tm = 3.0
    arrow(ax, 0, 0, tm * 1.1, 0); arrow(ax, 0, -2.4, 0, 2.55)
    t = np.linspace(0, tm, 600)
    ax.plot(t, 2 * np.cos(2 * np.pi * t), 'k', lw=1.1)
    ax.plot(t, np.cos(2 * np.pi * t / 1.5), color='#1f5fa8', lw=1.1, ls=(0, (4, 2)))
    for k, l in ((1.0, 'T'), (1.5, '\\frac{3}{2}T'), (2.0, '2T'), (3.0, '3T')):
        ax.plot([k, k], [-0.07, 0.07], 'k', lw=0.6); T(ax, k + 0.04, -0.12, M(l), fontsize=7.5, va='top', ha='left', bbox=WB)
    for yv, l in ((2, '2v_0'), (1, 'v_0'), (-1, '-v_0'), (-2, '-2v_0')):
        ax.plot([-0.03, 0.03], [yv, yv], 'k', lw=0.6); T(ax, -0.06, yv, M(l), fontsize=7.5, ha='right')
        dashed(ax, [0, tm], [yv, yv], c='0.8', lw=0.4)
    T(ax, -0.06, 0, '0', fontsize=7.5, ha='right')
    T(ax, 0.5, 2.3, 'A', fontsize=8.5, bbox=WB); T(ax, 0.92, 0.62, 'B', fontsize=8.5, color='#1f5fa8', bbox=WB)
    T(ax, tm * 1.11, 0, M('t'), fontsize=8.5, ha='left'); T(ax, 0.05, 2.55, '속도', fontsize=7.5, ha='left', va='top')
    ax.set_xlim(-0.55, tm * 1.2); ax.set_ylim(-2.5, 2.65); save(fig, 'r6_22')

# 23. 용수철(k / 4k)에 달린 음파 발생기, P–O–Q, 오른쪽 측정기
def r6_23():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 2.5))
    for a, ks, lab in ((a1, '200\\ \\rm N/m', '(가)'), (a2, '800\\ \\rm N/m', '(나)')):
        a.set_axis_off(); a.set_aspect('equal')
        a.plot([-0.1, 4.6], [0, 0], 'k', lw=1)
        wall(a, 0, 0, 0.85)
        xo = 1.9
        spring(a, 0, xo - 0.25, 0.3, n=8, amp=0.09); T(a, 0.8, 0.6, M(ks), fontsize=8.5)
        a.add_patch(Rectangle((xo - 0.25, 0.05), 0.5, 0.5, fc='0.85', ec='k', lw=0.8)); T(a, xo, 0.78, '음파 발생기', fontsize=6.5)
        for x, n in ((xo - 0.55, 'P'), (xo, 'O'), (xo + 0.55, 'Q')):
            a.plot([x], [0], 'o', color='k', ms=3); T(a, x, -0.2, n, fontsize=8)
        detector(a, 4.1, 0, 0.8, '')
        T(a, 4.1, 1.0, '측정기', fontsize=7)
        T(a, -0.25, 0.4, lab, fontsize=9.5, ha='right')
        a.set_xlim(-0.85, 4.65); a.set_ylim(-0.4, 1.15)
    dim(a1, 1.35, -0.42, 2.45, -0.42, '20 cm', off=(0, -0.16), fs=7.5)
    a1.set_ylim(-0.75, 1.15)
    save(fig, 'r6_23')

# 24. (가) P–V 삼각형 A→B→C, (나) P–T D→E→F→G
def r6_24():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.4, 2.1), gridspec_kw={'width_ratios': [1, 1.25]})
    for a in (a1, a2): a.set_axis_off()
    u = 0.62
    ax = a1
    axes(ax, 2.6, 2.8, '', '압력'); T(ax, 2.65, 0, '부피', fontsize=9.5, ha='left')
    A, B, C = (u, u), (3 * u, 3 * u), (3 * u, u)
    dashed(ax, [0, u], [0, u], c='0.5')
    seg(ax, *A, *B, frac=0.55); seg(ax, *B, *C, frac=0.55); seg(ax, *C, *A, frac=0.55)
    pts(ax, fs=10.5, d=dict(A=(*A, -0.13, 0.13), B=(*B, -0.15, 0.1), C=(*C, 0.15, -0.12)))
    dashed(ax, [3 * u, 3 * u], [0, u], c='0.6', lw=0.5); dashed(ax, [0, 3 * u], [3 * u, 3 * u], c='0.6', lw=0.5); dashed(ax, [u, u], [0, u], c='0.6', lw=0.5)
    lab_x(ax, u, 'V_0', fs=9.5); lab_x(ax, 3 * u, '3V_0', fs=9.5); lab_y(ax, u, 'P_0', fs=9.5); lab_y(ax, 3 * u, '3P_0', fs=9.5)
    T(ax, 1.4, -0.75, '(가)', fontsize=10); ax.set_xlim(-0.55, 3.2); ax.set_ylim(-0.9, 2.85)
    ax = a2; s = 0.3
    axes(ax, 3.1, 2.8, '', '압력'); T(ax, 3.15, 0, '절대 온도', fontsize=9.5, ha='left')
    D, E, F_, G = (s, u), (3 * s, 3 * u), (9 * s, 3 * u), (3 * s, u)
    dashed(ax, [0, s], [0, u], c='0.5'); dashed(ax, [0, 3 * s], [0, u], c='0.5')
    seg(ax, *D, *E, frac=0.55); seg(ax, *E, *F_, frac=0.55); seg(ax, *F_, *G, frac=0.55); seg(ax, *G, *D, frac=0.6)
    pts(ax, fs=10.5, d=dict(D=(*D, -0.1, 0.16), E=(*E, -0.13, 0.12), F=(*F_, 0.13, 0.12), G=(*G, 0.1, -0.15)))
    dashed(ax, [9 * s, 9 * s], [0, 3 * u], c='0.6', lw=0.5); dashed(ax, [3 * s, 3 * s], [0, u], c='0.6', lw=0.5); dashed(ax, [0, 3 * s], [3 * u, 3 * u], c='0.6', lw=0.5)
    lab_x(ax, s, 'T_0', fs=9.5); lab_x(ax, 3 * s, '3T_0', fs=9.5); lab_x(ax, 9 * s, '9T_0', fs=9.5)
    lab_y(ax, u, 'P_0', fs=9.5); lab_y(ax, 3 * u, '3P_0', fs=9.5)
    T(ax, 1.5, -0.75, '(나)', fontsize=10); ax.set_xlim(-0.55, 4.25); ax.set_ylim(-0.9, 2.85)
    save(fig, 'r6_24')

ALL = [r6_02, r6_03, r6_04, r6_05, r6_06, r6_07, r6_08, r6_09, r6_10, r6_11, r6_12, r6_13, r6_14, r6_15,
       r6_16, r6_17, r6_18, r6_19, r6_20, r6_21, r6_22, r6_23, r6_24]
if __name__ == '__main__':
    run(ALL, sys.argv[1:])
