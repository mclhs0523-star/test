# 변형_5회차 그림 (r5_01~r5_24, 3·16번 없음). 사용법: MOCK_FIGS=그림폴더 python figs.py [r5_01 ...]
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figkit import *

def r5_01(): engine('r5_01', '고열원', '저열원', 'Q_{\\rm H}', '7Q', 'W')
def r5_02(): pv_fig('r5_02', lambda ax: carnot(ax, VA=0.55, PA=2.8, VB=1.1, ratio=0.5), xmax=3.4)

# 4. 절대 온도–부피 (A→B 등온 압축, B→C 부피 일정, C→A 단열)
def r5_04():
    fig, ax = new(2.4, 2.1, eq=False)
    axes(ax, 3.4, 3.1, '부피', '절대 온도')
    VB, VA = 1.0, 2.6; TA = 1.1; TC = TA * (VA / VB) ** (2 / 3)
    seg(ax, VA, TA, VB, TA, frac=0.5)
    seg(ax, VB, TA, VB, TC, frac=0.55)
    v = np.linspace(VB, VA, 200); curve(ax, v, TC * (VB / v) ** (2 / 3), 0.45)
    pts(ax, dict(A=(VA, TA, 0.17, -0.12), B=(VB, TA, -0.15, -0.14), C=(VB, TC, -0.15, 0.12)))
    dashed(ax, [VB, VB], [0, TA], c='0.5'); dashed(ax, [VA, VA], [0, TA], c='0.5')
    ax.set_xlim(-0.35, 3.5); ax.set_ylim(-0.4, 3.15); save(fig, 'r5_04')

# 5. (가) P–V: A→B 단열 압축, B→C 부피 일정 / (나) 단열 실린더 + 모래
def r5_05():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.3, 1.9), gridspec_kw={'width_ratios': [1.15, 1]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1
    axes(ax, 3.3, 3.0, '부피', '압력')
    VA, VB, PA = 2.6, 1.15, 0.55; PB = PA * (VA / VB) ** (5 / 3); PC = 1.0
    v = np.linspace(VA, VB, 200); curve(ax, v, PA * (VA / v) ** (5 / 3), 0.5)
    seg(ax, VB, PB, VB, PC, frac=0.55)
    pts(ax, dict(A=(VA, PA, 0.15, 0.12), B=(VB, PB, 0.15, 0.1), C=(VB, PC, -0.17, -0.05)))
    T(ax, 1.6, -0.62, '(가)', fontsize=10); ax.set_xlim(-0.35, 3.4); ax.set_ylim(-0.8, 3.0)
    ax = a2; ax.set_aspect('equal')
    x0, w, H = 0.3, 1.6, 2.0
    for x in (x0 - 0.14, x0 + w): ax.add_patch(Rectangle((x, 0), 0.14, H, fc='white', ec='k', hatch='////', lw=0.5))
    ax.add_patch(Rectangle((x0 - 0.14, -0.14), w + 0.28, 0.14, fc='white', ec='k', hatch='////', lw=0.5))
    ax.plot([x0, x0, x0 + w, x0 + w], [H, 0, 0, H], 'k', lw=1.4)
    yp = 1.05
    ax.add_patch(Rectangle((x0 + 0.03, yp), w - 0.06, 0.16, fc='0.55', ec='k', lw=0.8))
    ax.add_patch(Polygon([[x0 + 0.25, yp + 0.16], [x0 + w / 2, yp + 0.62], [x0 + w - 0.25, yp + 0.16]], fc='#d9c38c', ec='k', lw=0.7))
    T(ax, x0 + w / 2, yp + 0.3, '모래', fontsize=7.5)
    gasdots(ax, x0, 0, w, yp, n=16, seed=3)
    arrow(ax, x0 + w + 0.4, yp + 0.55, x0 + w + 0.4, yp - 0.05, ms=8, lw=0.9)
    T(ax, x0 + w / 2, H + 0.15, '단열된 실린더', fontsize=7)
    T(ax, x0 + w / 2, -0.62, '(나)', fontsize=10); ax.set_xlim(0, 2.6); ax.set_ylim(-0.8, 2.35)
    save(fig, 'r5_05')

def r5_06(): meet_waves('r5_06', 8, 4, [-12, -8, -4, 4, 8, 12], [2, 4, 6, 8])

# 7. 같은 길이의 열린 관 A, 닫힌 관 B (기본 진동)
def r5_07():
    fig, ax = new(3.3, 1.75)
    l = 3.0
    tube_env(ax, 0, 1.25, l, 2 * l); T(ax, -0.25, 1.25, 'A', fontsize=10, ha='right')
    tube_env(ax, 0, 0.0, l, 4 * l, closed_right=True); T(ax, -0.25, 0.0, 'B', fontsize=10, ha='right')
    dim(ax, 0, 1.67, l, 1.67, M('l'), off=(0, 0.16)); dim(ax, 0, -0.42, l, -0.42, M('l'), off=(0, -0.2))
    ax.set_xlim(-0.6, 3.3); ax.set_ylim(-0.8, 1.95); save(fig, 'r5_07')

def r5_08():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.4, 1.6))
    for a in (a1, a2): a.set_axis_off()
    yt_panel(a1, 2, 3, 6, [1, 2, 3, 4, 5, 6], '변위(cm)', '(가) A'); a1.set_xlim(-0.9, 7.9); a1.set_ylim(-3.7, 2.9)
    yt_panel(a2, 1, 2, 6, [1, 2, 3, 4, 5, 6], '변위(cm)', '(나) B'); a2.set_xlim(-0.9, 7.9); a2.set_ylim(-3.7, 2.9)
    save(fig, 'r5_08')

