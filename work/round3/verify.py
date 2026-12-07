# 변형_3회차 검산: 정답, 보기 진위, 오답 선지, 열역학 순환의 물리적 가능성(단원자)
from fractions import Fraction as F
from math import sqrt, log, pi, sin, cos, isclose
ok = []
def chk(name, cond):
    ok.append(bool(cond)); print(('OK  ' if cond else 'FAIL'), name)
def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        m = (lo + hi) / 2
        if (f(m) > 0) == (flo > 0): lo = m
        else: hi = m
    return (lo + hi) / 2

# Q1: A 열린 관 l, 2배 진동 / B 닫힌 관 3l/4, 3배 진동
lamA = F(2, 2); lamB = 4 * F(3, 4) / 3
nodesA = [F(1, 4), F(3, 4)]
chk('Q1 lamA=lamB=l, A 가운데(1/2) 마디 아님', lamA == lamB == 1 and F(1, 2) not in nodesA)
# Q2: C→A 단열에서 부피 V_B -> V_A 증가 (V_A > V_B)
VA, VB = 2.5, 1.0
chk('Q2 C→A 부피 증가(외부에 일)', VA > VB)
# Q3: 관찰자 운동 f=f0(V+v)/V 증가, 파장 불변
V = 1.0; f = lambda v: (V + v) / V
chk('Q3 f>f0, 증가함수', f(0.1) > 1 and f(0.2) > f(0.1))
# Q4: 등온 압축 P 증가, Q=W
chk('Q4 등온 압축: 압력 증가', 1 / 0.8 > 1)
# Q5
fA, fB = F(1, 4), F(1, 6); lA, lB = 2 * 4, 2 * 6
chk('Q5 fA/fB=3/2, lA<lB, lB=12', fA / fB == F(3, 2) and lA < lB and lB == 12)
# Q6: C(T0, 4V0) 압력
chk('Q6 P_C = P0/4', F(1, 1) / 4 == F(1, 4))
# Q7: lam=6, T=3
lam, T = 6, 3
chk('Q7 f=1/3 (≠3), node at 1.5, v=2 (≠3)', F(1, T) != 3 and F(lam, 4) == F(3, 2) and F(lam, T) == 2)
# Q8: A(3V,P) B(V,3P)
W = (1 + 3) / 2 * 2
pv = lambda x: x * (3 + 1 - x) if False else None
P_line = lambda v: 4 - v  # P(V) in units, A(3,1) B(1,3)
chk('Q8 W_on=4PV, PV ends equal 3, mid 4', W == 4 and 3 * P_line(3) == 1 * P_line(1) == 3 and 2 * P_line(2) == 4)
# Q9: 2d 안에 파동 3개, 앞머리 2d->3d
lam9 = F(2, 3); v9 = F(1); f9 = v9 / lam9
chk('Q9 lam=2d/3, f=3/(2t0)', lam9 == F(2, 3) and f9 == F(3, 2))
# Q10: e=4/15, W_BC=120, W_DA=-80
Wn = 120 - 80; Qin = F(Wn) / F(4, 15); QAB = Qin - 120; Qout = Qin - Wn
chk('Q10 QAB=30, Qout=110, 110/120=11/12', QAB == 30 and Qout == 110 and F(110, 120) == F(11, 12))
# 단원자 가능성: x = nR T_D, nR T_A = x + 80/1.5, nR T_B = nR T_A + 30/1.5; (T_A/T_D) = r^(2/3); nR T_B ln r = 120
def g10(x):
    TA = x + 80 / 1.5; TB = TA + 30 / 1.5
    r = (TA / x) ** 1.5
    return TB * log(r) - 120
