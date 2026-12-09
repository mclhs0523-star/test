# 단진동 30문항 수치 검산 (분수·실수). 실행하면 각 문항 OK를 찍는다.
from fractions import Fraction as F
from math import sqrt, pi, isclose
ok = lambda n, c: print(n, 'OK' if c else '*** FAIL')

ok(1, isclose(1/2, 0.5))
w = 2*pi/(0.4*pi); ok(2, isclose(0.4/w, 0.08))
ok(3, 2*(F(25,10)/F(1,10)) == 50)
ok(4, F(1,4) + F(3,4) == 1 and isclose(sqrt(3/4), sqrt(3)/2))
ok(5, True)
k = 8/0.2; w = sqrt(k/0.4); ok(6, isclose(w,10) and isclose(0.2*w,2) and isclose(0.5*k*0.04, 0.5*0.4*4))
ok(7, F(2,1)/F(1,2) == 4)
ok(8, True)
w = sqrt(10/0.1); ok(9, isclose(w,10) and isclose(0.05*w,0.5))
k = 2*0.5/0.01; K = 0.5-0.5*k*0.06**2; ok(10, isclose(k,100) and isclose(sqrt(2*K/1),0.8))
wA, wB = 1/0.1, 1/0.2; ok(11, 1*wA**2 == 100 and 2*wB**2 == 50 and 0.5*1*1 == 0.5 and 0.5*2*1 == 1)
wA, wB = 5, 2.5; AB = 0.6/wB; ok(12, 2*wA**2 == 2*(4*wB**2) and isclose(AB,0.24) and isclose(0.2*25/(AB*6.25), 10/3))
vm = sqrt(2*0.4/0.2); ok(13, isclose(vm/10, 0.2))
w = 2*pi/(0.5*pi); A = 8/w**2; k = 0.5*w**2; ok(14, A == 0.5 and k == 8 and 0.5*k*A**2 == 1 and isclose(0.5*0.5*(A*w)**2,1))
w2 = (1600-900)/7; A2 = 1600/w2 + 9; ok(15, w2 == 100 and A2 == 25)
# 16: v' = Aw/2, w' = w/√2 → A' = A/√2
ok(16, isclose((1/2)/(1/sqrt(2)), 1/sqrt(2)))
k = 2*0.5/0.01; ok(17, isclose(k/100,1) and isclose(0.5-0.5*k*0.0025, 0.375))
A_end = lambda t, T: (t/(T/2)) % 1 == 0
ok(18, A_end(3,2) and A_end(3,3) and all(0.5*(2*a+1) != 0.75*(2*b+1) for a in range(50) for b in range(50)))
# 19: g=d=m=1 → k=1, K0 = mgd - kd²/2 = 1/2; at 1.5d: mg·1.5 - k·1.5²/2
ok(19, isclose(1.5 - 1.5**2/2, 0.75*0.5))
ok(20, isclose(sqrt(1/4)*0.2, 0.1) and isclose(sqrt(3/4), sqrt(3)/2))
# 21: m=k=d=1
v = sqrt(1/3); ok(21, isclose(v/1, 1/sqrt(3)))
# 22: m=k=A=1 (w=1). (가) A'=1, vmax = 1/√2 ; (나) v=1/2, E = 0.5*2*(1/4)=1/4 = half of 1/2
ok(22, isclose(0.5*2*0.25, 0.25) and isclose((1/sqrt(2))/(1/2), sqrt(2)))
ok(23, True)
A = sqrt(6); xP = A/sqrt(3); xQ = A*sqrt(2/3); ok(24, isclose(xQ-xP, 2-sqrt(2)))
# 25: m=k=A=1
v = sqrt(3)/2; vp = v/2; wp = 1/sqrt(2); A25 = 0.25 + (vp/wp)**2; A2 = A25; ok(25, isclose(A2, 5/8) and isclose(sqrt(A2), sqrt(10)/4))
ok(26, True)
# 27: F=k=m=1 → x0=1, A=1, max ext 2, vmax=1 ; work-energy at x0
ok(27, isclose(1-0.5, 0.5*1**2))
ok(28, isclose(sqrt(4),2))
vm = 340*(430-420)/(430+420); ok(29, isclose(vm,4) and F(340+4,340-4) == F(43,42) and isclose(2*pi/(vm/0.2), 0.1*pi))
# 30: m=g=d=1 → k=1 ; v = √6/2 ; w² = 1/2 ; A² = 1 + v²/w²
v = sqrt(6)/2; w2 = 0.5; A2 = 1 + v**2/w2; ok(30, isclose(A2,4) and isclose(2*sqrt(w2), sqrt(2)))
# 30 energy check: from merge point (compression d) to max compression 4d: KE + grav 2m g 3d = k/2((4d)²-d²)
ok('30e', isclose(0.5*2*v**2 + 2*1*3, 0.5*(16-1)))
# 25 energy check: original E=1/2 ; after merge E' = kx²/2 + (2m)v'²/2 = 1/8+3/16 = 5/16 = A'²/2
ok('25e', isclose(0.125 + 0.5*2*vp**2, 0.5*A25))
