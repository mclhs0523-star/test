# 하프_1회차 그림 (h1_01~h1_12, 9번 없음). 사용법: MOCK_FIGS=그림폴더 python figs.py [h1_01 ...]
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figkit import *

def h1_01(): engine('h1_01', '고열원', '저열원', '9Q', '7Q', 'W')

# 2. (가) A→B 부피 일정, B→C 등온 압축(부피 2/3배) / (나) 모래 피스톤
def h1_02():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.3, 1.9), gridspec_kw={'width_ratios': [1.15, 1]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1
    axes(ax, 3.3, 3.0, '부피', '압력')
    V2, V1, P1, P2 = 2.4, 1.6, 0.6, 1.4
    seg(ax, V2, P1, V2, P2, frac=0.6)
    v = np.linspace(V2, V1, 200); curve(ax, v, P2 * V2 / v, 0.5)
    dot(ax, V2, P1, 'A', 0.17, -0.05, fontsize=9); dot(ax, V2, P2, 'B', 0.17, 0.08, fontsize=9); dot(ax, V1, P2 * V2 / V1, 'C', -0.05, 0.2, fontsize=9)
    T(ax, 1.6, -0.62, '(가)', fontsize=10)
    ax.set_xlim(-0.35, 3.4); ax.set_ylim(-0.8, 3.0)
    ax = a2; ax.set_aspect('equal')
    x0, w, H = 0.3, 1.6, 2.0
    ax.plot([x0, x0, x0 + w, x0 + w], [H, 0, 0, H], 'k', lw=1.6)
    yp = 1.05
    ax.add_patch(Rectangle((x0 + 0.03, yp), w - 0.06, 0.16, fc='0.55', ec='k', lw=0.8))
    ax.add_patch(Polygon([[x0 + 0.25, yp + 0.16], [x0 + w / 2, yp + 0.62], [x0 + w - 0.25, yp + 0.16]], fc='#d9c38c', ec='k', lw=0.7))
    T(ax, x0 + w / 2, yp + 0.3, '모래', fontsize=7.5)
    gasdots(ax, x0, 0, w, yp, n=16, seed=3)
    arrow(ax, x0 + w + 0.3, yp + 0.55, x0 + w + 0.3, yp - 0.05, ms=8, lw=0.9)
    T(ax, x0 + w / 2, -0.62, '(나)', fontsize=10)
    ax.set_xlim(0, 2.6); ax.set_ylim(-0.8, 2.2)
    save(fig, 'h1_02')

# 3. 정지한 측정기 S를 향해 다가오는 음원
def h1_03():
    fig, ax = new(3.2, 1.25)
    ax.plot([-0.3, 4.3], [0, 0], 'k', lw=1.2)
    speaker(ax, 0.55, 0.55, s=0.6); T(ax, 0.5, 1.12, '음원', fontsize=8.5)
    soundarcs(ax, 0.85, 0.55, right=True, r0=0.15, dr=0.12)
    arrow(ax, 1.55, 0.3, 2.3, 0.3, ms=10); T(ax, 1.92, 0.5, '등속도', fontsize=7.5)
    detector(ax, 3.6, 0, 0.95, 'S')
    ax.set_xlim(-0.35, 4.35); ax.set_ylim(-0.1, 1.3); save(fig, 'h1_03')

def h1_04(): meet_waves('h1_04', 10, 4, [-15, -10, -5, 5, 10, 15], [2, 4, 6, 8])

def h1_05():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.4, 1.6))
    for a in (a1, a2): a.set_axis_off()
    yt_panel(a1, 2, 3, 6, [1, 2, 3, 4, 5, 6], '변위(cm)', '(가) A'); a1.set_xlim(-0.9, 7.9); a1.set_ylim(-3.7, 2.9)
    yt_panel(a2, 2, 5, 10, [2, 4, 6, 8, 10], '변위(cm)', '(나) B'); a2.set_xlim(-1.5, 13.2); a2.set_ylim(-3.7, 2.9)
    save(fig, 'h1_05')

