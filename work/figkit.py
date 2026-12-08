# 4·5회차가 같이 쓰는 그림 도구 (figlib 위에 얹음)
import os, sys, math
SK = os.environ.get('SKILL_DIR', os.path.expanduser('~/.claude/skills/mech-mock-exam'))
sys.path.insert(0, os.path.join(SK, 'scripts'))
from figlib import *

WB = dict(fc='white', ec='none', pad=0.1)

def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        m = (lo + hi) / 2
        if (f(m) > 0) == (flo > 0): lo = m
        else: hi = m
    return (lo + hi) / 2

def lab_x(ax, x, s, y=-0.1, fs=8.5): T(ax, x, y, M(s), fontsize=fs, va='top')
def lab_y(ax, y, s, x=-0.08, fs=8.5): T(ax, x, y, M(s), fontsize=fs, ha='right')

def pts(ax, d, fs=9):
    for k, (x, y, dx, dy) in d.items(): dot(ax, x, y, k, dx, dy, fontsize=fs)

# ---------- 열기관 에너지 흐름 ----------
def engine(name, top, bot, qin, qout, wlab):
    fig, ax = new(2.3, 2.1)
    ax.add_patch(Rectangle((0, 2.6), 2.4, 0.55, fc='#f1d9d4', ec='k', lw=0.9)); T(ax, 1.2, 2.875, top, fontsize=9)
    ax.add_patch(Rectangle((0, -0.05), 2.4, 0.55, fc='#d8e4f0', ec='k', lw=0.9)); T(ax, 1.2, 0.225, bot, fontsize=9)
    ax.add_patch(Circle((1.2, 1.55), 0.42, fc='white', ec='k', lw=1.0)); T(ax, 1.2, 1.55, '열기관', fontsize=8)
    arrow(ax, 1.2, 2.6, 1.2, 1.99, ms=10, lw=1.4); T(ax, 1.38, 2.3, M(qin), fontsize=10, ha='left')
    arrow(ax, 1.2, 1.11, 1.2, 0.52, ms=10, lw=1.4); T(ax, 1.38, 0.82, M(qout), fontsize=10, ha='left')
    arrow(ax, 1.64, 1.55, 2.55, 1.55, ms=10, lw=1.4); T(ax, 2.68, 1.55, M(wlab), fontsize=10, ha='left')
    ax.set_xlim(-0.1, 3.05); ax.set_ylim(-0.15, 3.25); save(fig, name)

# ---------- 압력–부피 그림 틀 ----------
def pv_fig(name, draw, w=2.5, h=2.2, xmax=3.6, ymax=3.3, xl='부피', yl='압력'):
    fig, ax = new(w, h, eq=False)
    axes(ax, xmax, ymax, xl, yl)
    draw(ax)
    ax.set_xlim(-0.4, xmax + 0.1); ax.set_ylim(-0.45, ymax + 0.05); save(fig, name)

def carnot(ax, VA=0.6, PA=2.7, VB=0.95, ratio=0.45):
    PB = PA * VA / VB; Th, Tl = PA * VA, PA * VA * ratio
    VC = VB * (Th / Tl) ** 1.5; PC = Tl / VC
    VD = VA * (Th / Tl) ** 1.5; PD = Tl / VD
    v = np.linspace(VA, VB, 100); curve(ax, v, Th / v, 0.5)
    v = np.linspace(VB, VC, 100); curve(ax, v, PB * (VB / v) ** (5 / 3), 0.5)
    v = np.linspace(VC, VD, 100); curve(ax, v, Tl / v, 0.5)
    v = np.linspace(VD, VA, 100); curve(ax, v, PD * (VD / v) ** (5 / 3), 0.5)
    pts(ax, dict(A=(VA, PA, 0.2, 0.05), B=(VB, PB, 0.17, 0.1), C=(VC, PC, 0.15, 0.12), D=(VD, PD, -0.12, -0.17)))

