# 단진동 30문항 그림 (s_01~s_30). 사용법: MOCK_FIGS=그림폴더 python figs.py [s_01 ...]
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figkit import *
PI = math.pi

def tick_x(ax, x, lab, fs=7.5, below=True):
    ax.plot([x, x], [-0.04, 0.04], 'k', lw=0.6)
    T(ax, x, -0.1 if below else 0.1, lab, fontsize=fs, va='top' if below else 'bottom', bbox=WB)

def tick_y(ax, y, lab, fs=7.5, x0=0):
    ax.plot([x0 - 0.04, x0 + 0.04], [y, y], 'k', lw=0.6)
    T(ax, x0 - 0.07, y, lab, fontsize=fs, ha='right')

def tframe(ax, W, xl, yl, lo=-1.35, hi=1.45):
    arrow(ax, 0, 0, W, 0); arrow(ax, 0, lo, 0, hi)
    T(ax, W + 0.05, 0, xl, fontsize=8, ha='left')
    T(ax, 0.07, hi, yl, fontsize=8, ha='left', va='top')
    T(ax, -0.05, -0.05, '0', fontsize=7.5, ha='right', va='top')

def tplot(ax, f, tmax, W, amp, **k):
    t = np.linspace(0, tmax, 500); ax.plot(t / tmax * W, np.array([f(x) for x in t]) / amp, 'k', lw=k.get('lw', 1.1), ls=k.get('ls', '-'))

def guide(ax, x, y):
    dashed(ax, [0, x], [y, y], c='0.45', lw=0.6); dashed(ax, [x, x], [0, y], c='0.45', lw=0.6)

def xframe(ax, W, H, xl, yl, lo=None):
    arrow(ax, -W, 0, W, 0); arrow(ax, 0, -H if lo is None else lo, 0, H)
    T(ax, W + 0.05, 0, xl, fontsize=8, ha='left'); T(ax, 0.07, H, yl, fontsize=8, ha='left', va='top')

def wall(ax, x, y0, h, right=False):
    ax.add_patch(Rectangle((x if right else x - 0.12, y0), 0.12, h, fc='white', ec='k', hatch='////', lw=0.6))

def floor(ax, x1, x2, y=0):
    ax.plot([x1, x2], [y, y], 'k', lw=1)
    ax.add_patch(Rectangle((x1, y - 0.1), x2 - x1, 0.1, fc='white', ec='none', hatch='////', lw=0.4))

def block(ax, x, y, w=0.44, h=0.44, lab='', fc='0.75', fs=8):
    ax.add_patch(Rectangle((x - w / 2, y), w, h, fc=fc, ec='k', lw=0.8))
    if lab: T(ax, x, y + h / 2, lab, fontsize=fs)

def vspring(ax, x, y1, y2, n=7, amp=0.09, lw=1):
    ys = np.linspace(y1, y2, 2 * n + 1); xs = [x] + [x + (amp if i % 2 else -amp) for i in range(1, 2 * n)] + [x]
    ax.plot(xs, ys, 'k', lw=lw)

def ceiling(ax, x1, x2, y):
    ax.plot([x1, x2], [y, y], 'k', lw=1); ax.add_patch(Rectangle((x1, y), x2 - x1, 0.1, fc='white', ec='none', hatch='////', lw=0.4))

def clay(ax, x, y, r=0.14, lab=''):
    ax.add_patch(Circle((x, y), r, fc='#c9a77c', ec='k', lw=0.8))
    if lab: T(ax, x + r + 0.1, y, lab, fontsize=8, ha='left')

def pair(w=4.5, h=1.8, ratios=(1, 1)):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(w, h), gridspec_kw={'width_ratios': list(ratios)})
    for a in (a1, a2): a.set_axis_off()
    return fig, a1, a2

