# 하프_2회차 그림 (h2_02~h2_12; 1·3번 없음). 사용법: MOCK_FIGS=그림폴더 python figs.py [h2_02 ...]
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figkit import *

# 2. 길이 85 cm 관: A 열린 관, B 닫힌 관 (기본 진동)
def h2_02():
    fig, ax = new(3.3, 1.75)
    l = 3.0
    tube_env(ax, 0, 1.25, l, 2 * l); T(ax, -0.25, 1.25, 'A', fontsize=10, ha='right')
    tube_env(ax, 0, 0.0, l, 4 * l, closed_right=True); T(ax, -0.25, 0.0, 'B', fontsize=10, ha='right')
    dim(ax, 0, 1.67, l, 1.67, '85 cm', off=(0, 0.16)); dim(ax, 0, -0.42, l, -0.42, '85 cm', off=(0, -0.2))
    ax.set_xlim(-0.6, 3.3); ax.set_ylim(-0.8, 1.95); save(fig, 'h2_02')

# 4. 측정기 A, B 사이에서 B를 향해 운동하는 음원 S
def h2_04():
    fig, ax = new(3.4, 1.3)
    ax.plot([-0.4, 4.6], [0, 0], 'k', lw=1.2)
    detector(ax, 0.1, 0, 0.95, 'A'); detector(ax, 4.0, 0, 0.95, 'B')
    speaker(ax, 1.95, 0.5, s=0.55); T(ax, 1.9, 1.05, 'S', fontsize=8.5)
    arrow(ax, 2.4, 0.5, 3.1, 0.5, ms=9); T(ax, 2.75, 0.7, M('v'), fontsize=10)
    ax.set_xlim(-0.45, 4.65); ax.set_ylim(-0.1, 1.3); save(fig, 'h2_04')

def h2_05(): standing('h2_05', 5, 'zero')

# 6. A→B 부피 일정, B→C 단열, C→D 부피 일정, D→A 단열
def h2_06(): pv_fig('h2_06', lambda ax: otto(ax, 0.6, 3, PB=2.9), xmax=3.0, w=2.3)

def h2_07(): pv_fig('h2_07', lambda ax: two_iso(ax, 2.3, 0.6, V1=0.75, Th=2.6, roman=True))

# 8·10. A→B 등압, B→C 단열, C→A 등온
def h2_08(): pv_fig('h2_08', lambda ax: iso_p(ax, 1.96, 1.96 ** 2.5, span=2.9), xmax=3.3, w=2.4)
def h2_10(): pv_fig('h2_10', lambda ax: iso_p(ax, 1.73, 1.73 ** 2.5, span=2.9), xmax=3.3, w=2.4)

# 9. 경찰차 → ← 철수(자전거)
def h2_09():
    fig, ax = new(3.6, 1.25)
    ax.plot([-0.2, 5.2], [0, 0], 'k', lw=1.1)
    car(ax, 0.2, 0, 1.0, '경찰차', siren=True, right=True); arrow(ax, 0.5, 1.0, 1.25, 1.0, ms=8, lw=0.9)
    soundarcs(ax, 1.85, 0.35, right=True, r0=0.12, dr=0.1)
    bike(ax, 3.9); arrow(ax, 3.75, 0.55, 3.15, 0.55, ms=8, lw=0.9)
    ax.set_xlim(-0.25, 5.25); ax.set_ylim(-0.1, 1.45); save(fig, 'h2_09')

# 11. 벽–용수철(k)–A(m) 수평면, 도르래, 매달린 B(2m)
def h2_11():
    fig, ax = new(3.2, 2.0)
    ax.add_patch(Rectangle((-0.15, 1.5), 0.15, 0.9, fc='white', ec='k', hatch='////', lw=0.6)); ax.plot([0, 0], [1.5, 2.4], 'k', lw=1.1)
    ax.add_patch(Rectangle((-0.15, 0.0), 3.1, 1.5, fc='#efe6d4', ec='k', lw=0.9))
    spring(ax, 0, 1.5, 1.75, n=8, amp=0.1); T(ax, 0.75, 2.05, M('k'), fontsize=9)
    ax.add_patch(Rectangle((1.5, 1.5), 0.55, 0.5, fc='0.8', ec='k', lw=0.8)); T(ax, 1.775, 1.75, 'A', fontsize=9)
    T(ax, 1.775, 2.18, M('m'), fontsize=9)
    px, py, r = 3.2, 1.62, 0.13
    ax.plot([2.95, px], [1.5, py], 'k', lw=1.0)
    ax.add_patch(Circle((px, py), r, fc='white', ec='k', lw=1.0)); ax.plot([px], [py], 'k.', ms=3)
    ax.plot([2.05, px], [1.75, py + r], 'k', lw=0.8)
    ax.plot([px + r, px + r], [py, 0.75], 'k', lw=0.8)
    ax.add_patch(Rectangle((px + r - 0.23, 0.2), 0.46, 0.55, fc='0.6', ec='k', lw=0.8)); T(ax, px + r, 0.475, 'B', fontsize=9)
    T(ax, px + r + 0.3, 0.475, M('2m'), fontsize=9, ha='left')
    ax.set_xlim(-0.3, 4.1); ax.set_ylim(-0.05, 2.45); save(fig, 'h2_11')

# 12. 초음파 검사기 → 혈관, 혈액은 검사기 쪽으로 흐름
def h2_12():
    fig, ax = new(3.6, 1.45)
    ax.add_patch(Rectangle((0.0, 0.2), 0.5, 0.8, fc='0.75', ec='k', lw=0.9)); T(ax, 0.25, 1.2, '초음파 검사기', fontsize=7.5)
    ax.add_patch(Rectangle((0.5, 0.45), 0.12, 0.3, fc='0.4', ec='k', lw=0.6))
    ax.plot([1.2, 4.8], [0.95, 0.95], 'k', lw=1.1); ax.plot([1.2, 4.8], [0.25, 0.25], 'k', lw=1.1)
    ax.add_patch(Rectangle((1.2, 0.25), 3.6, 0.7, fc='#f3d6d6', ec='none'))
    for x in (2.6, 3.3, 4.0): ax.add_patch(Circle((x, 0.6), 0.09, fc='#c0504d', ec='k', lw=0.5))
    arrow(ax, 4.5, 0.4, 3.7, 0.4, ms=7, lw=0.9); T(ax, 4.1, 0.08, '혈액 흐름 ' + M('v'), fontsize=7.5, va='top')
    arrow(ax, 0.7, 0.75, 1.9, 0.75, ms=7, lw=0.9); T(ax, 1.3, 0.95, M('f_0'), fontsize=9, va='bottom')
    arrow(ax, 1.9, 0.45, 0.7, 0.45, ms=7, lw=0.9); T(ax, 1.3, 0.25, M('f'), fontsize=9, va='top')
    T(ax, 3.0, 1.12, '혈관', fontsize=7.5)
    ax.set_xlim(-0.1, 4.95); ax.set_ylim(-0.25, 1.4); save(fig, 'h2_12')

ALL = [h2_02, h2_04, h2_05, h2_06, h2_07, h2_08, h2_09, h2_10, h2_11, h2_12]
if __name__ == '__main__':
    run(ALL, sys.argv[1:])