# 6. 부피–절대 온도: A(T0,V0) → B(2T0,2V0) → C(T0,2V0) → A
def h1_06():
    fig, ax = new(2.4, 2.2, eq=False)
    axes(ax, 3.4, 3.3, '', '부피'); T(ax, 3.45, 0, '절대 온도', fontsize=9, ha='left')
    u = 1.25; A = (u, u); B = (2 * u, 2 * u); C = (u, 2 * u)
    dashed(ax, [0, u], [0, u], c='0.5')
    seg(ax, *A, *B, frac=0.55); seg(ax, *B, *C, frac=0.55); seg(ax, *C, *A, frac=0.55)
    pts(ax, dict(A=(*A, 0.17, -0.12), B=(*B, 0.15, 0.12), C=(*C, -0.17, 0.1)))
    dashed(ax, [2 * u, 2 * u], [0, 2 * u], c='0.6', lw=0.5); dashed(ax, [0, u], [u, u], c='0.6', lw=0.5)
    lab_x(ax, u, 'T_0'); lab_x(ax, 2 * u, '2T_0'); lab_y(ax, u, 'V_0'); lab_y(ax, 2 * u, '2V_0')
    ax.set_xlim(-0.55, 4.4); ax.set_ylim(-0.45, 3.35); save(fig, 'h1_06')

def h1_07(): pv_fig('h1_07', lambda ax: two_iso(ax, 2.2, 2 / 3, V1=0.75, Th=2.6, roman=False, labels='ABCD'))

# 8. 닫힌 관 A(L) ← 음원 → 열린 관 B(L)
def h1_08():
    fig, ax = new(4.0, 1.25)
    tube_h(ax, 0, 0.4, 1.3, 0.45, closed_left=True); T(ax, 0.65, 0.85, 'A', fontsize=10)
    dim(ax, 0, -0.05, 1.3, -0.05, M('L'), off=(0, -0.18), fs=9)
    speaker(ax, 1.95, 0.4, s=0.5, right=True); T(ax, 1.9, 0.88, '음원', fontsize=8)
    arrow(ax, 1.8, 0.0, 2.35, 0.0, ms=8, lw=0.9); T(ax, 2.45, 0.0, M('v_s'), fontsize=9, ha='left')
    tube_h(ax, 3.0, 0.4, 1.3, 0.45); T(ax, 3.65, 0.85, 'B', fontsize=10)
    dim(ax, 3.0, -0.05, 4.3, -0.05, M('L'), off=(0, -0.18), fs=9)
    ax.set_xlim(-0.15, 4.4); ax.set_ylim(-0.4, 1.05); save(fig, 'h1_08')

# 10. (가) A(2v)가 B(v)를 뒤따름 / (나) C(v)가 D(2v)를 뒤따름
def h1_10():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 1.7))
    for a, (n1, v1), (n2, v2), lab in ((a1, ('A', '2v'), ('B', 'v'), '(가)'), (a2, ('C', 'v'), ('D', '2v'), '(나)')):
        a.set_axis_off(); a.set_aspect('equal')
        for x, n, v in ((0.8, n1, v1), (3.0, n2, v2)):
            plane(a, x, 0.2, s=0.75)
            T(a, x - 0.1, -0.12, n, fontsize=8.5)
            arrow(a, x + 0.55, 0.22, x + 1.05, 0.22, ms=7, lw=0.9); T(a, x + 0.8, 0.45, M(v), fontsize=9)
        T(a, -0.25, 0.2, lab, fontsize=9.5, ha='right')
        a.set_xlim(-0.75, 4.2); a.set_ylim(-0.3, 0.6)
    save(fig, 'h1_10')