# 1. 위치–시간
def s_01():
    fig, ax = new(2.9, 1.6, eq=False); W = 3.0
    tframe(ax, W * 1.08, M('t') + '(s)', M('x') + '(m)')
    tplot(ax, lambda t: 0.1 * math.cos(PI * t), 2.5, W, 0.1)
    for t, l in ((0.5, '0.5'), (1, '1'), (1.5, '1.5'), (2, '2')): tick_x(ax, t / 2.5 * W, l)
    tick_y(ax, 1, '0.1'); tick_y(ax, -1, '-0.1'); guide(ax, 1 / 2.5 * W, -1)
    ax.set_xlim(-0.45, W * 1.3); ax.set_ylim(-1.5, 1.5); save(fig, 's_01')

# 2. 속도–시간
def s_02():
    fig, ax = new(2.9, 1.6, eq=False); W = 3.0; tm = 0.9 * PI
    tframe(ax, W * 1.08, M('t') + '(s)', M('v') + '(m/s)')
    tplot(ax, lambda t: 0.4 * math.sin(5 * t), tm, W, 0.4)
    for t, l in ((0.2, '0.2\\pi'), (0.4, '0.4\\pi'), (0.6, '0.6\\pi'), (0.8, '0.8\\pi')): tick_x(ax, t * PI / tm * W, M(l))
    tick_y(ax, 1, '0.4'); tick_y(ax, -1, '-0.4'); guide(ax, 0.1 * PI / tm * W, 1)
    ax.set_xlim(-0.45, W * 1.35); ax.set_ylim(-1.5, 1.5); save(fig, 's_02')

# 3. 가속도–위치
def s_03():
    fig, ax = new(2.3, 1.9, eq=False)
    xframe(ax, 1.5, 1.4, M('x') + '(m)', M('a') + '(m/s' + M('^2') + ')')
    ax.plot([-1, 1], [1, -1], 'k', lw=1.2)
    guide(ax, -1, 1); guide(ax, 1, -1)
    T(ax, -1, -0.1, '-0.1', fontsize=7.5, va='top', bbox=WB); T(ax, 1, 0.1, '0.1', fontsize=7.5, va='bottom', bbox=WB)
    T(ax, 0.1, 1, '2.5', fontsize=7.5, ha='left'); T(ax, -0.1, -1, '-2.5', fontsize=7.5, ha='right')
    ax.set_xlim(-1.75, 2.15); ax.set_ylim(-1.5, 1.5); save(fig, 's_03')

# 4. K, U – 위치
def s_04():
    fig, ax = new(2.5, 1.7, eq=False)
    arrow(ax, -1.45, 0, 1.5, 0); arrow(ax, 0, 0, 0, 1.4)
    T(ax, 1.55, 0, M('x'), fontsize=9, ha='left'); T(ax, 0.07, 1.4, '에너지', fontsize=7.5, ha='left', va='top')
    x = np.linspace(-1, 1, 300)
    ax.plot(x, x ** 2, 'k', lw=1.2); ax.plot(x, 1 - x ** 2, 'k', lw=1.2, ls=(0, (4, 2)))
    dashed(ax, [-1, 1], [1, 1], c='0.45', lw=0.6)
    T(ax, -1, -0.07, M('-A'), fontsize=8, va='top'); T(ax, 1, -0.07, M('A'), fontsize=8, va='top'); T(ax, -0.06, -0.07, '0', fontsize=7.5, ha='right', va='top')
    T(ax, 1.08, 1.0, M('E'), fontsize=8.5, ha='left')
    T(ax, 0.92, 0.6, M('U'), fontsize=8.5, ha='left', bbox=WB); T(ax, 0.3, 0.97, M('K'), fontsize=8.5, va='bottom', bbox=WB)
    ax.set_xlim(-1.5, 1.8); ax.set_ylim(-0.25, 1.45); save(fig, 's_04')

