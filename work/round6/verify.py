# 변형_6회차 수치 검산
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
    return (lo + hi) / 2

# 1  Q=-50, W=-20, U0=300
dU = -50 - (-20); chk('1 dU', dU, -30); chk('1 ratio', F(-dU, 50), F(3, 5)); chk('1 KE', F(300 + dU, 300), F(9, 10))
chk('1 trap', F(300 - 70, 300), F(23, 30))
# 2
chk('2 W_AC', 150, 150); chk('2 diff', 240 - 150, 90)
# 3
Q1 = F(8) / (1 - F(3, 11)); chk('3 Q1', Q1, 11); chk('3 W', Q1 - 8, 3); chk('3 W/out', (Q1 - 8) / 8, F(3, 8))
# 4
Vn = F(6, 5) / F(3, 2); chk('4 V', Vn, F(4, 5)); chk('4 n', 1 / Vn, F(5, 4))
# 5
chk('5 f', 1 - F(1, 10), F(9, 10))
# 6
v = F(1, 7); fA = 1 / (1 + v); fB = 1 / (1 - v); chk('6 fA', fA, F(7, 8)); chk('6 ratio', fB / fA, F(4, 3))
# 7
lA, lB = 1, 2; chk('7 fA', F(340, lA), 340); chk('7 fB', F(340, lB), 170); chk('7 L', F(340, 4 * 340), F(1, 4)); chk('7 f(1m)', F(340, 4), 85)
# 8  P = 5P - (P/V)x
chk('8 W', F(4 + 1, 2) * 3, F(15, 2)); x = F(5, 2); chk('8 Tmax', x * (5 - x) / 4, F(25, 16))
# 9
lam = F(4, 3); chk('9 f', F(1) / lam, F(3, 4))
# 10
chk('10 f', F(3, 6), F(1, 2)); chk('10 vB', F(1, 2) * 10, 5)
# 11 거리 차 2x (x: 중점에서 떨어진 거리, |x|<3 m) = (m+1/2)*3
n = sum(1 for m in range(-5, 5) if abs((m + F(1, 2)) * 3) < 6); chk('11 nodes', n, 4); chk('11 v', F(3, 3), 1)
# 12 6Q0, 9Q0, 5Q0
nRdT = F(6) / F(3, 2); k = F(9 - 5) / nRdT; chk('12 ln r', k, 1)
chk('12 e', F(6 + 9 - 6 - 5, 6 + 9), F(4, 15)); chk('12 trap', F(4, 9), F(9 - 5, 9))
# 13
x = 3 / F(2, 9) - 9; chk('13 x', x, F(9, 2)); chk('13 ln r', F(9 - 6) / (x / F(3, 2)), 1)
# 14
Qin = F(210 - 120) / F(1, 4); QAB = Qin - 210; QCD = 120 + QAB
chk('14 QAB', QAB, 150); chk('14 QCD', QCD, 270); chk('14 ratio', QCD / QAB, F(9, 5))
# 14 단원자 기체로 가능한지: u = nRT (J)
g = lambda uD: (uD + 80 + 100) * 1.5 * math.log((uD + 80) / uD) - 210
uD = solve(g, 50, 500); print('   14 nRT_D =', round(uD, 2), 'V2/V1 =', round(((uD + 80) / uD) ** 1.5, 3))
# 15  (V - 2w/3)/(V - w) = 22/21
w = F(1, 8); chk('15 f', (1 - F(2, 3) * w) / (1 - w), F(22, 21)); chk('15 lam', 1 - w, F(7, 8))
for ww in (F(1, 12), F(1, 6)): print('   15 other', ww, (1 - F(2, 3) * ww) / (1 - ww))
# 16
V = 340; fA, fB = 700, 800
v = F(V) * (fB - fA) / (fB + fA); chk('16 v', v, F(68, 3))
f0 = F(2) / (F(1, fA) + F(1, fB)); chk('16 f0', f0, F(2240, 3))
chk('16 fA', f0 * V / (V + v), 700); chk('16 fB', f0 * V / (V - v), 800)
# 17
fA = F(5, 4); fB = F(4, 3)                    # v/L 단위
vs = (fB - fA) / (fB + fA); chk('17 vs', vs, F(1, 31)); chk('17 f', fB * (1 - vs), F(40, 31)); chk('17 fA', fB * (1 - vs) / (1 + vs), fA)
# 18  (V-1)(V+2)/((V-3)(V+1)) = 3/2
Vq = 4 + math.sqrt(21); chk('18 ratio', (Vq - 1) * (Vq + 2) / ((Vq - 3) * (Vq + 1)), 1.5)
for c in (2 + math.sqrt(21), 4 + math.sqrt(23), 6 + math.sqrt(21), 8 + math.sqrt(21)):
    print('   18 other', round(c, 3), round((c - 1) * (c + 2) / ((c - 3) * (c + 1)), 4))
# 19
dU = F(4, 5); Q3 = -F(5, 3) * dU; chk('19 Q3', Q3, -F(4, 3)); W3 = Q3 + dU; chk('19 W3', W3, -F(8, 15))
e19 = (1 + W3) / (1 + dU); chk('19 e', e19, F(7, 27)); chk('19 trap', (1 + W3) / 1, F(7, 15))
xx = solve(lambda x: x * math.log(x) / (x - 1) - 15 / 8, 1.01, 20); print('   19 T_B/T_A = V_C/V_A =', round(xx, 4))
# 20  Q_AB = 5W0, W_AB = 2W0, W_BC = 3W0 (단원자 2:3:5와 일치, W_BC = ΔU_AB)
e = F(3, 16); WCA = 2 + 3 - e * 5; chk('20 WCA', WCA, F(65, 16))
chk('20 trap1', 2 - e * 5, F(17, 16)); chk('20 trap2', 5 - e * 2, F(37, 8)); chk('20 consistent', F(3, 2) * 2, 3)
xr = solve(lambda x: math.log(x) / (x - 1) - 13 / 16, 1.01, 5); print('   20 V_B/V_A =', round(xr, 4))
# 21  A: k, m / B: 2k, 4m, kxA = 2k xB
wA = 1; wB = math.sqrt(2 / 4); chk('21 TB/TA', wA / wB, math.sqrt(2))
xA = 1; xB = F(1, 2); chk('21 vB/vA', xB * wB / (xA * wA), math.sqrt(2) / 4)
chk('21 E', F(1, 2) * 1 * xA ** 2 / (F(1, 2) * 2 * xB ** 2), 2)
# 22
chk('22 amp', F(2 * 1, 1) / F(3, 2), F(4, 3)); chk('22 m', F(3, 2) ** 2, F(9, 4))
chk('22 phase', F(3, 4) / F(3, 2), F(1, 2))
# 23
om = math.sqrt(200 / 0.5); chk('23 omega', om, 20); chk('23 vmax', 0.1 * om, 2); chk('23 trap', 0.2 * om, 4)
chk('23 (나) vmax', 0.1 * math.sqrt(800 / 0.5), 4)
# 24 (가) 삼각형, (나) E(V0,3P0)→F(3V0,3P0)
chk('24 W가', F(1, 2) * 2 * 2, 2); chk('24 W_EF', 3 * 2, 6); chk('24 VF', F(9, 3), 3); chk('24 TB', 3 * 3, 9)
print('ALL OK' if ok else 'FAIL')
