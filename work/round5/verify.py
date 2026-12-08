# 변형_5회차 수치 검산
from fractions import Fraction as F
import math
ok = True
def chk(name, a, b):
    global ok
    good = (a == b) if (isinstance(a, (F, int, bool)) and isinstance(b, (F, int, bool))) else abs(float(a) - float(b)) < 1e-9
    print(('OK ' if good else 'XX ') + name, a, b); ok &= good
def solve(g, lo, hi):
    flo = g(lo)
    for _ in range(200):
        m = (lo + hi) / 2
        if (g(m) > 0) == (flo > 0): lo = m
        else: hi = m
    return lo

# 1
QH = F(7) / (1 - F(3, 10)); chk('1 QH', QH, 10); chk('1 W', QH - 7, 3)
# 3
chk('3 eA', F(4, 16), F(1, 4)); chk('3 QB', F(6) / (1 - F(1, 2)), 12); chk('3 ratio', F(12, 6), 2)
# 6
chk('6 f', F(1, 4), F(1, 4)); chk('6 node', F(8, 4), 2); chk('6 nodes', F(8, 2), 4)
# 7
fA = F(1, 2)  # v/l 단위
chk('7 fA/(v/4l) even', fA / F(1, 4), 2)
# 8
chk('8 lam', 4 * 3, 2 * (3 * 2)); chk('8 f', F(1, 3) / F(1, 2), F(2, 3))
# 9
lam = F(3, 4); v = F(1); chk('9 f', v / lam, F(4, 3))
# 11
chk('11 v', F(2, 4), F(1, 2))
# 14
Qin = 6 + 3; chk('14 e', F(6 - 4, Qin), F(2, 9))
nRTl = F(3) / (F(3, 2) * (F(6, 4) - 1)); chk('14 nRTl', nRTl, 4); chk('14 lnr', 4 / nRTl, 1)
# 15
L = 1; lam = F(2, 3); chk('15 amp', 2 * math.sin(2 * math.pi * (1 / 12) / (2 / 3)), math.sqrt(2)); chk('15 v', lam / 4, F(1, 6))
# 17
vs = F(1, 19); chk('17 ratio', (1 + vs) / (1 - vs), F(5, 6) / F(3, 4)); f = F(5, 6) * (1 - vs); chk('17 f', f, F(15, 19)); chk('17 fA', f / (1 + vs), F(3, 4))
# 18
W = 60 + 90 - 128; chk('18 e', F(W, 150), F(11, 75))
x18 = solve(lambda x: x * 2.5 * math.log(1 + 60 / x) - 128, 1, 5000)
rB18 = 1 + 60 / x18; rC18 = rB18 ** 2.5
print('   18 nR T_A=%.3f, V_B/V_A=%.4f, V_C/V_A=%.4f' % (x18, rB18, rC18))
# 19
Qa = F(12, 7); Wca = F(-20, 7) + F(12, 7); chk('19 Wca', Wca, F(-8, 7)); chk('19 e', (2 + Wca) / (Qa + 2), F(3, 13))
rho = solve(lambda r: r * math.log(r) / (r - 1) - 1.75, 1.01, 20)
print('   19 V_C/V_A=%.4f' % rho)
chk('19 Q_CA = 5/3 dU', F(5, 3) * F(-12, 7), F(-20, 7))
# 21
w = 1 / 0.2; chk('21 T', 2 * math.pi / w, 0.4 * math.pi); chk('21 v', w * math.sqrt(0.04 - 0.01), math.sqrt(3) / 2)
k = 0.5 * w ** 2; chk('21 v2', 0.2 * math.sqrt(k / 2), 0.5)
# 22
chk('22 TB/TA', math.sqrt((1 / 2) / (2 / 1)), 0.5)
# 23
v = F(340, 10); chk('23 ratio', (340 + v) / (340 - v), F(660, 540)); chk('23 f0', 660 * (340 - v) / 340, 594); chk('23 f2', 594 * F(340) / (340 + v), 540)
# 24
chk('24 dUA', 5 - 2, 3)
# --- 고난도 재구성 10, 12, 16, 20 ---
# 10: T=2 s, A 5 cm/s, B 2 cm/s
arr = lambda x0: (F(20 - x0, 5) + F(27 - 20, 2)) if x0 < 20 else F(27 - x0, 2)
chk('10 P crest', arr(5), F(13, 2))
crests = [26, 22, 15, 5]; times = [arr(c) for c in crests]
chk('10 crest count', sum(1 for t in times if t <= 4), 2); chk('10 trough', arr(24), F(3, 2))
yB = lambda x, t: -math.cos(2 * math.pi * ((x - 20) / 4 - t / 2))
chk('10 y(27,0.5)', yB(27, 0.5), 1); chk('10 y(27,1.5)', yB(27, 1.5), -1)
# 12: ΔU = cΔT
TD = F(5, 2) - (1 - F(3, 8)) * 3; chk('12 TD', TD, F(5, 8)); chk('12 W ratio', (4 - F(5, 2)) / (1 - TD), 4); chk('12 KE', 4 / TD, F(32, 5))
# 16
for W in (F(9), F(15, 4)):
    Q = 4 * W + 9; eA = W / Q; eB = (W + 3) / (Q + 30)
    chk('16 eB=4/5eA W=%s' % W, eB, F(4, 5) * eA)
W = F(15, 4); Q = 4 * W + 9; chk('16 eA<0.2', W / Q < F(1, 5), True); chk('16 out', Q + 30 - (W + 3), F(189, 4))
# 20: U_B0 = U0, U_A0 = 3/2 U0
x = F(19, 13); chk('20 balance', F(3, 2) * (3 - x) / 3, F(5, 3) * (x - 1)); chk('20 W', F(2, 3) * (x - 1), F(4, 13))
print('ALL OK' if ok else 'FAIL')