# 6. 힘–위치
def s_06():
    fig, ax = new(2.3, 1.9, eq=False)
    xframe(ax, 1.5, 1.4, M('x') + '(m)', M('F') + '(N)')
    ax.plot([-1, 1], [1, -1], 'k', lw=1.2)
    guide(ax, -1, 1); guide(ax, 1, -1)
    T(ax, -1, -0.1, '-0.2', fontsize=7.5, va='top', bbox=WB); T(ax, 1, 0.1, '0.2', fontsize=7.5, va='bottom', bbox=WB)
    T(ax, 0.1, 1, '8', fontsize=7.5, ha='left'); T(ax, -0.1, -1, '-8', fontsize=7.5, ha='right')
    ax.set_xlim(-1.75, 2.0); ax.set_ylim(-1.5, 1.5); save(fig, 's_06')

# 7. A, B 위치–시간
def s_07():
    fig, ax = new(2.9, 1.7, eq=False); W = 3.0; tm = 2.2
    tframe(ax, W * 1.08, M('t'), M('x'))
    tplot(ax, lambda t: 2 * math.sin(2 * PI * t), tm, W, 2)
    tplot(ax, lambda t: math.sin(PI * t), tm, W, 2, ls=(0, (4, 2)))
    for t, l in ((1, 'T_0'), (2, '2T_0')): tick_x(ax, t / tm * W, M(l))
    for y, l in ((1, '2d'), (0.5, 'd'), (-0.5, '-d'), (-1, '-2d')): tick_y(ax, y, M(l))
    T(ax, 0.25 / tm * W, 1.12, 'A', fontsize=8.5, va='bottom'); T(ax, 0.62 / tm * W, 0.62, 'B', fontsize=8.5, va='bottom', bbox=WB)
    ax.set_xlim(-0.5, W * 1.3); ax.set_ylim(-1.45, 1.5); save(fig, 's_07')

# 9. 천장 용수철: 늘어남 0.1 m, 0.05 m 더 당김
def s_09():
    fig, ax = new(2.2, 2.3)
    ceiling(ax, -0.6, 0.6, 3.0)
    vspring(ax, 0, 3.0, 1.15, n=8)
    block(ax, 0, 0.71, lab='')
    dashed(ax, [-0.9, 1.6], [2.2, 2.2], c='0.4', lw=0.6); T(ax, -0.95, 2.2, '원래 길이', fontsize=7, ha='right')
    dashed(ax, [-0.9, 1.6], [1.15, 1.15], c='0.4', lw=0.6); T(ax, -0.95, 1.15, '평형점', fontsize=7, ha='right')
    dashed(ax, [-0.9, 1.6], [0.6, 0.6], c='0.4', lw=0.6); T(ax, -0.95, 0.6, '놓는 곳', fontsize=7, ha='right')
    dim(ax, 1.35, 2.2, 1.35, 1.15, '0.1 m', off=(0.38, 0), fs=7.5)
    dim(ax, 1.35, 1.15, 1.35, 0.6, '0.05 m', off=(0.42, 0), fs=7.5)
    ax.set_xlim(-2.0, 2.3); ax.set_ylim(0.4, 3.2); save(fig, 's_09')

# 10. U–x
def s_10():
    fig, ax = new(2.4, 1.8, eq=False)
    arrow(ax, -1.45, 0, 1.5, 0); arrow(ax, 0, 0, 0, 1.4)
    T(ax, 1.55, 0, M('x') + '(m)', fontsize=8, ha='left'); T(ax, 0.07, 1.4, M('U') + '(J)', fontsize=8, ha='left', va='top')
    x = np.linspace(-1.2, 1.2, 300); ax.plot(x, x ** 2 * 0.85, 'k', lw=1.2)
    guide(ax, 1, 0.85); dashed(ax, [-1, 0], [0.85, 0.85], c='0.45', lw=0.6); dashed(ax, [-1, -1], [0, 0.85], c='0.45', lw=0.6)
    T(ax, 1, -0.07, '0.1', fontsize=7.5, va='top'); T(ax, -1, -0.07, '-0.1', fontsize=7.5, va='top'); T(ax, -0.06, -0.07, '0', fontsize=7.5, ha='right', va='top')
    T(ax, 0.1, 0.9, '0.5', fontsize=7.5, ha='left', va='bottom')
    ax.set_xlim(-1.5, 2.0); ax.set_ylim(-0.25, 1.45); save(fig, 's_10')