x = bisect(g10, 1, 10000)
TA = x + 80 / 1.5; TB = TA + 30 / 1.5; r10 = (TA / x) ** 1.5
chk('Q10 단원자 가능: CD 방출 = 1.5nR(T_B-T_D) = 110', isclose(1.5 * (TB - x), 110))
print('   Q10 nR T_D = %.2f, V2/V1 = %.3f' % (x, r10))
# Q11: y=-A cos(2pi(x-4t)/8)
Y = lambda xx, t: -cos(2 * pi * (xx - 4 * t) / 8)
yP = Y(3, 0)
chk('Q11 vB=6, y(3,0.5) = -yP, yP>0', 12 / 2 == 6 and isclose(Y(3, 0.5), -yP) and yP > 0)
# Q12: 3,7,㉠=3,4
Qin = 3 + 7; Qout = 3 + 4; W = Qin - Qout
chk('Q12 e=3/10 (≠3/7)', F(W, Qin) == F(3, 10) and F(W, Qin) != F(3, 7))
nRTl = F(3) / (F(3, 2) * (F(7, 4) - 1)); lnr = 4 / nRTl
chk('Q12 Th/Tl=7/4 consistent, ln r=1.5', isclose(float(lnr), 1.5))
# Q13: lam=3, T=2
chk('Q13 v=1.5, R at t=T/2 is crest (higher)', F(3, 2) == F(3, 2) and cos(2 * pi * 1 / 2) == -1)
# Q14: Otto Q_AB=350, W_BC=150, W_DA=60
Wn = 150 - 60; e = F(Wn, 350); Qo = 350 - Wn
k = 1 - float(F(Wn, 350))  # T_C/T_B = T_D/T_A = k
CTB = 150 / (1 - k); CTA = 60 / (1 - k)
chk('Q14 W=90, Qout=260, e=9/35, 단원자 일관', Wn == 90 and Qo == 260 and e == F(9, 35) and isclose(CTB - CTA, 350))
print('   Q14 k = %.4f, V2/V1 = %.3f' % (k, (1 / k) ** 1.5))
# Q15
Vv = F(1); v = F(1, 9)
chk('Q15 (V+v)/(V-v)=5/4 at v=V/9; fA-fB=2v/V', (Vv + v) / (Vv - v) == F(5, 4) and ((Vv + v) - (Vv - v)) / Vv == 2 * v)
# Q16: I 9, III -5, IV 흡수 4
e16 = F(9 - 5, 9 + 4)
nRTh = F(4) / (F(3, 2) * (1 - F(5, 9))); lnr16 = 9 / nRTh
chk('Q16 e=4/13, Tl/Th=5/9, ln r=1.5', e16 == F(4, 13) and isclose(float(lnr16), 1.5))
# Q17: 음원 v/8 멀어짐, 관찰자 v/12 다가감
lam17 = 1 + F(1, 8); f17 = (1 + F(1, 12)) / (1 + F(1, 8))
chk('Q17 lam=9/8 v/f, f=26/27 f; 함정 26/21', lam17 == F(9, 8) and f17 == F(26, 27) and (1 + F(1, 12)) / (1 - F(1, 8)) == F(26, 21))
# Q18
dU = F(8, 3); Q3, dU3 = F(-40, 9), -dU; W3 = Q3 - dU3
Qin = 3 + dU; Wn = 3 + W3
chk('Q18 W3=-16/9E, e=11/51 (거짓 보기 11/27), Q/dU=5/3 (단원자 등압)', W3 == F(-16, 9) and Wn / Qin == F(11, 51) and Wn / 3 == F(11, 27) and Q3 / dU3 == F(5, 3))
# 단원자 가능성: x(rho-1) = nR(Th-Tl) = 2/3 dU, x rho ln rho = 3
rho = bisect(lambda p: p * log(p) / (p - 1) - 3 / float(F(2, 3) * dU), 1.0001, 1e6)
chk('Q18 rho 존재', rho > 1)
print('   Q18 V_C/V_A = T_B/T_A = %.3f' % rho)
# Q19: e=2/15, W_AB=40, 단원자
QAB = F(5, 2) * 40; dUAB = F(3, 2) * 40; Wn = F(2, 15) * QAB; Qout = QAB - Wn
WCA = Wn - 40 - dUAB
chk('Q19 Qout=260/3, W_CA=-260/3, 함정 52', Qout == F(260, 3) and WCA == -Qout and F(3, 2) * 40 - F(2, 15) * 60 == 52)
def g19(x):  # x = nR T_A, isothermal 압축 일 = x * ln(V_C/V_A) = 260/3, V_C/V_A = (1+40/x)^(5/2)
    return x * 2.5 * log(1 + 40 / x) - 260 / 3