def iso_v_adiab(ax, TD, QDA, QAB, V1=1.1, top=2.6):
    """A→B 부피 일정(V1), B→C 등온, C→D 부피 일정(V2), D→A 단열. nR T 단위: TD, TA=TD+QDA/1.5, TB=TA+QAB/1.5"""
    TA = TD + QDA / 1.5; TB = TA + QAB / 1.5
    V2 = V1 * (TA / TD) ** 1.5
    s = top / (TB / V1)
    PA, PB, PC, PD = s * TA / V1, s * TB / V1, s * TB / V2, s * TD / V2
    seg(ax, V1, PA, V1, PB, frac=0.6)
    v = np.linspace(V1, V2, 100); curve(ax, v, s * TB / v, 0.5)
    seg(ax, V2, PC, V2, PD, frac=0.6)
    v = np.linspace(V2, V1, 100); curve(ax, v, PD * (V2 / v) ** (5 / 3), 0.5)
    pts(ax, dict(A=(V1, PA, -0.17, -0.12), B=(V1, PB, -0.17, 0.1), C=(V2, PC, 0.17, 0.1), D=(V2, PD, 0.17, -0.1)))
    dashed(ax, [V1, V1], [0, PA]); dashed(ax, [V2, V2], [0, PD])
    lab_x(ax, V1, 'V_1', fs=9); lab_x(ax, V2, 'V_2', fs=9)
    return V2 / V1

def otto(ax, k, pratio, V1=1.0, PB=2.7):
    V2 = V1 * (1 / k) ** 1.5; PA = PB / pratio
    PC = PB * (V1 / V2) ** (5 / 3); PD = PA * (V1 / V2) ** (5 / 3)
    seg(ax, V1, PA, V1, PB, frac=0.6)
    v = np.linspace(V1, V2, 100); curve(ax, v, PB * (V1 / v) ** (5 / 3), 0.5)
    seg(ax, V2, PC, V2, PD, frac=0.6)
    v = np.linspace(V2, V1, 100); curve(ax, v, PA * (V1 / v) ** (5 / 3), 0.5)
    pts(ax, dict(A=(V1, PA, -0.15, -0.1), B=(V1, PB, -0.15, 0.1), C=(V2, PC, 0.15, 0.1), D=(V2, PD, 0.15, -0.1)))

def two_iso(ax, r, tl_th, V1=0.7, Th=2.9, roman=True, labels=None):
    """두 등온선 + 부피 일정 두 과정. roman=True 이면 Ⅰ~Ⅳ, 아니면 labels(A,B,C,D: 왼아래, 왼위, 오른위, 오른아래)"""
    V2 = V1 * r; Th = Th * V1; Tl = Th * tl_th
    v = np.linspace(V1, V2, 100); curve(ax, v, Th / v, 0.4)
    seg(ax, V2, Th / V2, V2, Tl / V2, frac=0.6)
    v = np.linspace(V2, V1, 100); curve(ax, v, Tl / v, 0.55)
    seg(ax, V1, Tl / V1, V1, Th / V1, frac=0.55)
    if roman:
        T(ax, V1 + 0.75, Th / (V1 + 0.75) + 0.22, 'Ⅰ', fontsize=9); T(ax, V2 + 0.15, (Th + Tl) / 2 / V2, 'Ⅱ', fontsize=9)
        T(ax, V1 + 0.45, Tl / (V1 + 0.45) - 0.25, 'Ⅲ', fontsize=9); T(ax, V1 - 0.17, (Th + Tl) / 2 / V1, 'Ⅳ', fontsize=9)
    else:
        a, b, c, d = labels
        pts(ax, {a: (V1, Tl / V1, -0.17, -0.1), b: (V1, Th / V1, -0.17, 0.1), c: (V2, Th / V2, 0.17, 0.1), d: (V2, Tl / V2, 0.17, -0.1)})

def iso_p(ax, rB, rC, PA=2.5, span=3.05):
    """A→B 등압 팽창, B→C 단열 팽창, C→A 등온 압축. rB=V_B/V_A, rC=V_C/V_A"""
    VA = span / rC; VB = VA * rB; VC = span; PC = PA * VA / VC
    seg(ax, VA, PA, VB, PA, frac=0.6)
    v = np.linspace(VB, VC, 200); curve(ax, v, PA * (VB / v) ** (5 / 3), 0.5)
    v = np.linspace(VC, VA, 200); curve(ax, v, PA * VA / v, 0.45)
    pts(ax, dict(A=(VA, PA, -0.12, 0.17), B=(VB, PA, 0.12, 0.17), C=(VC, PC, 0.1, 0.17)))