# 11. 두 물체 속도–위치 타원
def s_11():
    fig, ax = new(2.6, 1.9, eq=False)
    arrow(ax, -1.45, 0, 1.5, 0); arrow(ax, 0, -1.4, 0, 1.45)
    th = np.linspace(0, 2 * PI, 400)
    ax.plot(0.6 * np.cos(th), np.sin(th), 'k', lw=1.1); ax.plot(1.2 * np.cos(th), np.sin(th), 'k', lw=1.1, ls=(0, (4, 2)))
    for xv, l in ((-1.2, '-0.2'), (-0.6, '-0.1'), (0.6, '0.1'), (1.2, '0.2')):
        ax.plot([xv, xv], [-0.04, 0.04], 'k', lw=0.6); T(ax, xv + (0.13 if xv > 0 else -0.13), -0.08, l, fontsize=7, va='top', bbox=WB)
    T(ax, -0.07, 1.0, '1', fontsize=7.5, ha='right', va='bottom'); T(ax, -0.07, -1.0, '-1', fontsize=7.5, ha='right', va='top')
    T(ax, 0.28, 0.32, 'A', fontsize=8.5, bbox=WB); T(ax, 1.08, 0.72, 'B', fontsize=8.5, bbox=WB)
    T(ax, 1.55, 0, M('x') + '(m)', fontsize=8, ha='left'); T(ax, 0.07, 1.45, M('v') + '(m/s)', fontsize=8, ha='left', va='top')
    ax.set_xlim(-1.6, 2.1); ax.set_ylim(-1.5, 1.5); save(fig, 's_11')

# 12. (가) A 위치–시간, (나) B 속도–시간
def s_12():
    fig, a1, a2 = pair(4.6, 1.7); W = 2.4
    for ax, f, tm, amp, ticks, yl, ylab, lab in (
        (a1, lambda t: 0.2 * math.cos(5 * t), 0.5 * PI, 0.2, ((0.2, '0.2\\pi'), (0.4, '0.4\\pi')), ('0.2', '-0.2'), M('x') + '(m)', '(가)'),
        (a2, lambda t: 0.6 * math.sin(2.5 * t), 1.0 * PI, 0.6, ((0.4, '0.4\\pi'), (0.8, '0.8\\pi')), ('0.6', '-0.6'), M('v') + '(m/s)', '(나)')):
        tframe(ax, W * 1.1, M('t') + '(s)', ylab)
        tplot(ax, f, tm, W, amp)
        for t, l in ticks: tick_x(ax, t * PI / tm * W, M(l))
        tick_y(ax, 1, yl[0]); tick_y(ax, -1, yl[1])
        T(ax, W * 0.55, -1.85, lab, fontsize=10)
        ax.set_xlim(-0.5, W * 1.42); ax.set_ylim(-2.05, 1.5)
    save(fig, 's_12')

# 13. 운동 에너지–시간
def s_13():
    fig, ax = new(2.9, 1.4, eq=False); W = 3.0; tm = 0.22 * PI
    arrow(ax, 0, 0, W * 1.08, 0); arrow(ax, 0, 0, 0, 1.4)
    T(ax, W * 1.08 + 0.05, 0, M('t') + '(s)', fontsize=8, ha='left'); T(ax, 0.07, 1.4, M('K') + '(J)', fontsize=8, ha='left', va='top')
    T(ax, -0.05, -0.05, '0', fontsize=7.5, ha='right', va='top')
    tplot(ax, lambda t: math.cos(10 * t) ** 2, tm, W, 1)
    for t, l in ((0.05, '0.05\\pi'), (0.1, '0.1\\pi'), (0.15, '0.15\\pi'), (0.2, '0.2\\pi')): tick_x(ax, t * PI / tm * W, M(l))
    tick_y(ax, 1, '0.4'); dashed(ax, [0, 0.2 * PI / tm * W], [1, 1], c='0.45', lw=0.6)
    ax.set_xlim(-0.45, W * 1.32); ax.set_ylim(-0.4, 1.45); save(fig, 's_13')