# 11. 천장–용수철–A(m)–실–B(2m), 늘어난 길이 L
def h1_11():
    fig, ax = new(2.0, 2.7)
    top = 3.5
    ax.add_patch(Rectangle((-0.7, top), 1.4, 0.15, fc='white', ec='k', hatch='////', lw=0.6)); ax.plot([-0.7, 0.7], [top, top], 'k', lw=1.1)
    yA = 1.45; ye = yA + 0.5
    ys = np.linspace(top, ye, 300); n = 10
    xs = 0.12 * np.sin(np.linspace(0, n * 2 * np.pi, 300)); xs[:15] = 0; xs[-15:] = 0
    ax.plot(xs, ys, 'k', lw=1)
    ax.add_patch(Rectangle((-0.3, yA - 0.05), 0.6, 0.55, fc='0.8', ec='k', lw=0.8)); T(ax, 0, yA + 0.22, 'A', fontsize=9)
    T(ax, -0.38, yA + 0.22, M('m'), fontsize=9, ha='right')
    ax.plot([0, 0], [yA - 0.05, 0.75], 'k', lw=0.8); T(ax, 0.08, 1.12, '실', fontsize=7.5, ha='left')
    ax.add_patch(Rectangle((-0.35, 0.05), 0.7, 0.7, fc='0.6', ec='k', lw=0.8)); T(ax, 0, 0.4, 'B', fontsize=9)
    T(ax, -0.43, 0.4, M('2m'), fontsize=9, ha='right')
    yn = ye + 0.8
    dashed(ax, [0.2, 0.85], [yn, yn], c='0.4', lw=0.7); dashed(ax, [0.32, 0.85], [ye, ye], c='0.4', lw=0.7)
    arrow(ax, 0.72, yn, 0.72, ye, style='<|-|>', ms=5, lw=0.7); T(ax, 0.82, (yn + ye) / 2, M('L'), fontsize=9, ha='left')
    T(ax, 0.9, yn, '원래 길이', fontsize=6.5, ha='left')
    ax.set_xlim(-1.0, 1.75); ax.set_ylim(-0.05, 3.7); save(fig, 'h1_11')

# 12. (가) 벽에 고정된 줄, 진행파(진폭 10 cm), 벽에서 첫 번째 배 B / (나) B의 변위–시간
def h1_12():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.6, 1.6), gridspec_kw={'width_ratios': [1.05, 1]})
    for a in (a1, a2): a.set_axis_off()
    ax = a1; ax.set_aspect('equal')
    lam = 1.6; Lw = 3.2
    x = np.linspace(0, Lw, 400); ax.plot(x, 0.35 * np.sin(2 * np.pi * x / lam), 'k', lw=1.1)
    ax.add_patch(Rectangle((Lw, -0.75), 0.15, 1.5, fc='white', ec='k', hatch='////', lw=0.6)); ax.plot([Lw, Lw], [-0.75, 0.75], 'k', lw=1.1)
    T(ax, Lw + 0.08, 0.95, '벽', fontsize=8)
    dashed(ax, [0, Lw], [0, 0], c='0.6', lw=0.5)
    xb = Lw - lam / 4; ax.plot([xb], [0], 'o', ms=4, color='k', zorder=6); T(ax, xb, 0.18, 'B', fontsize=9, va='bottom', bbox=WB)
    arrow(ax, 0.3, 0.75, 1.1, 0.75, ms=7, lw=0.9); T(ax, 0.7, 0.98, '진행 방향', fontsize=7)
    T(ax, Lw / 2, -1.05, '(가)', fontsize=10)
    ax.set_xlim(-0.1, Lw + 0.3); ax.set_ylim(-1.25, 1.15)
    yt_panel(a2, 2, 4, 8, [1, 2, 3, 4, 5, 6, 7, 8], '변위(cm)', '(나)', ytick=('20', '-20'))
    a2.set_xlim(-1.5, 10.6); a2.set_ylim(-3.7, 2.9)
    save(fig, 'h1_12')

ALL = [h1_01, h1_02, h1_03, h1_04, h1_05, h1_06, h1_07, h1_08, h1_10, h1_11, h1_12]
if __name__ == '__main__':
    run(ALL, sys.argv[1:])
