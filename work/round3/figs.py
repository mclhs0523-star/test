# 변형_3회차 그림 (r3_01~r3_24). 사용법: MOCK_FIGS=그림폴더 python figs.py [r3_01 ...]
# figlib 위치: SKILL_DIR 환경 변수(없으면 ~/.claude/skills/mech-mock-exam)/scripts
import os, sys, math
SK = os.environ.get('SKILL_DIR', os.path.expanduser('~/.claude/skills/mech-mock-exam'))
sys.path.insert(0, os.path.join(SK, 'scripts'))
from figlib import *

WB = dict(fc='white', ec='none', pad=0.1)

def lab_x(ax, x, s, y=-0.1, fs=8.5):
    T(ax, x, y, M(s), fontsize=fs, va='top')

def lab_y(ax, y, s, x=-0.08, fs=8.5):
    T(ax, x, y, M(s), fontsize=fs, ha='right')

# ---------- 1. 관 속 정상파 ----------
def r3_01():
    fig, ax = new(3.3, 1.75)
    L = 3.2; h = 0.5; a = 0.19
    for y0, Ln, closed, name in ((1.25, L, False, 'A'), (0.0, 0.75 * L, True, 'B')):
        tube_h(ax, 0, y0, Ln, h, closed_right=closed)
        x = np.linspace(0, Ln, 300); yy = a * np.cos(2 * np.pi * x / L)
        ax.plot(x, y0 + yy, 'k', lw=0.9); ax.plot(x, y0 - yy, 'k', lw=0.9, ls=(0, (3, 2)))
        T(ax, -0.25, y0, name, fontsize=10, ha='right')
    dim(ax, 0, 1.25 + 0.42, L, 1.25 + 0.42, M('l'), off=(0, 0.16))
    dim(ax, 0, -0.42, 0.75 * L, -0.42, M('\\frac{3}{4}l'), off=(0, -0.24))
    ax.set_xlim(-0.6, 3.4); ax.set_ylim(-0.85, 1.95); save(fig, 'r3_01')

# ---------- 2. 절대 온도–부피 (등온·부피 일정·단열) ----------
def r3_02():
    fig, ax = new(2.4, 2.1, eq=False)
    axes(ax, 3.4, 3.1, '부피', '절대 온도')
    VB, VA = 1.0, 2.5; TA = 1.15; TC = TA * (VA / VB) ** (2 / 3)
    seg(ax, VA, TA, VB, TA, frac=0.5)
    seg(ax, VB, TA, VB, TC, frac=0.55)
    v = np.linspace(VB, VA, 200); curve(ax, v, TC * (VB / v) ** (2 / 3), 0.45)
    dot(ax, VA, TA, 'A', 0.17, -0.12, fontsize=9); dot(ax, VB, TA, 'B', -0.15, -0.14, fontsize=9); dot(ax, VB, TC, 'C', -0.15, 0.12, fontsize=9)
    dashed(ax, [VB, VB], [0, TA], c='0.5'); dashed(ax, [VA, VA], [0, TA], c='0.5')
    ax.set_xlim(-0.35, 3.5); ax.set_ylim(-0.4, 3.15); save(fig, 'r3_02')

# ---------- 3. 정지한 음원, 다가가는 측정기 ----------
def r3_03():
    fig, ax = new(3.2, 1.25)
    ax.plot([-0.3, 4.3], [0, 0], 'k', lw=1.2)
    speaker(ax, 0.55, 0.55, s=0.6); T(ax, 0.5, 1.12, '음원(정지)', fontsize=8.5)
    soundarcs(ax, 0.85, 0.55, right=True, r0=0.15, dr=0.12)
    detector(ax, 3.6, 0, 0.95, 'S')
    arrow(ax, 3.3, 0.55, 2.55, 0.55, ms=10); T(ax, 2.93, 0.76, M('v'), fontsize=10)
    ax.set_xlim(-0.35, 4.35); ax.set_ylim(-0.1, 1.3); save(fig, 'r3_03')