def r5_09(): snapshots('r5_09', 4, 3, ticks=(1, 2, 3, 4), xmax=4.75)

# 10. 매질 A(λ=10 cm) → 매질 B(λ=4 cm), P는 x=5 cm의 마루
def r5_10():
    fig, ax = new(4.2, 1.45, eq=False)
    sx = 0.13
    arrow(ax, 0, 0, 30.5 * sx, 0); arrow(ax, 0, -1.25, 0, 1.4)
    x = np.linspace(0, 20, 400); ax.plot(x * sx, np.cos(2 * np.pi * (x - 5) / 10), 'k', lw=1.1)
    x = np.linspace(20, 28, 300); ax.plot(x * sx, -np.cos(2 * np.pi * (x - 20) / 4), 'k', lw=1.1)
    dashed(ax, [20 * sx, 20 * sx], [-1.25, 1.3], c='0.3', lw=0.7)
    T(ax, 10 * sx, 1.3, '매질 A', fontsize=8); T(ax, 24 * sx, 1.3, '매질 B', fontsize=8)
    for k in (5, 10, 15, 20, 24, 28):
        ax.plot([k * sx, k * sx], [-0.05, 0.05], 'k', lw=0.6); T(ax, k * sx, -0.1, str(k), fontsize=7, va='top', bbox=WB)
    T(ax, -0.05, -0.1, '0', fontsize=7, ha='right', va='top')
    dot(ax, 5 * sx, 1.0, 'P', 0.0, 0.22, fontsize=8.5)
    T(ax, 30.6 * sx, 0, M('x') + '(cm)', fontsize=7.5, ha='left'); T(ax, 0.06, 1.42, M('y'), fontsize=8.5, ha='left', va='top')
    arrow(ax, 11.5 * sx, -1.2, 15.5 * sx, -1.2, ms=7, lw=0.8); T(ax, 13.5 * sx, -1.42, '진행 방향', fontsize=7)
    ax.set_xlim(-0.3, 4.55); ax.set_ylim(-1.6, 1.55); save(fig, 'r5_10')

def r5_11():
    P = (-0.875, math.sqrt(1.25 ** 2 - 0.125 ** 2)); Q = (0.0, -math.sqrt(1.75 ** 2 - 1.0))
    interference('r5_11', P=P, Q=Q)

