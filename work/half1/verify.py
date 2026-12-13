from fractions import Fraction as F
import math
ok=True
def chk(n,c):
    global ok
    print(('OK ' if c else 'XX ')+n); ok&=bool(c)
chk('1 W',9-7==2); chk('1 e',F(2,9)!=F(2,7)); chk('1 e2',F(3,9)==F(1,3))
chk('2 p ratio',F(1)/F(2,3)==F(3,2))
V=F(1);v=V/5
chk('3 f',V/(V-v)==F(5,4)); chk('3 lam',(V-v)/V==F(4,5))
chk('4',(F(1,4),F(10,2),F(10,4))==(F(1,4),5,F(5,2)))
chk('5',F(6,3)*5==10)
# 6: nR T0 = P0V0 ; B: PV=2, C: PV=1
chk('6 W', 1*(2-1)==1); chk('6 Q', F(3,2)*(2-1)==F(3,2)); chk('6 net<1', 1-math.log(2)<1)
chk('7 e',F(9-7,9)==F(2,9)); chk('7 ratio',F(6,4)==F(3,2))
# 8
L=1;v=F(1);vs=v/11
fA=5*v/(4*L); fB=3*v/(2*L); f=fB*(v-vs)/v
chk('8 A',f*v/(v+vs)==fA); chk('8 f',f==F(15,11))
e=F(3,30); chk('9',F(12)/(3*e)-2*e*40==32)
V=5;vv=1; chk('10',F((V-vv)*(V+2*vv),(V-2*vv)*(V+vv))==F(14,9))
# 11 k L = 3mg
m=g=L=F(1);k=3*m*g/L; A=L-m*g/k
chk('11 A',A==F(2,3)); chk('11 T',m/k==L/(3*g)); chk('11 F',k*A==2*m*g)
lam=10*4; chk('12',(lam,lam/4)==(40,10))
pts=[7.5]*4+[8.5]*4+[9]*4; chk('pts',sum(pts)==100)
print('ALL OK' if ok else 'FAIL')