# ---------- 4. (가) P–V A→B→C, (나) 모래 피스톤 ----------
def r3_04():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.3, 1.9), gridspec_kw={'width_ratios': [1.15, 1]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1
    axes(ax, 3.3, 3.0, '부피', '압력')
    V1, V2, P1, P2 = 1.15, 2.5, 0.4, 1.2
    seg(ax, V2, P1, V2, P2, frac=0.6)
    v = np.linspace(V2, V1, 200); curve(ax, v, P2 * V2 / v, 0.5)
    dot(ax, V2, P1, 'A', 0.17, -0.05, fontsize=9); dot(ax, V2, P2, 'B', 0.17, 0.08, fontsize=9); dot(ax, V1, P2 * V2 / V1, 'C', 0.17, 0.1, fontsize=9)
    T(ax, 1.6, -0.62, '(가)', fontsize=10)
    ax.set_xlim(-0.35, 3.4); ax.set_ylim(-0.8, 3.0)
    ax = a2; ax.set_aspect('equal')
    x0, w, H = 0.3, 1.6, 2.0
    ax.plot([x0, x0, x0 + w, x0 + w], [H, 0, 0, H], 'k', lw=1.6)
    yp = 1.05
    ax.add_patch(Rectangle((x0 + 0.03, yp), w - 0.06, 0.16, fc='0.55', ec='k', lw=0.8))
    sand = Polygon([[x0 + 0.25, yp + 0.16], [x0 + w / 2, yp + 0.62], [x0 + w - 0.25, yp + 0.16]], fc='#d9c38c', ec='k', lw=0.7)
    ax.add_patch(sand); T(ax, x0 + w / 2, yp + 0.3, '모래', fontsize=7.5)
    gasdots(ax, x0, 0, w, yp, n=16, seed=3)
    T(ax, x0 + w + 0.15, 0.35, M('T_0'), fontsize=9, ha='left')
    arrow(ax, x0 + w + 0.3, yp + 0.55, x0 + w + 0.3, yp - 0.05, ms=8, lw=0.9)
    T(ax, x0 + w / 2, -0.62, '(나)', fontsize=10)
    ax.set_xlim(0, 2.6); ax.set_ylim(-0.8, 2.2)
    save(fig, 'r3_04')

# ---------- 5. 두 파동의 변위–시간 ----------
def yt_panel(ax, amp, Tp, tmax, ticks, ylab, lab):
    arrow(ax, 0, 0, tmax + 0.9, 0); arrow(ax, 0, -2.6, 0, 2.8)
    t = np.linspace(0, tmax, 400); ax.plot(t, amp * np.sin(2 * np.pi * t / Tp), 'k', lw=1.1)
    for k in ticks:
        ax.plot([k, k], [-0.08, 0.08], 'k', lw=0.6); T(ax, k, -0.25, str(k), fontsize=7.5, va='top', bbox=WB)
    for yv in (amp, -amp):
        ax.plot([-0.1, 0.1], [yv, yv], 'k', lw=0.6); T(ax, -0.18, yv, ('%d' % yv), fontsize=7.5, ha='right')
        dashed(ax, [0, tmax], [yv, yv], c='0.65', lw=0.5)
    T(ax, -0.18, -0.2, '0', fontsize=7.5, ha='right', va='top')
    T(ax, tmax + 0.95, 0, '시간(s)', fontsize=7, ha='left'); T(ax, 0.15, 2.8, ylab, fontsize=7, ha='left', va='top')
    T(ax, tmax / 2, -3.3, lab, fontsize=10)

def r3_05():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.4, 1.6))
    for a in (a1, a2): a.set_axis_off()
    yt_panel(a1, 2, 4, 8, [2, 4, 6, 8], '변위(cm)', '(가) A'); a1.set_xlim(-0.9, 10.6); a1.set_ylim(-3.7, 2.9)
    yt_panel(a2, 1, 6, 12, [3, 6, 9, 12], '변위(cm)', '(나) B'); a2.set_xlim(-1.4, 15.5); a2.set_ylim(-3.7, 2.9)
    save(fig, 'r3_05')

# ---------- 6. 부피–절대 온도 (등압·부피 일정·등온) ----------
def r3_06():
    fig, ax = new(2.4, 2.2, eq=False)
    axes(ax, 3.4, 3.3, '', '부피'); T(ax, 3.45, 0, '절대 온도', fontsize=9, ha='left')
    u = 0.7
    A = (u, u); B = (4 * u, 4 * u); C = (u, 4 * u)
    dashed(ax, [0, u], [0, u], c='0.5')
    seg(ax, *A, *B, frac=0.55); seg(ax, *B, *C, frac=0.55); seg(ax, *C, *A, frac=0.55)
    dot(ax, *A, 'A', 0.17, -0.12, fontsize=9); dot(ax, *B, 'B', 0.15, 0.12, fontsize=9); dot(ax, *C, 'C', -0.17, -0.05, fontsize=9)
    dashed(ax, [4 * u, 4 * u], [0, 4 * u], c='0.6', lw=0.5); dashed(ax, [0, u], [u, u], c='0.6', lw=0.5)
    lab_x(ax, u, 'T_0'); lab_x(ax, 4 * u, '4T_0'); lab_y(ax, u, 'V_0'); lab_y(ax, 4 * u, '4V_0')
    ax.set_xlim(-0.55, 4.4); ax.set_ylim(-0.45, 3.35); save(fig, 'r3_06')

