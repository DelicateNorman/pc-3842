"""Flux and integral checks independent of the spin-operator calculation."""
from fractions import Fraction as F
from math import factorial
import sympy as s
import mpmath as m

def require(x):
    if not x:raise ArithmeticError("verification failed")

l,a=s.symbols('l a',positive=True)
q=1/(1+l*l)
d=s.diff(q,l)
# Differential equation (A*w)'=b*w in q variable.
for i in [1,2]:
    if i==1:
        A=q*q*(1-q)
        b=a*l*q-q*(2-q)
        response=-2*a*l
    else:
        link=s.sqrt(2)*l*q
        noises=(-s.sqrt(2)*q*link,s.sqrt(2)*q*(1-q))
        A=s.factor(sum(v*v for v in noises)/2)
        b=a*link-2*q
        response=-2*s.sqrt(2)*a*l+2*a*s.atan(l/s.sqrt(2))
    mu=-l*(1+l*l)**2/d
    def residual(R):
        return s.simplify(s.diff(A*mu,l)+A*mu*s.diff(R,l)-d*b*mu)
    require(residual(response)==0)
    require(residual(response+a*l/s.Integer(10)**9)!=0)
print("Both stationary fluxes verified and two modified exponents rejected")

a=F(1,16)
t=a*a
def weighted(j):return F(factorial(j))/(2*a)**(j+1)
actual=2*weighted(3)/(weighted(1)+2*weighted(3)+weighted(5))
def integrate(A,B):
    return sum(u*v*factorial(i+j) for i,u in A.items() for j,v in B.items())
top=integrate({3:1},{0:1,-1:-8*t,-2:32*t*t,-3:128*t*t/3})+8*t
base=integrate({5:1,3:16*t,1:64*t*t},{0:1,-1:-8*t})
require(base>0)
upper=8*t*top/base
require(actual==F(768,492289))
require(upper==F(36679,23518650))
require(actual-upper==F(5654969,11577972689850)>F(488,10**9))
print("Exact values",actual,upper,actual-upper)

# Recalculate at high precision in q, without the scaled integration variable.
m.mp.dps=55
u=m.mpf(1)/16
def avg(actual):
    def f(x):
        l=m.sqrt((1-x)/x)
        g=-2*u*l if actual else -2*m.sqrt(2)*u*l+2*u*m.atan(l/m.sqrt(2))
        return m.exp(g)/(x**4)
    pts=[0,m.mpf('.00001'),m.mpf('.0001'),m.mpf('.001'),m.mpf('.01'),m.mpf('.1'),1]
    return m.quad(lambda x:f(x)*(2*x*(1-x) if actual else x),pts)/m.quad(f,pts)
val1,val2=avg(True),avg(False)
require(abs(val1-m.mpf(actual.numerator)/actual.denominator)<m.mpf('1e-35'))
require(val2<m.mpf(upper.numerator)/upper.denominator)
print("Numerical only",m.nstr(val1,22),m.nstr(val2,22),m.nstr(val1-val2,17))
