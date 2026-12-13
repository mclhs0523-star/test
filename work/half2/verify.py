from fractions import Fraction as F
import math, sys, os
sys.path.insert(0, '..'); from figkit import bisect
ok=True
def chk(n,c):
    global ok
    print(('OK ' if c else 'XX ')+n); ok&=bool(c)
eA=F(9,15); eB=eA/2; W0=eB*7/(1-eB)
chk('1',(eA,W0,F(15,10))==(F(3,5),3,F(3,2)))
chk('2',(F(2*85,4*85),340/3.4)==(F(1,2),100.0))
chk('3',340/(2*0.5)-334/(4*0.5)==173)
V=F(1);v=V/8; chk('4',(V-v)/(V+v)==F(7,9))
L=t0=F(1);lam=2*L/5;T=4*t0; chk('5',lam/T==L/(10*t0))
chk('6',(300-(200-80),F(120,300))==(180,F(2,5)))
chk('7',(F(5-2,5+3)==F(3,8)))
# 8 monatomic
Q=F(10);W=Q*2/5;dU=Q*3/5;net=W+dU-7; chk('8',(W,dU,net/Q)==(4,6,F(3,10)))
x=bisect(lambda x:(x-1)/math.log(x)-10/7,1.01,5); print(' 8 T_B/T_A=%.3f'%x); chk('8 feasible',1<x<5)
# 9
lam=(1-F(1,12)); f=(1+F(1,24))/lam; chk('9',(lam,f)==(F(11,12),F(25,22)))
# 10
QAB=F(5,2)*80; net=F(1,4)*QAB; g=net-80-120; chk('10',(QAB,g,F(3,2)*80)==(200,-150,120))
x=bisect(lambda x:(x-1)/math.log(x)-4/3,1.01,5); print(' 10 T_B/T_A=%.3f'%x); chk('10 feasible',1<x<5)
# 11
m=g_=k=F(1); d=m*g_/k; a=k*d/(3*m); Tn=2*m*(g_-a)
chk('11',(2*m*g_/k,Tn)==(2,F(4,3))); chk('11 taut',Tn>0)
# 12
V=F(1);v=V/201; chk('12',(V+v)/(V-v)==F(101,100)); chk('12 single',(V+V/100)/V==F(101,100))
chk('pts',sum([7.5]*4+[8.5]*4+[9]*4)==100)
import importlib.util
sp=importlib.util.spec_from_file_location('it','items.py'); it=importlib.util.module_from_spec(sp); sp.loader.exec_module(it)
from collections import Counter; print([q['ans'] for q in it.Q], Counter(q['ans'] for q in it.Q))
print('ALL OK' if ok else 'FAIL')