# ---------- 7. 마주 진행하는 두 파동 (λ=6 m), x=0의 y–t (T=3 s) ----------
def r3_07():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.4, 1.6), gridspec_kw={'width_ratios': [1.35, 1]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1
    arrow(ax, -9.6, 0, 10.4, 0); arrow(ax, 0, -1.5, 0, 1.7)
    x = np.linspace(-9, 0, 300); ax.plot(x, np.sin(2 * np.pi * (x + 3) / 6), 'k', lw=1.1)
    x = np.linspace(0, 9, 300); ax.plot(x, np.sin(2 * np.pi * (-x + 3) / 6), 'k', lw=1.1)
    for k in range(-9, 10, 3):
        if k == 0: continue
        ax.plot([k, k], [-0.06, 0.06], 'k', lw=0.6); T(ax, k, -0.15, str(k), fontsize=7, va='top', bbox=WB)
    T(ax, 10.5, 0, M('x') + '(m)', fontsize=7.5, ha='left', va='center'); T(ax, 0.25, 1.7, M('y'), fontsize=8.5, ha='left', va='top')
    arrow(ax, -7.2, 1.35, -5.4, 1.35, ms=7, lw=0.9); arrow(ax, 7.2, 1.35, 5.4, 1.35, ms=7, lw=0.9)
    T(ax, 0, -2.0, '(가)', fontsize=10)
    ax.set_xlim(-9.9, 12.6); ax.set_ylim(-2.3, 1.8)
    ax = a2
    arrow(ax, 0, 0, 6.9, 0); arrow(ax, 0, -1.5, 0, 1.7)
    t = np.linspace(0, 6, 300); ax.plot(t, np.sin(2 * np.pi * t / 3), 'k', lw=1.1)
    for k in range(1, 7):
        ax.plot([k, k], [-0.06, 0.06], 'k', lw=0.6); T(ax, k + 0.1, -0.12, str(k), fontsize=7.5, va='top', ha='left', bbox=WB)
    T(ax, 6.9, 0.15, M('t') + '(s)', fontsize=7.5, ha='right', va='bottom'); T(ax, 0.15, 1.7, M('y'), fontsize=8.5, ha='left', va='top')
    T(ax, -0.15, 0, '0', fontsize=7.5, ha='right')
    T(ax, 3.2, -2.0, '(나)', fontsize=10)
    ax.set_xlim(-0.7, 7.2); ax.set_ylim(-2.3, 1.8)
    save(fig, 'r3_07')

# ---------- 8. P–V 직선 A(3V,P)→B(V,3P) ----------
def r3_08():
    fig, ax = new(2.3, 2.1, eq=False)
    axes(ax, 3.4, 3.3, '부피', '압력')
    u = 0.88
    A = (3 * u, u); B = (u, 3 * u)
    seg(ax, *A, *B, frac=0.55)
    dot(ax, *A, 'A', 0.15, 0.15, fontsize=9); dot(ax, *B, 'B', 0.15, 0.15, fontsize=9)
    dashed(ax, [u, u], [0, 3 * u]); dashed(ax, [3 * u, 3 * u], [0, u]); dashed(ax, [0, u], [3 * u, 3 * u]); dashed(ax, [0, 3 * u], [u, u])
    lab_x(ax, u, 'V', fs=9); lab_x(ax, 3 * u, '3V', fs=9); lab_y(ax, u, 'P', fs=9); lab_y(ax, 3 * u, '3P', fs=9)
    ax.set_xlim(-0.5, 3.5); ax.set_ylim(-0.45, 3.35); save(fig, 'r3_08')

# ---------- 9. 두 순간의 파동 (2d 안에 파동 3개) ----------
def r3_09():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.3, 2.3))
    lam = 2 / 3
    for a, xf, lab in ((a1, 2.0, M('t=0')), (a2, 3.0, M('t=t_0'))):
        a.set_axis_off()
        arrow(a, 0, 0, 3.75, 0); arrow(a, 0, -0.55, 0, 0.62)
        x = np.linspace(0, xf, 600); a.plot(x, 0.36 * np.sin(2 * np.pi * (xf - x) / lam), 'k', lw=1.1)
        for k in (1, 2, 3):
            a.plot([k, k], [-0.04, 0.04], 'k', lw=0.6); T(a, k, -0.07, M('%sd' % ('' if k == 1 else k)), fontsize=8.5, va='top', bbox=WB)
        T(a, 3.78, 0, M('x'), fontsize=9, ha='left'); T(a, 0.06, 0.62, '변위', fontsize=7.5, ha='left', va='top')
        T(a, -0.12, 0, '0', fontsize=8, ha='right')
        T(a, 4.2, 0.35, lab, fontsize=9, ha='left')
        a.set_xlim(-0.2, 4.9); a.set_ylim(-0.6, 0.65)
    save(fig, 'r3_09')