def v_iso_p(ax, r, VA=0.9, PA=0.8):
    """A→B 부피 일정, B→C 등온 팽창, C→A 등압 압축 (V_C/V_A=r)"""
    VC = VA * r; PB = PA * r
    seg(ax, VA, PA, VA, PB, frac=0.6)
    v = np.linspace(VA, VC, 200); curve(ax, v, PB * VA / v, 0.4)
    seg(ax, VC, PA, VA, PA, frac=0.5)
    pts(ax, dict(A=(VA, PA, -0.17, -0.1), B=(VA, PB, -0.17, 0.08), C=(VC, PA, 0.17, 0.1)))

def vt_rect(name, VL=0.8, VH=2.2, TL=0.9, TH=2.4, h=2.0):
    fig, ax = new(2.3, h, eq=False)
    axes(ax, 3.3, VH + 0.8, '절대 온도', '부피')
    seg(ax, TL, VL, TH, VL); seg(ax, TH, VL, TH, VH); seg(ax, TH, VH, TL, VH); seg(ax, TL, VH, TL, VL)
    pts(ax, dict(A=(TL, VL, -0.17, -0.12), B=(TH, VL, 0.17, -0.12), C=(TH, VH, 0.17, 0.12), D=(TL, VH, -0.17, 0.12)))
    ax.set_xlim(-0.35, 3.4); ax.set_ylim(-0.4, VH + 0.85); save(fig, name)

# ---------- 파동 ----------
def yt_panel(ax, amp, Tp, tmax, ticks, ylab, lab, ymax=2.8, ytick=None):
    arrow(ax, 0, 0, tmax * 1.1, 0); arrow(ax, 0, -ymax + 0.2, 0, ymax)
    t = np.linspace(0, tmax, 400); ax.plot(t, amp * np.sin(2 * np.pi * t / Tp), 'k', lw=1.1)
    for k in ticks:
        ax.plot([k, k], [-0.08, 0.08], 'k', lw=0.6); T(ax, k, -0.25, str(k), fontsize=7.5, va='top', bbox=WB)
    for yv in (amp, -amp):
        ax.plot([-0.012 * tmax * 8, 0.012 * tmax * 8], [yv, yv], 'k', lw=0.6)
        T(ax, -0.02 * tmax * 8, yv, ytick[0] if (ytick and yv > 0) else (ytick[1] if ytick else '%g' % yv), fontsize=7.5, ha='right')
        dashed(ax, [0, tmax], [yv, yv], c='0.65', lw=0.5)
    T(ax, -0.02 * tmax * 8, -0.2, '0', fontsize=7.5, ha='right', va='top')
    T(ax, tmax * 1.12, 0, '시간(s)', fontsize=7, ha='left'); T(ax, 0.02 * tmax * 8, ymax, ylab, fontsize=7, ha='left', va='top')
    T(ax, tmax / 2, -ymax - 0.5, lab, fontsize=10)