# 14. 가속도–시간
def s_14():
    fig, ax = new(2.9, 1.6, eq=False); W = 3.0; tm = 0.6 * PI
    tframe(ax, W * 1.08, M('t') + '(s)', M('a') + '(m/s' + M('^2') + ')')
    tplot(ax, lambda t: -8 * math.cos(4 * t), tm, W, 8)
    for t, l in ((0.25, '0.25\\pi'), (0.5, '0.5\\pi')): tick_x(ax, t * PI / tm * W, M(l), below=False)
    tick_y(ax, 1, '8'); tick_y(ax, -1, '-8'); guide(ax, 0.25 * PI / tm * W, 1)
    ax.set_xlim(-0.45, W * 1.35); ax.set_ylim(-1.5, 1.5); save(fig, 's_14')

# 16·25. 수평 용수철 + 위에서 떨어뜨리는 점토
def drop_setup(name, xb, show_half=False):
    fig, ax = new(2.9, 1.45)
    floor(ax, -0.15, 3.3); wall(ax, 0, 0, 0.75)
    spring(ax, 0, xb - 0.25, 0.25, n=8, amp=0.08)
    block(ax, xb, 0, w=0.5, h=0.5, lab=M('m'), fs=8.5)
    clay(ax, xb, 1.05, lab='점토(' + M('m') + ')'); arrow(ax, xb, 0.88, xb, 0.6, ms=7, lw=0.8)
    arrow(ax, xb + 0.3, 0.25, xb + 0.75, 0.25, ms=8, lw=1.0)
    x0 = 1.3 if show_half else xb
    dashed(ax, [x0, x0], [-0.1, 1.25], c='0.4', lw=0.6); T(ax, x0, -0.25, '평형점', fontsize=7)
    if show_half:
        dim(ax, x0, 1.3, xb, 1.3, M('A/2'), off=(0, 0.17), fs=8.5)
        T(ax, xb + 0.55, 0.38, '오른쪽으로 운동', fontsize=6.5, ha='left', va='bottom')
    ax.set_xlim(-0.2, 3.4); ax.set_ylim(-0.4, 1.65 if show_half else 1.35); save(fig, name)

def s_16(): drop_setup('s_16', 1.5)
def s_25(): drop_setup('s_25', 2.0, show_half=True)

# 17. (가) 위치–시간, (나) U–x
def s_17():
    fig, a1, a2 = pair(4.6, 1.75, (1.25, 1)); W = 2.4; tm = 0.25 * PI
    ax = a1; tframe(ax, W * 1.1, M('t') + '(s)', M('x') + '(m)')
    tplot(ax, lambda t: 0.1 * math.cos(10 * t), tm, W, 0.1)
    for t, l in ((0.1, '0.1\\pi'), (0.2, '0.2\\pi')): tick_x(ax, t * PI / tm * W, M(l))
    tick_y(ax, 1, '0.1'); tick_y(ax, -1, '-0.1'); T(ax, W * 0.55, -1.85, '(가)', fontsize=10)
    ax.set_xlim(-0.55, W * 1.42); ax.set_ylim(-2.05, 1.5)
    ax = a2
    arrow(ax, -1.4, 0, 1.45, 0); arrow(ax, 0, 0, 0, 1.4)
    T(ax, 1.5, 0, M('x') + '(m)', fontsize=7.5, ha='left'); T(ax, 0.07, 1.4, M('U') + '(J)', fontsize=7.5, ha='left', va='top')
    x = np.linspace(-1, 1, 300); ax.plot(x, x ** 2, 'k', lw=1.2)
    dashed(ax, [-1, 1], [1, 1], c='0.45', lw=0.6); dashed(ax, [1, 1], [0, 1], c='0.45', lw=0.6); dashed(ax, [-1, -1], [0, 1], c='0.45', lw=0.6)
    T(ax, 1, -0.07, '0.1', fontsize=7.5, va='top'); T(ax, -1, -0.07, '-0.1', fontsize=7.5, va='top'); T(ax, -0.1, 1.04, '0.5', fontsize=7.5, ha='right', va='bottom')
    T(ax, 0, -0.85, '(나)', fontsize=10); ax.set_xlim(-1.5, 2.1); ax.set_ylim(-1.0, 1.45)
    save(fig, 's_17')