# ---------- P–V 순환 공통 ----------
def pv_fig(name, draw, w=2.5, h=2.2, xmax=3.6, ymax=3.3):
    fig, ax = new(w, h, eq=False)
    axes(ax, xmax, ymax, '부피', '압력')
    draw(ax)
    ax.set_xlim(-0.4, xmax + 0.1); ax.set_ylim(-0.45, ymax + 0.05); save(fig, name)

def r3_10():  # A→B 부피 일정, B→C 등온, C→D 부피 일정, D→A 단열 (nR T_D=73.88, V2/V1=2.260)
    def d(ax):
        TD = 73.88; TA = TD + 80 / 1.5; TB = TA + 30 / 1.5
        V1 = 1.1; V2 = V1 * ((TA / TD) ** 1.5)
        s = 2.6 / (TB / V1)
        PA, PB, PC, PD = s * TA / V1, s * TB / V1, s * TB / V2, s * TD / V2
        seg(ax, V1, PA, V1, PB, frac=0.6)
        v = np.linspace(V1, V2, 100); curve(ax, v, s * TB / v, 0.5)
        seg(ax, V2, PC, V2, PD, frac=0.6)
        v = np.linspace(V2, V1, 100); curve(ax, v, PD * (V2 / v) ** (5 / 3), 0.5)
        for k, (x, y, dx, dy) in dict(A=(V1, PA, -0.17, -0.1), B=(V1, PB, -0.17, 0.1), C=(V2, PC, 0.17, 0.1), D=(V2, PD, 0.17, -0.1)).items():
            dot(ax, x, y, k, dx, dy, fontsize=9)
        dashed(ax, [V1, V1], [0, PA]); dashed(ax, [V2, V2], [0, PD])
        lab_x(ax, V1, 'V_1', fs=9); lab_x(ax, V2, 'V_2', fs=9)
    pv_fig('r3_10', d)

# ---------- 11. 매질 A → B (λA=8, λB=12) ----------
def r3_11():
    fig, ax = new(4.2, 1.45, eq=False)
    sx = 0.13
    arrow(ax, 0, 0, 30.5 * sx, 0); arrow(ax, 0, -1.25, 0, 1.4)
    x = np.linspace(0, 16, 400); ax.plot(x * sx, -np.cos(2 * np.pi * x / 8), 'k', lw=1.1)
    x = np.linspace(16, 28, 300); ax.plot(x * sx, -np.cos(2 * np.pi * (x - 16) / 12), 'k', lw=1.1)
    dashed(ax, [16 * sx, 16 * sx], [-1.25, 1.3], c='0.3', lw=0.7)
    T(ax, 8 * sx, 1.3, '매질 A', fontsize=8); T(ax, 22 * sx, 1.3, '매질 B', fontsize=8)
    for k in range(4, 29, 4):
        ax.plot([k * sx, k * sx], [-0.05, 0.05], 'k', lw=0.6); T(ax, k * sx, -0.1, str(k), fontsize=7, va='top', bbox=WB)
    T(ax, -0.05, -0.1, '0', fontsize=7, ha='right', va='top')
    yP = -math.cos(2 * math.pi * 3 / 8); dot(ax, 3 * sx, yP, 'P', 0.0, 0.25, fontsize=8.5)
    arrow(ax, 1.5, 1.0, 2.4, 1.0, ms=7, lw=0.8) if False else None
    T(ax, 30.6 * sx, 0, M('x') + '(cm)', fontsize=7.5, ha='left'); T(ax, 0.06, 1.42, M('y'), fontsize=8.5, ha='left', va='top')
    arrow(ax, 9.5 * sx, -1.2, 13.5 * sx, -1.2, ms=7, lw=0.8); T(ax, 11.5 * sx, -1.42, '진행 방향', fontsize=7)
    ax.set_xlim(-0.3, 4.55); ax.set_ylim(-1.6, 1.5); save(fig, 'r3_11')