def meet_waves(name, lam, Tp, xt, tt):
    """두 파동이 원점에서 만나는 (가)와 x=0의 y–t (나). x=0은 배."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.4, 1.6), gridspec_kw={'width_ratios': [1.35, 1]})
    for a in (a1, a2): a.set_axis_off()
    X = 1.5 * lam; ax = a1
    arrow(ax, -X - 0.6 * lam / 6, 0, X + 1.4 * lam / 6, 0); arrow(ax, 0, -1.5, 0, 1.7)
    x = np.linspace(-X, 0, 300); ax.plot(x, np.sin(2 * np.pi * (x + lam / 2) / lam), 'k', lw=1.1)
    x = np.linspace(0, X, 300); ax.plot(x, np.sin(2 * np.pi * (-x + lam / 2) / lam), 'k', lw=1.1)
    for k in xt:
        ax.plot([k, k], [-0.06, 0.06], 'k', lw=0.6); T(ax, k, -0.15, str(k), fontsize=7, va='top', bbox=WB)
    T(ax, X + 1.5 * lam / 6, 0, M('x') + '(m)', fontsize=7.5, ha='left', va='center'); T(ax, 0.04 * lam, 1.7, M('y'), fontsize=8.5, ha='left', va='top')
    arrow(ax, -1.2 * lam, 1.35, -0.9 * lam, 1.35, ms=7, lw=0.9); arrow(ax, 1.2 * lam, 1.35, 0.9 * lam, 1.35, ms=7, lw=0.9)
    T(ax, 0, -2.0, '(가)', fontsize=10)
    ax.set_xlim(-X - 0.15 * lam, X + 0.6 * lam); ax.set_ylim(-2.3, 1.8)
    ax = a2; tm = 2 * Tp
    arrow(ax, 0, 0, tm * 1.15, 0); arrow(ax, 0, -1.5, 0, 1.7)
    t = np.linspace(0, tm, 300); ax.plot(t, np.sin(2 * np.pi * t / Tp), 'k', lw=1.1)
    for k in tt:
        ax.plot([k, k], [-0.06, 0.06], 'k', lw=0.6); T(ax, k + 0.02 * tm, -0.12, str(k), fontsize=7.5, va='top', ha='left', bbox=WB)
    T(ax, tm * 1.15, 0.15, M('t') + '(s)', fontsize=7.5, ha='right', va='bottom'); T(ax, 0.03 * tm, 1.7, M('y'), fontsize=8.5, ha='left', va='top')
    T(ax, -0.03 * tm, 0, '0', fontsize=7.5, ha='right')
    T(ax, tm / 2, -2.0, '(나)', fontsize=10)
    ax.set_xlim(-0.12 * tm, tm * 1.2); ax.set_ylim(-2.3, 1.8)
    save(fig, name)

def snapshots(name, nwaves, x0f, ticks=(1, 2, 3, 4), xmax=4.75):
    """x=0에서 시작한 파동: t=0 앞머리 x0f(d 단위)에 파동 nwaves개, t=t0 앞머리 x0f+1"""
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 2.3))
    lam = x0f / nwaves
    for a, xf, lab in ((a1, x0f, M('t=0')), (a2, x0f + 1, M('t=t_0'))):
        a.set_axis_off()
        arrow(a, 0, 0, xmax, 0); arrow(a, 0, -0.55, 0, 0.62)
        x = np.linspace(0, xf, 800); a.plot(x, 0.36 * np.sin(2 * np.pi * (xf - x) / lam), 'k', lw=1.1)
        for k in ticks:
            a.plot([k, k], [-0.04, 0.04], 'k', lw=0.6); T(a, k, -0.07, M('%sd' % ('' if k == 1 else k)), fontsize=8.5, va='top', bbox=WB)
        T(a, xmax + 0.03, 0, M('x'), fontsize=9, ha='left'); T(a, 0.06, 0.62, '변위', fontsize=7.5, ha='left', va='top')
        T(a, -0.12, 0, '0', fontsize=8, ha='right')
        T(a, xmax + 0.4, 0.35, lab, fontsize=9, ha='left')
        a.set_xlim(-0.2, xmax + 1.2); a.set_ylim(-0.6, 0.65)
    save(fig, name)

def standing(name, nloops, second='zero'):
    """P, Q 사이 배 nloops개 정상파. (나) second='zero' 변위 0, 'flip' 뒤집힘"""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.0, 1.25))
    for a, s, lab in ((a1, 1, '(가)'), (a2, 0 if second == 'zero' else -1, '(나)')):
        a.set_axis_off(); a.set_aspect('equal')
        L = 3.0; x = np.linspace(0, L, 400)
        a.plot(x, s * 0.42 * np.sin(nloops * np.pi * x / L), 'k', lw=1.2)
        if s: dashed(a, [0, L], [0, 0], c='0.4', lw=0.6)
        dot(a, 0, 0); dot(a, L, 0)
        T(a, -0.18, 0.12, 'P', fontsize=9); T(a, L + 0.18, 0.12, 'Q', fontsize=9)
        dim(a, 0, -0.72, L, -0.72, M('L'), off=(0, -0.2))
        T(a, L / 2, -1.35, lab, fontsize=10)
        if a is a1:
            xm = L / (2 * nloops)
            arrow(a, xm, 0.0, xm, 0.42, style='<|-|>', ms=5, lw=0.7); T(a, xm + 0.08, 0.66, M('2A'), fontsize=8.5)
        a.set_xlim(-0.35, 3.35); a.set_ylim(-1.55, 0.9)
    save(fig, name)

def tube_env(ax, x0, y0, Ln, lam, closed_right=False, h=0.5, a=0.19, phase_open_left=True):
    tube_h(ax, x0, y0, Ln, h, closed_right=closed_right)
    x = np.linspace(0, Ln, 300); yy = a * np.cos(2 * np.pi * x / lam)
    ax.plot(x0 + x, y0 + yy, 'k', lw=0.9); ax.plot(x0 + x, y0 - yy, 'k', lw=0.9, ls=(0, (3, 2)))

def interference(name, P=None, Q=None, R=None):
    fig, ax = new(2.9, 2.5)
    S1, S2 = (-1.0, 0), (1.0, 0)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.add_patch(Rectangle((-2.6, -2.05), 5.2, 4.1, fc='none', ec='k', lw=0.6))
    clip = Rectangle((-2.6, -2.05), 5.2, 4.1, transform=ax.transData)
    for (cx, cy) in (S1, S2):
        for k in range(4):
            for r, ls in ((k + 0.25, '-'), (k + 0.75, (0, (3, 2)))):
                ln, = ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color='k', lw=0.8, ls=ls); ln.set_clip_path(clip)
        ax.plot([cx], [cy], 'o', color='k', ms=3.5)
    bb = dict(fc='white', ec='none', pad=0.5)
    T(ax, S1[0] - 0.05, -0.52, M('S_1'), fontsize=9, bbox=bb); T(ax, S2[0] + 0.05, -0.52, M('S_2'), fontsize=9, bbox=bb)
    for p, l, off in ((P, 'P', (0.22, 0.12)), (Q, 'Q', (0.24, 0.0)), (R, 'R', (0.24, -0.1))):
        if p: ax.plot(*p, 'o', color='k', ms=4.5, zorder=6); T(ax, p[0] + off[0], p[1] + off[1], l, fontsize=9, bbox=WB)
    ax.set_xlim(-2.65, 2.65); ax.set_ylim(-2.1, 2.1); save(fig, name)

def car(ax, x0, y0=0, s=1.0, lab='', siren=False, right=True):
    k = s
    body = [[0, 0.12], [1.5, 0.12], [1.5, 0.45], [1.15, 0.47], [0.95, 0.72], [0.35, 0.72], [0.2, 0.47], [0, 0.45]]
    if not right: body = [[1.5 - x, y] for x, y in body]
    ax.add_patch(Polygon([[x0 + k * x, y0 + k * y] for x, y in body], fc='white', ec='k', lw=0.9))
    if siren: ax.add_patch(Rectangle((x0 + k * 0.62, y0 + k * 0.72), 0.22 * k, 0.1 * k, fc='0.4', ec='k', lw=0.6))
    for cx in (0.35, 1.18): ax.add_patch(Circle((x0 + k * cx, y0 + k * 0.12), 0.12 * k, fc='0.3', ec='k', lw=0.6))
    if lab: T(ax, x0 + k * 0.75, y0 + k * 0.3, lab, fontsize=7.5)

def bike(ax, x0, lab='철수'):
    for cx in (x0, x0 + 0.65): ax.add_patch(Circle((cx, 0.17), 0.17, fc='none', ec='k', lw=0.9))
    ax.plot([x0, x0 + 0.3, x0 + 0.65], [0.17, 0.42, 0.17], 'k', lw=0.9)
    ax.plot([x0 + 0.3, x0 + 0.35], [0.42, 0.72], 'k', lw=1.1); ax.add_patch(Circle((x0 + 0.37, 0.84), 0.1, fc='white', ec='k', lw=0.9))
    ax.plot([x0 + 0.35, x0 + 0.6], [0.62, 0.5], 'k', lw=0.9)
    T(ax, x0 + 0.35, 1.05, lab, fontsize=8)

def springs_two(ax, names, y_gap=1.25, xe=1.5, stretch=0.0):
    for i, name in enumerate(names):
        y0 = y_gap * (len(names) - 1 - i)
        ax.plot([0, 2.9], [y0, y0], 'k', lw=1)
        ax.add_patch(Rectangle((-0.12, y0), 0.12, 0.7, fc='white', ec='k', hatch='////', lw=0.6))
        spring(ax, 0, xe + stretch - 0.22, y0 + 0.22, n=7, amp=0.08)
        ax.add_patch(Rectangle((xe + stretch - 0.22, y0), 0.44, 0.44, fc='0.75', ec='k', lw=0.8)); T(ax, xe + stretch, y0 + 0.22, name, fontsize=8)