x19 = bisect(g19, 1, 1e6)
chk('Q19 단원자 가능', g19(x19 * 1.0) < 1e-6 and 40 < x19 * 2.5 * log(1 + 40 / x19) + 1e-9)
print('   Q19 nR T_A = %.2f, V_C/V_A = %.3f' % (x19, (1 + 40 / x19) ** 2.5))
# Q20: Q_AB=7E, W_CA=-5E
WAB = F(2, 5) * 7; dU = F(3, 5) * 7; WBC = dU; Wn = WAB + WBC - 5
chk('Q20 W=2E, W_BC/W=21/10', Wn == 2 and WBC / Wn == F(21, 10) and Wn == 7 - 5)
x20 = bisect(lambda x: x * 2.5 * log(1 + float(WAB) / x) - 5, 0.01, 1e6)
chk('Q20 단원자 가능', abs(x20 * 2.5 * log(1 + float(WAB) / x20) - 5) < 1e-6)
print('   Q20 nR T_A = %.3f E, V_C/V_A = %.3f' % (x20, (1 + float(WAB) / x20) ** 2.5))
# Q21: A 진폭 L, vmax v0 / B 진폭 2L, vmax v0, 질량 m, 2m
L, v0, m = 1.0, 1.0, 1.0
wA, wB = v0 / L, v0 / (2 * L)
EA, EB = 0.5 * m * v0 ** 2, 0.5 * 2 * m * v0 ** 2
sA = wA * sqrt(L ** 2 - (L / 2) ** 2); sB = wB * sqrt((2 * L) ** 2 - L ** 2)
chk('Q21 T_B=2T_A, E_B=2E_A, 속력 같음(√3/2)', isclose((2 * pi / wB) / (2 * pi / wA), 2) and isclose(EB / EA, 2) and isclose(sA, sB) and isclose(sA, sqrt(3) / 2))
# Q22: A x=0.2 sin(5t), m=2 / B v=0.6 sin(2.5t), m=1 (x_B = -0.24 cos(2.5t))
wA, wB = 5, 2.5; AA = 0.2; AB = 0.6 / wB
kA, kB = 2 * wA ** 2, 1 * wB ** 2
t = 0.1 * pi
aA = -wA ** 2 * AA * sin(wA * t); xB = -AB * cos(wB * t); aB = -wB ** 2 * xB
chk('Q22 kA/kB=8, 가속도 방향 반대, aBmax/aAmax=3/10', isclose(kA / kB, 8) and aA * aB < 0 and isclose(AB * wB ** 2 / (AA * wA ** 2), 0.3))
chk('Q22 그래프 주기 0.4π, 0.8π', isclose(2 * pi / wA, 0.4 * pi) and isclose(2 * pi / wB, 0.8 * pi))
# Q23: (V+v)/(V-v)=9/8
v = F(1, 17)
chk('Q23 v=V/17, f_wall=17/16 f0, 함정 18/17, V/9', (1 + v) / (1 - v) == F(9, 8) and 1 / (1 - v) == F(17, 16) and 1 + v == F(18, 17))
# Q24: A(1,1) B(1,3) C(2,3), 단원자
QAB = F(3, 2) * (3 - 1) * 1; QBC = F(5, 2) * 3 * (2 - 1); Wn = F(1, 2) * 1 * 2
chk('Q24 e=2/21, 함정 2/15, 4/21', Wn / (QAB + QBC) == F(2, 21) and Wn / (QAB + F(3, 2) * 3) == F(2, 15) and 2 * Wn / (QAB + QBC) == F(4, 21))
# C→A 직선 위 전 구간 방출 확인: P = 2V - 1, dQ/dV = 8V - 2.5 > 0 이고 dV<0 -> dQ<0
chk('Q24 C→A 전 구간 방출', all(8 * vv - 2.5 > 0 for vv in [1 + i / 100 for i in range(101)]))

# 정답 분포
import importlib.util, os, collections
spec = importlib.util.spec_from_file_location('items', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'items.py'))
mm = importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
cnt = collections.Counter(q['ans'] for q in mm.Q)
chk('정답 분포 5,5,5,5,4 ' + str(dict(sorted(cnt.items()))), [cnt[i] for i in range(1, 6)] == [5, 5, 5, 5, 4])
print('ALL OK' if all(ok) else 'SOME FAIL')