# ---------- 12. 부피–절대 온도 직사각형 ----------
def r3_12():
    fig, ax = new(2.3, 2.0, eq=False)
    axes(ax, 3.3, 3.0, '절대 온도', '부피')
    TL, TH, VL, VH = 0.9, 2.4, 0.8, 2.2
    seg(ax, TL, VL, TH, VL); seg(ax, TH, VL, TH, VH); seg(ax, TH, VH, TL, VH); seg(ax, TL, VH, TL, VL)
    dot(ax, TL, VL, 'A', -0.17, -0.12, fontsize=9); dot(ax, TH, VL, 'B', 0.17, -0.12, fontsize=9)
    dot(ax, TH, VH, 'C', 0.17, 0.12, fontsize=9); dot(ax, TL, VH, 'D', -0.17, 0.12, fontsize=9)
    ax.set_xlim(-0.35, 3.4); ax.set_ylim(-0.4, 3.05); save(fig, 'r3_12')

# ---------- 13. 두 점 파원의 물결파 간섭 ----------
def r3_13():
    fig, ax = new(2.9, 2.5)
    S1, S2 = (-1.0, 0), (1.0, 0)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.add_patch(Rectangle((-2.6, -2.05), 5.2, 4.1, fc='none', ec='k', lw=0.6))
    ax.set_clip_on(True)
    clip = Rectangle((-2.6, -2.05), 5.2, 4.1, transform=ax.transData)
    for (cx, cy) in (S1, S2):
        for k in range(4):
            for r, ls in ((k + 0.25, '-'), (k + 0.75, (0, (3, 2)))):
                ln, = ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color='k', lw=0.8, ls=ls)
                ln.set_clip_path(clip)
        ax.plot([cx], [cy], 'o', color='k', ms=3.5)
    T(ax, S1[0] - 0.05, -0.52, M('S_1'), fontsize=9, bbox=dict(fc='white', ec='none', pad=0.5)); T(ax, S2[0] + 0.05, -0.52, M('S_2'), fontsize=9, bbox=dict(fc='white', ec='none', pad=0.5))
    P = (0.375, math.sqrt(1.75 ** 2 - 1.375 ** 2)); R = (0.0, -math.sqrt(1.75 ** 2 - 1.0))
    ax.plot(*P, 'o', color='k', ms=4.5, zorder=6); T(ax, P[0] + 0.22, P[1] + 0.12, 'P', fontsize=9, bbox=WB)
    ax.plot(*R, 'o', color='k', ms=4.5, zorder=6); T(ax, R[0] + 0.24, R[1] - 0.1, 'R', fontsize=9, bbox=WB)
    ax.set_xlim(-2.65, 2.65); ax.set_ylim(-2.1, 2.1); save(fig, 'r3_13')

def r3_14():  # 오토: A→B 부피 일정 가열, B→C 단열, C→D 부피 일정 냉각, D→A 단열 (k=26/35, PB/PA=2.5)
    def d(ax):
        k = 26 / 35; V1 = 1.0; V2 = V1 * (1 / k) ** 1.5
        PB = 2.7; PA = PB / 2.5
        PC = PB * (V1 / V2) ** (5 / 3); PD = PA * (V1 / V2) ** (5 / 3)
        seg(ax, V1, PA, V1, PB, frac=0.6)
        v = np.linspace(V1, V2, 100); curve(ax, v, PB * (V1 / v) ** (5 / 3), 0.5)
        seg(ax, V2, PC, V2, PD, frac=0.6)
        v = np.linspace(V2, V1, 100); curve(ax, v, PA * (V1 / v) ** (5 / 3), 0.5)
        for kk, (x, y, dx, dy) in dict(A=(V1, PA, -0.15, -0.1), B=(V1, PB, -0.15, 0.1), C=(V2, PC, 0.15, 0.1), D=(V2, PD, 0.15, -0.1)).items():
            dot(ax, x, y, kk, dx, dy, fontsize=9)
    pv_fig('r3_14', d, xmax=2.6, w=2.2)

# ---------- 15. 정지한 음원, 움직이는 두 측정기 ----------
def r3_15():
    fig, ax = new(3.4, 1.3)
    ax.plot([-0.4, 4.6], [0, 0], 'k', lw=1.2)
    detector(ax, 0.2, 0, 0.95, 'A'); detector(ax, 3.4, 0, 0.95, 'B')
    arrow(ax, 0.45, 0.55, 1.05, 0.55, ms=9); T(ax, 0.75, 0.75, M('v'), fontsize=10)
    arrow(ax, 3.65, 0.55, 4.25, 0.55, ms=9); T(ax, 3.95, 0.75, M('v'), fontsize=10)
    speaker(ax, 1.95, 0.5, s=0.55); T(ax, 1.95, 1.05, '음원 S(정지)', fontsize=8.5)
    ax.set_xlim(-0.45, 4.65); ax.set_ylim(-0.1, 1.3); save(fig, 'r3_15')