# 18. 주기 2 s, 3 s 위치–시간
def s_18():
    fig, ax = new(3.2, 1.6, eq=False); W = 3.3; tm = 6.4
    tframe(ax, W * 1.06, M('t') + '(s)', M('x'))
    tplot(ax, lambda t: math.cos(PI * t), tm, W, 1)
    tplot(ax, lambda t: math.cos(2 * PI * t / 3), tm, W, 1, ls=(0, (4, 2)))
    for t in range(1, 7): tick_x(ax, t / tm * W, str(t))
    tick_y(ax, 1, M('x_0')); tick_y(ax, -1, M('-x_0'))
    T(ax, 2 / tm * W, 1.08, 'A', fontsize=8.5, va='bottom'); T(ax, 3 / tm * W, 1.08, 'B', fontsize=8.5, va='bottom')
    ax.set_xlim(-0.5, W * 1.25); ax.set_ylim(-1.45, 1.5); save(fig, 's_18')

# 19. (가) 천장 용수철 원래 길이에서 놓음, (나) K–x
def s_19():
    fig, a1, a2 = pair(4.3, 1.9, (0.8, 1.2))
    ax = a1; ax.set_aspect('equal')
    ceiling(ax, -0.5, 0.5, 2.6); vspring(ax, 0, 2.6, 1.3, n=6); block(ax, 0, 0.86, lab=M('m'), fs=8.5)
    T(ax, 0, 0.35, '(가)', fontsize=10); ax.set_xlim(-0.9, 1.3); ax.set_ylim(0.1, 2.8)
    ax = a2
    arrow(ax, 0, 0, 2.45, 0); arrow(ax, 0, 0, 0, 1.4)
    T(ax, 2.5, 0, M('x'), fontsize=9, ha='left'); T(ax, 0.07, 1.4, M('K'), fontsize=9, ha='left', va='top')
    x = np.linspace(0, 2, 300); ax.plot(x, 1 - (x - 1) ** 2, 'k', lw=1.2)
    guide(ax, 1, 1); T(ax, -0.07, 1, M('K_0'), fontsize=8.5, ha='right')
    T(ax, 1, -0.07, M('d'), fontsize=8.5, va='top'); T(ax, 2, -0.07, M('2d'), fontsize=8.5, va='top'); T(ax, -0.06, -0.07, '0', fontsize=7.5, ha='right', va='top')
    T(ax, 1.1, -0.6, '(나)', fontsize=10); ax.set_xlim(-0.4, 2.8); ax.set_ylim(-0.8, 1.45)
    save(fig, 's_19')

# 20. K, U – 시간
def s_20():
    fig, ax = new(2.9, 1.4, eq=False); W = 3.0; tm = 1.1
    arrow(ax, 0, 0, W * 1.08, 0); arrow(ax, 0, 0, 0, 1.4)
    T(ax, W * 1.08 + 0.05, 0, M('t'), fontsize=9, ha='left'); T(ax, 0.07, 1.4, '에너지', fontsize=7.5, ha='left', va='top')
    T(ax, -0.05, -0.05, '0', fontsize=7.5, ha='right', va='top')
    tplot(ax, lambda t: math.cos(2 * PI * t) ** 2, tm, W, 1)
    tplot(ax, lambda t: math.sin(2 * PI * t) ** 2, tm, W, 1, ls=(0, (4, 2)))
    t1 = 1 / 6; x1 = t1 / tm * W
    dashed(ax, [x1, x1], [0, 1.05], c='0.45', lw=0.6); tick_x(ax, x1, M('t_1'))
    tick_y(ax, 1, M('E')); dashed(ax, [0, W], [1, 1], c='0.45', lw=0.6)
    T(ax, 0.5 / tm * W, 1.04, M('U'), fontsize=8.5, va='bottom'); T(ax, 0.25 / tm * W, 1.04, M('K'), fontsize=8.5, va='bottom')
    ax.set_xlim(-0.4, W * 1.25); ax.set_ylim(-0.4, 1.45); save(fig, 's_20')

