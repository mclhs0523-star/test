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
# 10
Tp = F(10, 5); chk('10 T', Tp, 2); chk('10 vB', F(4) / Tp, 2); chk('10 T/4', Tp / 4, F(1, 2))
# 11
chk('11 v', F(2, 4), F(1, 2))
# 12
W = F(3, 10) * 400; chk('12 W', W, 120); chk('12 WDA', 200 - W, 80); chk('12 QCD', 400 - W, 280)
# Otto 실현: nR T_B, T_A 로 확인
TB = 200 / (1.5 * 0.3); TA = TB - 400 / 1.5; chk('12 TB/TA', TB / TA, 2.5); chk('12 DA', 1.5 * 0.3 * TA, 80)
# 13 (P0V0 단위)
chk('13 QAB', F(5, 2) * 2, 5); chk('13 QBC', F(3, 2) * 2, 3)
print('   13 C→A 받은 일 = ln3 = %.4f, 사다리꼴 %.4f' % (math.log(3), 4 / 3))
# 14
Qin = 6 + 3; chk('14 e', F(6 - 4, Qin), F(2, 9))
nRTl = F(3) / (F(3, 2) * (F(6, 4) - 1)); chk('14 nRTl', nRTl, 4); chk('14 lnr', 4 / nRTl, 1)
# 15
L = 1; lam = F(2, 3); chk('15 amp', 2 * math.sin(2 * math.pi * (1 / 12) / (2 / 3)), math.sqrt(2)); chk('15 v', lam / 4, F(1, 6))
# 16
x = F(5, 2); chk('16 e', (x + 1) / 35, 2 * x / 50); chk('16 QB', 35 - (x + 1), F(63, 2))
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
# 20
chk('20 e', F(8 + 12 - 17, 20), F(3, 20))
x20 = solve(lambda x: x * 2.5 * math.log(1 + 8 / x) - 17, 0.1, 5000)
rB20 = 1 + 8 / x20; rC20 = rB20 ** 2.5
print('   20 nR T_A=%.3f, V_B/V_A=%.4f, V_C/V_A=%.4f' % (x20, rB20, rC20))
# 21
w = 1 / 0.2; chk('21 T', 2 * math.pi / w, 0.4 * math.pi); chk('21 v', w * math.sqrt(0.04 - 0.01), math.sqrt(3) / 2)
k = 0.5 * w ** 2; chk('21 v2', 0.2 * math.sqrt(k / 2), 0.5)
# 22
chk('22 TB/TA', math.sqrt((1 / 2) / (2 / 1)), 0.5)
# 23
v = F(340, 10); chk('23 ratio', (340 + v) / (340 - v), F(660, 540)); chk('23 f0', 660 * (340 - v) / 340, 594); chk('23 f2', 594 * F(340) / (340 + v), 540)
# 24
chk('24 dUA', 5 - 2, 3)
print('ALL OK' if ok else 'FAIL')