def r3_16():  # Ⅰ 위 등온 팽창, Ⅱ 부피 일정 감소, Ⅲ 아래 등온 압축, Ⅳ 부피 일정 증가 (Tl/Th=5/9, V2/V1=e^1.5)
    def d(ax):
        V1 = 0.7; V2 = V1 * math.exp(1.5)
        Th = 2.9 * V1; Tl = Th * 5 / 9
        v = np.linspace(V1, V2, 100); curve(ax, v, Th / v, 0.4)
        seg(ax, V2, Th / V2, V2, Tl / V2, frac=0.6)
        v = np.linspace(V2, V1, 100); curve(ax, v, Tl / v, 0.55)
        seg(ax, V1, Tl / V1, V1, Th / V1, frac=0.55)
        T(ax, 1.45, 1.75, 'Ⅰ', fontsize=9); T(ax, V2 + 0.15, (Th + Tl) / 2 / V2, 'Ⅱ', fontsize=9)
        T(ax, 1.05, 0.75, 'Ⅲ', fontsize=9); T(ax, V1 - 0.17, (Th + Tl) / 2 / V1, 'Ⅳ', fontsize=9)
    pv_fig('r3_16', d)

# ---------- 17. 경찰차를 뒤따르는 철수 ----------
def r3_17():
    fig, ax = new(3.6, 1.15)
    ax.plot([-0.2, 5.4], [0, 0], 'k', lw=1.1)
    for cx in (0.35, 1.0): ax.add_patch(Circle((cx, 0.17), 0.17, fc='none', ec='k', lw=0.9))
    ax.plot([0.35, 0.65, 1.0], [0.17, 0.42, 0.17], 'k', lw=0.9)
    ax.plot([0.65, 0.7], [0.42, 0.72], 'k', lw=1.1); ax.add_patch(Circle((0.72, 0.84), 0.1, fc='white', ec='k', lw=0.9))
    ax.plot([0.7, 0.95], [0.62, 0.5], 'k', lw=0.9)
    T(ax, 0.7, 1.05, '철수', fontsize=8)
    arrow(ax, 1.3, 0.6, 1.95, 0.6, ms=8, lw=0.9); T(ax, 1.62, 0.86, M('\\frac{1}{12}v'), fontsize=9)
    x0 = 3.3
    ax.add_patch(Polygon([[x0, 0.12], [x0 + 1.5, 0.12], [x0 + 1.5, 0.45], [x0 + 1.3, 0.47], [x0 + 1.15, 0.72], [x0 + 0.55, 0.72], [x0 + 0.35, 0.47], [x0, 0.45]], fc='white', ec='k', lw=0.9))
    ax.add_patch(Rectangle((x0 + 0.75, 0.72), 0.22, 0.1, fc='0.4', ec='k', lw=0.6))
    for cx in (x0 + 0.32, x0 + 1.18): ax.add_patch(Circle((cx, 0.12), 0.12, fc='0.3', ec='k', lw=0.6))
    T(ax, x0 + 0.75, 0.3, '경찰차', fontsize=7.5)
    arrow(ax, x0 + 0.5, 1.0, x0 + 1.15, 1.0, ms=8, lw=0.9); T(ax, x0 + 1.35, 1.0, M('\\frac{1}{8}v'), fontsize=9, ha='left')
    ax.set_xlim(-0.25, 5.45); ax.set_ylim(-0.1, 1.25); save(fig, 'r3_17')

def r3_18():  # A→B 부피 일정, B→C 등온 팽창, C→A 압력 일정 압축 (V_C/V_A = 3.18)
    def d(ax):
        r = 3.180; VA = 0.9; VC = VA * r; PA = 0.8; PB = PA * r
        seg(ax, VA, PA, VA, PB, frac=0.6)
        v = np.linspace(VA, VC, 200); curve(ax, v, PB * VA / v, 0.4)
        seg(ax, VC, PA, VA, PA, frac=0.5)
        dot(ax, VA, PA, 'A', -0.17, -0.1, fontsize=9); dot(ax, VA, PB, 'B', -0.17, 0.08, fontsize=9); dot(ax, VC, PA, 'C', 0.17, 0.1, fontsize=9)
    pv_fig('r3_18', d)