def r5_12(): pv_fig('r5_12', lambda ax: otto(ax, 5 / 8, 4, PB=2.9), xmax=2.8, w=2.3)
# 13. 부피–절대 온도: A(T0,V0) → B(3T0,3V0) → C(T0,3V0) → A
def r5_13():
    fig, ax = new(2.4, 2.2, eq=False)
    axes(ax, 3.4, 3.3, '', '부피'); T(ax, 3.45, 0, '절대 온도', fontsize=9, ha='left')
    u = 0.9; A = (u, u); B = (3 * u, 3 * u); C = (u, 3 * u)
    dashed(ax, [0, u], [0, u], c='0.5')
    seg(ax, *A, *B, frac=0.55); seg(ax, *B, *C, frac=0.55); seg(ax, *C, *A, frac=0.55)
    pts(ax, dict(A=(*A, 0.17, -0.12), B=(*B, 0.15, 0.12), C=(*C, -0.17, 0.1)))
    dashed(ax, [3 * u, 3 * u], [0, 3 * u], c='0.6', lw=0.5); dashed(ax, [0, u], [u, u], c='0.6', lw=0.5)
    lab_x(ax, u, 'T_0'); lab_x(ax, 3 * u, '3T_0'); lab_y(ax, u, 'V_0'); lab_y(ax, 3 * u, '3V_0')
    ax.set_xlim(-0.55, 4.4); ax.set_ylim(-0.45, 3.35); save(fig, 'r5_13')

def r5_14(): pv_fig('r5_14', lambda ax: two_iso(ax, math.e, 2 / 3, V1=0.75, Th=2.6, roman=True))
def r5_15(): standing('r5_15', 3, 'zero')

# 17. 닫힌 관 A, 음원 → 열린 관 B(3L)
def r5_17():
    fig, ax = new(4.6, 1.25)
    tube_h(ax, 0, 0.4, 1.0, 0.45, closed_left=True); T(ax, 0.5, 0.85, 'A', fontsize=10)
    dim(ax, 0, -0.05, 1.0, -0.05, M('L'), off=(0, -0.18), fs=9)
    speaker(ax, 1.55, 0.4, s=0.5, right=True); T(ax, 1.5, 0.88, '음원', fontsize=8)
    arrow(ax, 1.4, 0.0, 1.95, 0.0, ms=8, lw=0.9)
    tube_h(ax, 2.4, 0.4, 3.0, 0.45); T(ax, 3.9, 0.85, 'B', fontsize=10)
    dim(ax, 2.4, -0.05, 5.4, -0.05, M('3L'), off=(0, -0.18), fs=9)
    ax.set_xlim(-0.15, 5.5); ax.set_ylim(-0.4, 1.05); save(fig, 'r5_17')

def r5_18(): pv_fig('r5_18', lambda ax: iso_p(ax, 1.3624, 2.1665, span=2.9), xmax=3.3, w=2.4)

def r5_19():
    def d(ax):
        v_iso_p(ax, 3.4807, VA=0.75, PA=0.7)
        dashed(ax, [0.75, 0.75], [0, 0.7], c='0.6', lw=0.5)
    pv_fig('r5_19', d, xmax=3.2)

# 20. 고정 칸막이(열 전달)로 나뉜 A(부피 일정) | B(자유 단열 피스톤, 압력 일정)
def r5_20():
    fig, ax = new(3.4, 1.55)
    h = 1.2
    ax.add_patch(Rectangle((-0.15, -0.15), 3.55, 0.15, fc='white', ec='k', hatch='////', lw=0.6))
    ax.add_patch(Rectangle((-0.15, h), 3.55, 0.15, fc='white', ec='k', hatch='////', lw=0.6))
    ax.add_patch(Rectangle((-0.15, 0), 0.15, h, fc='white', ec='k', hatch='////', lw=0.6))
    ax.plot([0, 3.4], [0, 0], 'k', lw=1.2); ax.plot([0, 3.4], [h, h], 'k', lw=1.2); ax.plot([0, 0], [0, h], 'k', lw=1.2)
    ax.add_patch(Rectangle((1.5, 0), 0.08, h, fc='k', ec='k'))
    xp = 2.75; ax.add_patch(Rectangle((xp, 0.0), 0.18, h, fc='0.6', ec='k', lw=0.8))
    gasdots(ax, 0, 0, 1.5, h, n=12, seed=2); gasdots(ax, 1.58, 0, xp - 1.58, h, n=16, seed=7)
    T(ax, 0.75, 0.6, 'A', fontsize=11, bbox=WB); T(ax, 2.15, 0.6, 'B', fontsize=11, bbox=WB)
    T(ax, 1.54, -0.42, '고정된 칸막이(열 전달)', fontsize=6.8)
    T(ax, xp + 0.09, h + 0.45, '단열 피스톤', fontsize=7); arrow(ax, xp + 0.09, h + 0.33, xp + 0.09, h + 0.05, ms=6, lw=0.7)
    T(ax, 3.45, 0.6, '대기', fontsize=7.5, ha='left')
    ax.set_xlim(-0.3, 3.95); ax.set_ylim(-0.6, 1.85); save(fig, 'r5_20')
