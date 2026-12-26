"""Spin-one filter identities from 3-by-3 matrices, with negative controls."""
import sympy as s
I=s.I
rt=s.sqrt(2)
flat=s.eye(3)
lower=s.Matrix([[0,0,0],[rt,0,0],[0,rt,0]])
spin=[(lower+lower.H)/2,(lower.H-lower)/(2*I),s.diag(1,0,-1)]
L=[lower/rt,I*lower/rt,spin[2]/rt]
axis=s.Matrix([0,0,1])
u,v=s.symbols('u v',real=True)
H=u*spin[0]+v*spin[1]
def require(v):
    if not v:raise ArithmeticError("identity failure")
def same(A,B):
    return all(s.expand(x)==0 for x in A-B)
def anti(A,B):return (A*B+B*A)/2
def adj(O):
    return I*(H*O-O*H)+sum((D.H*O*D-anti(O,D.H*D) for D in L),s.zeros(3))
# Coefficients on all density matrices. State scalar products left symbolic.
for i,J in enumerate(spin):
    expected=(v*spin[2] if i==0 else -u*spin[2] if i==1 else u*spin[1]-v*spin[0])
    expected+=anti(J,spin[2])-(s.Rational(3,4)*J if i!=2 else 2*flat+J)
    require(same(adj(J),expected))
    if i==2:require(not same(adj(J),expected+J))
    for j,D in enumerate(L):
        target=rt*anti(J,spin[j])
        target+=(int(i==j)*spin[2]-int(i==2)*spin[j])/rt
        require(same(J*D+D.H*J,target))
print("All spin drift and noise operators passed, omitted longitudinal term rejected")

# Cartesian spin covariance calculations before substituting spectral data.
x,y,z=s.symbols('x y z',real=True)
S=s.Matrix([x,y,z])
d=1-S.dot(S)
a,b,c,h,k=s.symbols('a b c h k',real=True)
C=s.Matrix([[a,h,k],[h,b,c],[k,c,1+d-a-b]])
drift=s.Matrix([u,v,0]).cross(S)+C*axis+z*S-(2+z)*axis-s.Rational(3,4)*(S-z*axis)
noise=rt*(C+(z*flat-axis*S.T)/2)
ito=2*S.dot(drift)+s.trace(noise*noise.T)
formula=2*s.trace(C*C)-S.dot(S)
require(s.expand(ito-formula)==0)
require(s.expand(ito+2*z**2-formula)!=0)
require(same(S.T*noise,rt*S.T*C))
D=s.symbols("D",positive=True)
spectrum=2*(D**2+(1+D)/2)-(1-D)
require(s.expand(spectrum-2*D*(1+D))==0)
def gen(f):
    return s.factor(-2*D*(1+D)*s.diff(f,D)+4*D**2*(1-D)*s.diff(f,D,2))
require(s.expand(gen(s.log(D)))==-6+2*D and gen(s.log(1-D))==2*D)
print("Covariance drift, both logarithmic tests and second sign control passed")

# Independent representation in the vector equation.
A,B,F=s.symbols('A B F')
psi=s.Matrix([A,B,F])
G=s.Matrix([[0,0,-1],[0,1,0],[-1,0,0]])
ls=S/rt
dr=-I*H*psi
for j,T in enumerate(L):
    dr-=(T.H*T-2*ls[j]*T+ls[j]**2*flat)*psi/2
cols=[(T-ls[j]*flat)*psi for j,T in enumerate(L)]
invariant=(psi.T*G*psi)[0]
Ito=(2*psi.T*G*dr)[0]+sum((d0.T*G*d0)[0] for d0 in cols)
require(s.expand(Ito+2*invariant)==0)
for j,t in enumerate(cols):
    require(s.expand(2*(psi.T*G*t)[0]+rt*S[j]*invariant)==0)
    coeff=s.cancel(t[1]/A-B*t[0]/A**2)
    require(s.simplify(coeff-[1,I,-B/(rt*A)][j])==0)
aa,bb,ff=s.symbols("aa bb ff")
norm=A*aa+B*bb+F*ff
require(s.expand(norm**2-(A*aa-F*ff)**2-2*(aa*B+bb*F)*(bb*A+ff*B)
                 -invariant*(bb**2-2*aa*ff))==0)
print("Vector invariant and projective chart noise passed")

p=s.symbols("p",positive=True)
C0=(flat-S*S.T)/2
Zhalf=noise[2,:].subs({a:C0[0,0],b:C0[1,1],c:C0[1,2],h:C0[0,1],k:C0[0,2]})
def sphere(q):
    return s.factor(s.rem(s.expand(q),x*x+y*y+z*z-1,x).subs(z,2*p-1))
require(sphere(Zhalf.dot(Zhalf)/8)==s.factor(p*p*(1-p)))
require(sphere((C0[2,2]+z*z-2-z)/2)==s.factor(-p*(2-p)))
require(sphere(1-C0[2,2]-z*z)==s.factor(2*p*(1-p)))
print("Coherent drift, half variance and target passed")

# Exact probes include initial state, zero spin, poles, and complex phases.
for j,trial in enumerate(([0,1,1],[1,0,1],[0,0,1],[1,0,0],
                          [2+I,4-I,3*I],[-3*I,2,7-I],[1,rt*I,-1])):
    vv=s.Matrix(trial)
    def avg(Op):return s.simplify((vv.H*Op*vv)[0]/vv.dot(vv.conjugate()))
    S0=s.Matrix(list(map(avg,spin)))
    C1=s.Matrix(3,3,lambda i,k:avg(anti(spin[i],spin[k])))-S0*S0.T
    d1=s.simplify(1-S0.dot(S0))
    if j<4:require(d1==[s.Rational(1,4),1,0,0][j])
    if j==2:require(avg(adj(spin[2]))==0)
    require(same(C1*S0,d1*S0))
    t=s.symbols('t')
    require(s.expand((t*flat-C1).det()-(t-d1)*((t-s.Rational(1,2))**2-d1/4))==0)
print("Seven exact state probes passed including both singular spin strata")