def pabc(ax, rB, rC, PA=2.5, span=3.05):
    VA = span / rC; VB = VA * rB; VC = span
    PC = PA * VA / VC
    seg(ax, VA, PA, VB, PA, frac=0.6)
    v = np.linspace(VB, VC, 200); curve(ax, v, PA * (VB / v) ** (5 / 3), 0.5)
    v = np.linspace(VC, VA, 200); curve(ax, v, PA * VA / v, 0.45)
    dot(ax, VA, PA, 'A', -0.12, 0.17, fontsize=9); dot(ax, VB, PA, 'B', 0.12, 0.17, fontsize=9); dot(ax, VC, PC, 'C', 0.1, 0.17, fontsize=9)

def r3_19(): pv_fig('r3_19', lambda ax: pabc(ax, 1.3227, 2.0116, span=2.6), xmax=3.0, w=2.3)
def r3_20(): pv_fig('r3_20', lambda ax: pabc(ax, 1.8946, 4.941, span=3.2), xmax=3.6)

# ---------- 21. 두 물체의 속도–위치 그래프 ----------
def r3_21():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.5, 1.9), gridspec_kw={'width_ratios': [1, 1.25]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1; ax.set_aspect('equal')
    for y0, name in ((1.25, 'A'), (0.0, 'B')):
        ax.plot([0, 2.9], [y0, y0], 'k', lw=1)
        ax.add_patch(Rectangle((-0.12, y0), 0.12, 0.7, fc='white', ec='k', hatch='////', lw=0.6))
        xe = 1.5
        spring(ax, 0, xe - 0.22, y0 + 0.22, n=7, amp=0.08)
        ax.add_patch(Rectangle((xe - 0.22, y0), 0.44, 0.44, fc='0.75', ec='k', lw=0.8)); T(ax, xe, y0 + 0.22, name, fontsize=8)
    T(ax, 1.4, -0.45, '(가)', fontsize=10)
    ax.set_xlim(-0.2, 3.0); ax.set_ylim(-0.65, 2.1)
    ax = a2
    arrow(ax, -2.7, 0, 2.9, 0); arrow(ax, 0, -1.55, 0, 1.7)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(1.0 * np.cos(th), 1.1 * np.sin(th), 'k', lw=1.1)
    ax.plot(2.0 * np.cos(th), 1.1 * np.sin(th), 'k', lw=1.1, ls=(0, (4, 2)))
    for xv, l in ((-2, '-2L'), (-1, '-L'), (1, 'L'), (2, '2L')):
        ax.plot([xv, xv], [-0.05, 0.05], 'k', lw=0.6); T(ax, xv + (0.12 if xv > 0 else -0.12), -0.1, M(l), fontsize=7.5, va='top', bbox=WB)
    T(ax, -0.1, 1.1, M('v_0'), fontsize=8, ha='right', va='bottom'); T(ax, -0.1, -1.1, M('-v_0'), fontsize=8, ha='right', va='top')
    T(ax, 0.62, 0.55, 'A', fontsize=8.5, bbox=WB); T(ax, 1.78, 0.8, 'B', fontsize=8.5, bbox=WB)
    T(ax, 2.95, 0, M('x'), fontsize=9, ha='left'); T(ax, 0.12, 1.72, M('v'), fontsize=9, ha='left', va='top')
    T(ax, 0, -1.95, '(나)', fontsize=10)
    ax.set_xlim(-2.8, 3.2); ax.set_ylim(-2.2, 1.8)
    save(fig, 'r3_21')

# ---------- 22. A 위치–시간, B 속도–시간 ----------
def r3_22():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.5, 1.65))
    for a in (a1, a2): a.set_axis_off()
    def panel(ax, f, tmax, ticks, amp_lab, ylab, lab):
        arrow(ax, 0, 0, tmax * 1.12, 0); arrow(ax, 0, -1.45, 0, 1.6)
        t = np.linspace(0, tmax, 400); ax.plot(t, f(t), 'k', lw=1.1)
        for k, l in ticks:
            ax.plot([k, k], [-0.05, 0.05], 'k', lw=0.6); T(ax, k, -0.1, M(l), fontsize=7, va='top', bbox=WB)
            dashed(ax, [k, k], [-1, 1], c='0.75', lw=0.4)
        for yv, l in ((1, amp_lab), (-1, '-' + amp_lab)):
            ax.plot([-0.03 * tmax, 0.03 * tmax], [yv, yv], 'k', lw=0.6); T(ax, -0.05 * tmax, yv, l, fontsize=7, ha='right')
        T(ax, -0.05 * tmax, 0, '0', fontsize=7, ha='right')
        T(ax, tmax * 1.13, 0, M('t') + '(s)', fontsize=7, ha='left'); T(ax, 0.04 * tmax, 1.62, ylab, fontsize=7, ha='left', va='top')
        T(ax, tmax / 2, -1.95, lab, fontsize=10)
        ax.set_xlim(-0.3 * tmax, tmax * 1.4); ax.set_ylim(-2.2, 1.7)
    pi_ = math.pi
    panel(a1, lambda t: np.sin(5 * t), 0.8 * pi_, [(0.2 * pi_, '0.2\\pi'), (0.4 * pi_, '0.4\\pi'), (0.6 * pi_, '0.6\\pi'), (0.8 * pi_, '0.8\\pi')], '0.2', M('x') + '(m)', '(가) A')
    panel(a2, lambda t: np.sin(2.5 * t), 1.6 * pi_, [(0.4 * pi_, '0.4\\pi'), (0.8 * pi_, '0.8\\pi'), (1.2 * pi_, '1.2\\pi'), (1.6 * pi_, '1.6\\pi')], '0.6', M('v') + '(m/s)', '(나) B')
    save(fig, 'r3_22')