# 21. 용수철 진자 + 속도–위치 타원
def r5_21():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.5, 1.8), gridspec_kw={'width_ratios': [1, 1.25]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1; ax.set_aspect('equal')
    springs_two(ax, [''])
    T(ax, 1.5, 0.62, '0.5 kg', fontsize=8)
    T(ax, 1.4, -0.45, '(가)', fontsize=10); ax.set_xlim(-0.2, 3.0); ax.set_ylim(-0.65, 1.05)
    ax = a2
    arrow(ax, -1.7, 0, 1.9, 0); arrow(ax, 0, -1.55, 0, 1.7)
    th = np.linspace(0, 2 * np.pi, 400); ax.plot(1.2 * np.cos(th), 1.1 * np.sin(th), 'k', lw=1.1)
    for xv, l in ((-1.2, '-0.2'), (1.2, '0.2')):
        ax.plot([xv, xv], [-0.05, 0.05], 'k', lw=0.6); T(ax, xv + (0.16 if xv > 0 else -0.16), -0.1, l, fontsize=7.5, va='top', bbox=WB)
    T(ax, -0.1, 1.1, '1', fontsize=7.5, ha='right', va='bottom'); T(ax, -0.1, -1.1, '-1', fontsize=7.5, ha='right', va='top')
    T(ax, 1.95, 0, M('x') + '(m)', fontsize=7.5, ha='left'); T(ax, 0.12, 1.72, M('v') + '(m/s)', fontsize=7.5, ha='left', va='top')
    T(ax, 0, -1.95, '(나)', fontsize=10); ax.set_xlim(-2.0, 2.6); ax.set_ylim(-2.2, 1.8)
    save(fig, 'r5_21')

# 22. A(k, 2m), B(2k, m)를 d만큼 당겼다 놓음 + A의 위치–시간
def r5_22():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.6, 1.9), gridspec_kw={'width_ratios': [1.1, 1.2]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1; ax.set_aspect('equal')
    springs_two(ax, ['A', 'B'], xe=1.5, stretch=0.45)
    for y0, ks, ms in ((1.25, 'k', '2m'), (0.0, '2k', 'm')):
        T(ax, 0.9, y0 + 0.47, M(ks), fontsize=8.5); T(ax, 1.95 + 0.33, y0 + 0.62, M(ms), fontsize=8.5)
    dashed(ax, [1.5, 1.5], [-0.1, 2.1], c='0.4', lw=0.6); T(ax, 1.5, -0.25, '평형점', fontsize=6.5)
    dim(ax, 1.5, 2.15, 1.95, 2.15, M('d'), off=(0, 0.17), fs=8.5)
    T(ax, 1.4, -0.65, '(가)', fontsize=10); ax.set_xlim(-0.2, 3.0); ax.set_ylim(-0.85, 2.5)
    ax = a2; tmax = 1.0
    arrow(ax, 0, 0, tmax * 1.15, 0); arrow(ax, 0, -1.45, 0, 1.6)
    t = np.linspace(0, tmax, 400); ax.plot(t, np.cos(2 * np.pi * t), 'k', lw=1.1)
    for k in (0.25, 0.75): ax.plot([k, k], [-0.05, 0.05], 'k', lw=0.6)
    for k, l in ((0.5, '\\frac{1}{2}T_0'), (1.0, 'T_0')):
        ax.plot([k, k], [-0.05, 0.05], 'k', lw=0.6); T(ax, k + 0.03, -0.12, M(l), fontsize=7.5, va='top', ha='left', bbox=WB)
    for yv, l in ((1, 'd'), (-1, '-d')):
        ax.plot([-0.03, 0.03], [yv, yv], 'k', lw=0.6); T(ax, -0.05, yv, M(l), fontsize=7.5, ha='right')
        dashed(ax, [0, tmax], [yv, yv], c='0.7', lw=0.4)
    T(ax, -0.05, -0.12, '0', fontsize=7, ha='right')
    T(ax, tmax * 1.16, 0, M('t'), fontsize=8, ha='left'); T(ax, 0.04, 1.62, M('x'), fontsize=8, ha='left', va='top')
    T(ax, tmax / 2, -2.05, '(나) A', fontsize=10); ax.set_xlim(-0.3, 1.35); ax.set_ylim(-2.3, 1.7)
    save(fig, 'r5_22')

# 23. 정지한 철수 옆을 지나가는 구급차
def r5_23():
    fig, ax = new(3.6, 1.2)
    ax.plot([-0.2, 5.0], [0, 0], 'k', lw=1.1)
    car(ax, 0.4, 0, 1.0, '구급차', siren=True, right=True)
    soundarcs(ax, 2.0, 0.35, right=True, r0=0.12, dr=0.1)
    arrow(ax, 0.75, 1.0, 1.5, 1.0, ms=8, lw=0.9); T(ax, 1.62, 1.0, M('v'), fontsize=10, ha='left')
    px = 3.9
    ax.plot([px, px], [0.0, 0.0], 'k')
    ax.plot([px - 0.12, px, px + 0.12], [0.0, 0.35, 0.0], 'k', lw=1.0); ax.plot([px, px], [0.35, 0.7], 'k', lw=1.0)
    ax.plot([px - 0.18, px + 0.18], [0.55, 0.55], 'k', lw=1.0); ax.add_patch(Circle((px, 0.82), 0.11, fc='white', ec='k', lw=1.0))
    T(ax, px, 1.1, '철수(정지)', fontsize=8)
    ax.set_xlim(-0.25, 5.05); ax.set_ylim(-0.1, 1.25); save(fig, 'r5_23')

# 24. 단열 피스톤으로 나뉜 실린더
def r5_24():
    fig, ax = new(3.2, 1.6)
    x0, w, h = 0.0, 4.0, 1.2
    ax.add_patch(Rectangle((x0 - 0.15, -0.15), w + 0.3, h + 0.3, fc='white', ec='k', hatch='////', lw=0.6))
    ax.add_patch(Rectangle((x0, 0), w, h, fc='white', ec='k', lw=1.2))
    xp = 1.9
    ax.add_patch(Rectangle((xp, 0.0), 0.2, h, fc='0.55', ec='k', lw=0.8))
    gasdots(ax, 0, 0, xp, h, n=14, seed=2); gasdots(ax, xp + 0.2, 0, w - xp - 0.2, h, n=14, seed=7)
    T(ax, 0.95, 0.6, 'A', fontsize=11, bbox=WB); T(ax, 3.05, 0.6, 'B', fontsize=11, bbox=WB)
    ax.add_patch(Rectangle((0.55, -0.55), 0.8, 0.22, fc='#f1d9d4', ec='k', lw=0.8)); T(ax, 0.95, -0.44, '가열 장치', fontsize=6.5)
    arrow(ax, 0.95, -0.32, 0.95, 0.12, ms=8, lw=1.0)
    arrow(ax, xp + 0.1, h + 0.35, xp + 0.6, h + 0.35, ms=7, lw=0.9); T(ax, xp + 0.1, h + 0.55, '단열 피스톤', fontsize=7)
    ax.set_xlim(-0.3, 4.7); ax.set_ylim(-0.7, 1.95); save(fig, 'r5_24')

ALL = [r5_01, r5_02, r5_04, r5_05, r5_06, r5_07, r5_08, r5_09, r5_10, r5_11, r5_12, r5_13,
       r5_14, r5_15, r5_17, r5_18, r5_19, r5_20, r5_21, r5_22, r5_23, r5_24]
if __name__ == '__main__':
    run(ALL, sys.argv[1:])