# 21. 압축된 용수철 + A, B 맞닿음
def s_21():
    fig, ax = new(2.9, 1.25)
    floor(ax, -0.15, 3.2); wall(ax, 0, 0, 0.7)
    xa = 1.0
    spring(ax, 0, xa - 0.22, 0.22, n=8, amp=0.08)
    block(ax, xa, 0, lab='A'); block(ax, xa + 0.22 + 0.3, 0, w=0.6, h=0.55, lab='B')
    T(ax, xa, 0.6, M('m'), fontsize=8); T(ax, xa + 0.52, 0.72, M('2m'), fontsize=8)
    xe = 1.8; dashed(ax, [xe - 0.22, xe - 0.22], [-0.1, 1.05], c='0.4', lw=0.6); T(ax, xe - 0.22, -0.25, '용수철 원래 길이일 때 A의 왼쪽 면', fontsize=6.5)
    dim(ax, xa - 0.22, 0.95, xe - 0.22, 0.95, M('d'), off=(0, 0.16), fs=8.5)
    ax.set_xlim(-0.2, 3.3); ax.set_ylim(-0.4, 1.3); save(fig, 's_21')

# 23. 천장 용수철 – A – 실 – B
def s_23():
    fig, ax = new(2.0, 2.4)
    ceiling(ax, -0.6, 0.6, 3.4)
    vspring(ax, 0, 3.4, 1.85, n=8)
    block(ax, 0, 1.41, lab='A'); T(ax, 0.35, 1.63, M('m'), fontsize=8.5, ha='left')
    ax.plot([0, 0], [1.41, 0.95], 'k', lw=0.8); T(ax, 0.08, 1.18, '실', fontsize=7, ha='left')
    block(ax, 0, 0.51, lab='B'); T(ax, 0.35, 0.73, M('m'), fontsize=8.5, ha='left')
    dashed(ax, [-0.6, 1.25], [2.85, 2.85], c='0.4', lw=0.6); T(ax, -0.65, 2.85, '원래 길이', fontsize=7, ha='right')
    dim(ax, 1.05, 2.85, 1.05, 1.85, M('2d'), off=(0.25, 0), fs=8.5)
    ax.set_xlim(-1.75, 1.6); ax.set_ylim(0.35, 3.6); save(fig, 's_23')

# 26. 벽–k–m–2k–벽
def s_26():
    fig, ax = new(3.0, 1.0)
    floor(ax, 0, 3.2); wall(ax, 0, 0, 0.7); wall(ax, 3.2, 0, 0.7, right=True)
    xb = 1.6
    spring(ax, 0, xb - 0.25, 0.25, n=7, amp=0.08); spring(ax, xb + 0.25, 3.2, 0.25, n=7, amp=0.08)
    block(ax, xb, 0, w=0.5, h=0.5, lab=M('m'), fs=8.5)
    T(ax, 0.68, 0.52, M('k'), fontsize=8.5); T(ax, 2.5, 0.52, M('2k'), fontsize=8.5)
    ax.set_xlim(-0.2, 3.4); ax.set_ylim(-0.15, 0.85); save(fig, 's_26')

# 27. 일정한 힘 F
def s_27():
    fig, ax = new(2.8, 1.0)
    floor(ax, -0.15, 3.0); wall(ax, 0, 0, 0.7)
    xb = 1.4
    spring(ax, 0, xb - 0.25, 0.25, n=8, amp=0.08); block(ax, xb, 0, w=0.5, h=0.5, lab=M('m'), fs=8.5)
    T(ax, 0.6, 0.52, M('k'), fontsize=8.5)
    arrow(ax, xb + 0.25, 0.25, xb + 1.05, 0.25, ms=10, lw=1.4); T(ax, xb + 0.75, 0.43, M('F'), fontsize=9)
    ax.set_xlim(-0.2, 3.1); ax.set_ylim(-0.15, 0.85); save(fig, 's_27')