# ---------- 23. 벽을 향하는 자동차 ----------
def r3_23():
    fig, ax = new(3.5, 1.15)
    ax.plot([-0.2, 4.3], [0, 0], 'k', lw=1.1)
    x0 = 0.1
    ax.add_patch(Polygon([[x0, 0.12], [x0 + 1.4, 0.12], [x0 + 1.4, 0.42], [x0 + 1.1, 0.45], [x0 + 0.9, 0.7], [x0 + 0.3, 0.7], [x0 + 0.15, 0.45], [x0, 0.42]], fc='white', ec='k', lw=0.9))
    for cx in (x0 + 0.3, x0 + 1.1): ax.add_patch(Circle((cx, 0.12), 0.12, fc='0.3', ec='k', lw=0.6))
    T(ax, x0 + 0.7, 0.3, '자동차', fontsize=7.5)
    soundarcs(ax, x0 + 1.5, 0.35, right=True, r0=0.12, dr=0.1); T(ax, x0 + 1.95, 0.05, M('f_0'), fontsize=9, va='bottom')
    arrow(ax, x0 + 0.4, 0.95, x0 + 1.1, 0.95, ms=8, lw=0.9); T(ax, x0 + 1.25, 0.95, M('v'), fontsize=10, ha='left')
    ax.add_patch(Rectangle((3.85, 0), 0.18, 1.1, fc='white', ec='k', hatch='////', lw=0.7)); T(ax, 3.7, 0.95, '벽', fontsize=8.5, ha='right')
    ax.set_xlim(-0.25, 4.3); ax.set_ylim(-0.1, 1.2); save(fig, 'r3_23')

# ---------- 24. 삼각형 순환 ----------
def r3_24():
    def d(ax):
        uv, up = 1.25, 0.88
        A = (uv, up); B = (uv, 3 * up); C = (2 * uv, 3 * up)
        seg(ax, *A, *B, frac=0.55); seg(ax, *B, *C, frac=0.55); seg(ax, *C, *A, frac=0.5)
        dot(ax, *A, 'A', 0.12, -0.15, fontsize=9); dot(ax, *B, 'B', -0.13, 0.15, fontsize=9); dot(ax, *C, 'C', 0.13, 0.15, fontsize=9)
        dashed(ax, [uv, uv], [0, up]); dashed(ax, [2 * uv, 2 * uv], [0, 3 * up]); dashed(ax, [0, uv], [up, up]); dashed(ax, [0, uv], [3 * up, 3 * up])
        lab_x(ax, uv, 'V_0'); lab_x(ax, 2 * uv, '2V_0'); lab_y(ax, up, 'P_0'); lab_y(ax, 3 * up, '3P_0')
    pv_fig('r3_24', d, xmax=3.2, w=2.3)

ALL3 = [r3_01, r3_02, r3_03, r3_04, r3_05, r3_06, r3_07, r3_08, r3_09, r3_10, r3_11, r3_12,
        r3_13, r3_14, r3_15, r3_16, r3_17, r3_18, r3_19, r3_20, r3_21, r3_22, r3_23, r3_24]
if __name__ == '__main__':
    run(ALL3, sys.argv[1:])
