# 변형_4회차 수치 검산
from fractions import Fraction as F
import math
ok = True
def chk(name, a, b):
    global ok
    good = (abs(float(a) - float(b)) < 1e-9) if not (isinstance(a, F) and isinstance(b, F)) else a == b
    print(('OK ' if good else 'XX ') + name, a, b)
    ok &= good

# 3
chk('3 QL', F(5) - 2, F(3)); chk('3 e', F(2, 5), F(2, 5))
# 4
chk('4 e', F(3, 7), F(7 - 4, 7))
# 5
chk('5 T', F(3, 5), F(3, 5)); chk('5 n', 1 / F(3, 5), F(5, 3))
# 6 C: 2배가 아님
V = 1; f0 = 1
d = lambda v: f0 * v / (V - v)
chk('6 C ratio', d(0.5) / d(0.25), 3)
# 7 ㄷ
v = F(1, 5); diff = F(1) / (1 - v) - F(1) / (1 + v); chk('7 diff>2v', diff > 2 * v, True)
# 8
chk('8 T', F(9), F(3 * 3)); chk('8 W', F(1, 2) * (1 + 3) * 2, F(4))
# 9
L = F(1); t0 = F(1); lam = L / 3; Tp = 4 * t0
chk('9 v', lam / Tp, F(1, 12)); chk('9 f', 1 / Tp, F(1, 4))
# 10
fa, fb, fa2 = F(1, 2), F(3, 4), F(1)
chk('10 order', fa < fb < fa2, True)
# 11
Qin = 45 + 135; W = Qin - 140; chk('11 W', W, 40); chk('11 WDA', 135 - W, 95); chk('11 e', F(W, Qin), F(2, 9))
def g(x):  # x = nR T_D
    TA = x + 95 / 1.5; TB = TA + 45 / 1.5
    return TB * 1.5 * math.log(TA / x) - 135
xD = None
lo, hi = 1.0, 1000.0
for _ in range(200):
    m = (lo + hi) / 2
    if g(m) > 0: lo = m
    else: hi = m
xD = lo; TA = xD + 95 / 1.5; r11 = (TA / xD) ** 1.5
print('   11 nR T_D=%.3f, V2/V1=%.4f, TB-TD=%.3f' % (xD, r11, TA + 30 - xD))
chk('11 CD', 1.5 * (TA + 30 - xD), 140)
# 12
Th_Tl = F(10, 8); nRTl = F(3) / (F(3, 2) * (Th_Tl - 1)); lnr = 8 / nRTl
chk('12 nRTl', nRTl, 8); chk('12 lnr', lnr, 1)
chk('12 e', F(13 - 11, 13), F(2, 13))
print('   12 PB/PD = (5/4)e = %.4f' % (1.25 * math.e))
# 13
x = F(2) * 5 - 7; chk('13 x', x, 3)
r = F(7, 5); nRTl = 3 / (F(3, 2) * (r - 1)); chk('13 nRTl', nRTl, 5); chk('13 lnr', 5 / nRTl, 1)
# 14
e = F(8, 40); xB = 9 / (F(3, 2) * e); yC = 50 * F(5, 2) * e
chk('14 x', xB, 30); chk('14 y', yC, 25); chk('14 ratio', (50 - yC) / (xB - 9), F(25, 21))
# 15
Qin = 90 / F(3, 8); chk('15 Qin', Qin, 240); chk('15 Qout', Qin - 90, 150)
# 16
eA = F(9, 24); eB = eA / F(3, 2); W0 = 10 * eB / (1 - eB)
chk('16 eA', eA, F(3, 8)); chk('16 W0', W0, F(10, 3)); chk('16 ratio', (W0 + 10) / 24, F(5, 9))
# 17
vs = F(1, 9); fA = F(5, 4); fB = F(1)
chk('17 ratio', (1 + vs) / (1 - vs), fA / fB)
f = fA * (1 - vs); chk('17 f', f, F(10, 9)); chk('17 fB', f / (1 + vs), fB)
# 18
v = F(3, 13); chk('18 ratio', (1 - v) / (1 + v), F(5, 8)); chk('18 lamA', 1 + v, F(16, 13))
# 19
Vv = (3 + math.sqrt(73)) / 2
lhs = (Vv - 1) / (Vv - 3); rhs = (Vv + 2) / (Vv + 1)
chk('19 3f/2f', lhs / rhs, 1.5)
# 20
chk('20 lam', 1 + F(1, 10), F(11, 10)); chk('20 f', (1 - F(1, 15)) / (1 + F(1, 10)), F(28, 33))
# 21
E0 = F(1); d = F(1); kA = 2 * 4 * E0 / d ** 2; kB = 2 * E0 / (2 * d) ** 2
chk('21 kA/kB', kA / kB, 16); chk('21 TB/TA', math.sqrt(4 * kA / kB), 8); chk('21 U', F(1, 2) * kB * d ** 2, F(1, 4))
# 22
w = 2 * math.pi / (0.4 * math.pi); A = 0.6 / w; k = 3 / A; m = k / w ** 2
chk('22 w', w, 5); chk('22 A', A, 0.12); chk('22 m', m, 1); chk('22 E', 0.5 * k * A ** 2, 0.18)
chk('22 v', math.sqrt((0.18 - 0.5 * k * 0.06 ** 2) * 2 / m), 3 * math.sqrt(3) / 10)
# 23
lam = 2 * (60 - 20) / 100; chk('23 v', 425 * lam, 340); chk('23 L1', lam / 4 * 100, 20)
# 24
WA = F(1, 3); WB = F(2, 9) * F(2, 3); chk('24', WA + WB, F(13, 27))
print('ALL OK' if ok else 'FAIL')