# 28. 속도–시간 (T0/2에 점토가 붙음)
def s_28():
    fig, ax = new(3.1, 1.6, eq=False); W = 3.2; tm = 2.6
    tframe(ax, W * 1.06, M('t'), M('v'))
    def f(t):
        if t <= 0.5: return math.sin(2 * PI * t)
        return -0.5 * math.sin(PI * (t - 0.5))
    tplot(ax, f, tm, W, 1)
    for t, l in ((0.5, '\\frac{1}{2}T_0'), (1.5, '\\frac{3}{2}T_0'), (2.5, '\\frac{5}{2}T_0')): tick_x(ax, t / tm * W, M(l), below=False)
    tick_y(ax, 1, M('v_0')); tick_y(ax, -0.5, M('-\\frac{1}{2}v_0'))
    guide(ax, 0.25 / tm * W, 1); dashed(ax, [0, 1.0 / tm * W], [-0.5, -0.5], c='0.45', lw=0.6)
    ax.set_xlim(-0.6, W * 1.2); ax.set_ylim(-1.35, 1.5); save(fig, 's_28')

# 29. 단진동하는 음원과 관찰자
def s_29():
    fig, ax = new(3.4, 1.15)
    floor(ax, -0.15, 2.3); wall(ax, 0, 0, 0.7)
    xb = 1.1
    spring(ax, 0, xb - 0.25, 0.25, n=7, amp=0.08)
    block(ax, xb, 0, w=0.5, h=0.5); speaker(ax, xb + 0.12, 0.25, s=0.45)
    T(ax, xb, 0.75, '음원', fontsize=7.5)
    soundarcs(ax, xb + 0.35, 0.25, n=3, r0=0.15, dr=0.1)
    ax.plot([2.35, 2.75], [0.25, 0.25], 'k', lw=0.6, ls=(0, (1, 2)))
    detector(ax, 3.1, 0, s=0.75, lab='관찰자'); floor(ax, 2.85, 3.35)
    ax.set_xlim(-0.2, 3.45); ax.set_ylim(-0.15, 0.95); save(fig, 's_29')

# 30. 바닥 용수철 + 판 + 3d 위 점토
def s_30():
    fig, ax = new(2.1, 2.4)
    floor(ax, -0.8, 0.8)
    vspring(ax, 0, 0, 1.2, n=6, amp=0.12)
    ax.add_patch(Rectangle((-0.45, 1.2), 0.9, 0.14, fc='0.6', ec='k', lw=0.8)); T(ax, 0.55, 1.27, '판(' + M('m') + ')', fontsize=7.5, ha='left')
    clay(ax, 0, 2.9); T(ax, 0.22, 2.9, '점토(' + M('m') + ')', fontsize=7.5, ha='left')
    dashed(ax, [-1.0, 0.45], [1.75, 1.75], c='0.4', lw=0.6); T(ax, -1.05, 1.75, '원래 길이', fontsize=7, ha='right')
    dim(ax, -0.7, 1.75, -0.7, 1.34, M('d'), off=(-0.17, 0), fs=8.5)
    dim(ax, 1.25, 1.34, 1.25, 2.76, M('3d'), off=(0.25, 0), fs=8.5)
    ax.set_xlim(-1.9, 1.75); ax.set_ylim(-0.15, 3.15); save(fig, 's_30')

ALL = [s_01, s_02, s_03, s_04, s_06, s_07, s_09, s_10, s_11, s_12, s_13, s_14, s_16, s_17, s_18, s_19, s_20, s_21, s_23, s_25, s_26, s_27, s_28, s_29, s_30]
if __name__ == '__main__': run(ALL, sys.argv[1:])
