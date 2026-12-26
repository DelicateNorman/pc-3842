---
title: "A spin-one counterexample to the Dicke-stochastic fidelity bound"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-3842"
---

# Counterexample

In [PC-3842](https://openrsi.foundation/openrsi-physics/commons/p/PC-003842/) take
$$
        l=1,\quad m_T=0,\quad \gamma=1,\quad \kappa=1/2,\quad
        a=u_{\max}=1/16 .
$$
Start with $(|1,-1\rangle+|1,0\rangle)/\sqrt2$ and with populations $1/2,1/2$ in the reduced process. Let $s=(x,y,z)$ denote the conditional means of the three spin components, and $R=\sqrt{x^2+y^2}$. Use
$$
                 H=a(yJ_x-xJ_y)/R .                              \tag{1}
$$
This is an allowed causal Hamiltonian of fixed amplitude. Use $-aJ_y$ if $R=0$, a set shown below to be inaccessible in finite time from our start.

**Theorem.** Both limiting means in the question exist for this choice, and
$$
             F_{\rm ss}=\frac{768}{492289}
                >\frac{36679}{23518650}\ge B_{\rm DS}.
$$
In particular the proposed universal upper bound is false.

O'Connor, Ma and Genoni [1] introduce the stochastic benchmark and already assert its attainment and optimality for the qubit. Qian [2] proves a qubit comparison and a strict gap below the current relaxation in general spin. Here the target has a physical level above it, omitted in the benchmark. The control pumps the spin upward and does not switch at the target. At this particular monitoring ratio the full pure state approaches the spin-coherent states. That yields a different scalar diffusion from the one on the two retained levels.

# Spin-one identities

All calculations use the Itô equation of the question. The dynamics preserves purity, as follows by applying the product rule to $\rho^2-\rho$ or by the normalized pure-state equation below. Let
$$
 C_{ij}=\tfrac12\langle J_iJ_j+J_jJ_i\rangle-s_i s_j,
 \qquad d=1-|s|^2,\qquad e=e_z .
$$
The drift of $s$ and its three noise columns in order $x,y,z$ are
$$
 \begin{split}
 b&=\Omega\times s+C e+zs-(2+z)e-\tfrac34(s-ze),
       \qquad \Omega=a(y,-x,0)/R,\\
 M&=\sqrt2\left(C+\tfrac12(z I-e s^\top)\right).
 \end{split}                                                     \tag{2}
$$
Indeed the adjoint decay dissipator on $J_x$ gives $(J_zJ_x+J_xJ_z-J_x)/2$ and similarly on $J_y$. On $J_z$ it gives $J_z^2-J_z-2I$. The additional dephasing drift is $-1/4$ times each transverse component. For the first noise column the Hermitian part contributes $\sqrt2 C_{ix}$ and the commutator contributes $(z\delta_{ix}-x\delta_{iz})/\sqrt2$. The second follows with $y$, and the last is $\sqrt2 C_{iz}$.

For any pure spin-one state, $0\le d\le1$. When $s\ne0$, rotate it to the third axis. In the ordered basis $|1,1\rangle,|1,0\rangle,|1,-1\rangle$ write the rotated vector as $(A,B,D)$. Vanishing transverse mean requires $\bar A B+\bar B D=0$. If $B\ne0$ this would give $|A|=|D|$ and zero longitudinal mean. Thus $B=0$. It follows that
$$
        C s=d s,\qquad
        \operatorname{spec}(C)=\{d,(1+\sqrt d)/2,(1-\sqrt d)/2\}.
$$
Indeed the longitudinal variance is $d$, the mixed entries with that axis vanish, and the transverse block has both diagonal entries $1/2$ after choosing the relative phase imaginary, with off-diagonal magnitude $|AD|=\sqrt d/2$. In particular
$$
           \left\|C-\tfrac12(I-ss^\top)\right\|_{\rm op}
                   \le\sqrt d .                                \tag{3}
$$
The identities extend by continuity. At $d=0$ they give the aligned spin-coherent states.

Applying Itô's formula to $|s|^2$ gives
$$
   2s\cdot b+\operatorname{Tr}(M M^\top)
     =2\operatorname{Tr}(C^2)-|s|^2=2d(1+d),
             \qquad s^\top M=\sqrt2\,d s^\top .
$$
Here $\operatorname{Tr}C=2-|s|^2$ and the cross term with $C$ in the squared noise cancels the terms involving $C e$ and $z$. Consequently
$$
        \mathrm{d}d_t=-2d_t(1+d_t)\,dt-2\sqrt2\,d_t s_t^\top\,dW_t.        \tag{4}
$$
Initially $d=1/4$. Neither endpoint of $(0,1)$ is hit before or at any finite localization limit. The drift of $\log d$ is $-6+2d$, and that of $\log(1-d)$ is $2d$. Both logarithms are nonpositive with drifts bounded below, so stopping before either logarithm reaches $-m$ gives an exit probability by time $T$ at most $C_T/m$. In particular after establishing global existence we have $\mathbb E d_t\le d_0 e^{-2t}$.

# No singular switch is reached

For clarity on existence, one pure-state realization uses the three measurement operators
$$
             L_x=J_-/\sqrt2,\quad L_y=iJ_-/\sqrt2,\quad L_z=J_z/\sqrt2.
$$
With $\lambda_j=\operatorname{Re}\langle L_j\rangle$, evolve the vector by the noise columns $(L_j-\lambda_j)\psi$ and drift
$$
     \left(-iH-\tfrac12\sum_j
             (L_j^\dagger L_j-2\lambda_j L_j+\lambda_j^2 I)\right)\psi .
$$
Itô multiplication preserves the norm and gives exactly the required density equation. The coefficients are smooth for $R>0$ and uniformly bounded on the unit sphere there, so a maximal solution has a continuous limit at any finite lifetime, by bounded drift and quadratic variation.

Use the same letters $(A,B,D)$ now in the original, unrotated basis. One independent check of (4) is to write $\Delta=B^2-2AD$. Direct expansion using normalization gives $d=|\Delta|^2$. Since $\lambda_j=s_j/\sqrt2$, the vector equation and the product rule give
$$
       \mathrm{d}\Delta=-2\Delta\,dt-\sqrt2\,\Delta\,s^\top dW ,
$$
which recovers (4) by taking the squared modulus.

If $R$ went to zero at finite lifetime, (4) excludes $s=0$ and $|s|=1$ there. The same transverse-mean calculation would give $B=0$, with $A,D$ both nonzero. In any chart $|A|>\varepsilon$ the complex ratio $Z=B/A$ has bounded drift depending on $\varepsilon,a$ and noise
$$
                dW_x+i\,dW_y-Z\,dW_z/\sqrt2.
$$
This follows by cancellation of the scalar normalization terms in the quotient. The covariance on the real plane is $I+ZZ^\top/2$ using real coordinates.

The point zero is inaccessible in this chart even for bounded adapted drift. For $\xi=|Z|$ small, $-\log\xi-K\xi$ has generator bounded above by zero for sufficiently large $K$. Indeed the planar Laplacian of the log vanishes away from zero, the drift costs at most $C/\xi+CK$, and the Laplacian term of $-K\xi$ gives $-K/(2\xi)$. The extra radial covariance contributes only $1/4$. Choose $K$ first and then the outer radius. Stopping the shifted nonnegative test before chart exit or at $\xi=\delta$ excludes convergence to zero there as $\delta\downarrow0$. A countable choice of chart thresholds and rational starting times covers any putative finite approach to such a point. Before the approach $B\ne0$ because $R>0$. This proves global existence, pathwise uniqueness along the solution, and the claimed decay of $\mathbb E d_t$.

# Two scalar diffusions

On the coherent set put $p=(1+z)/2$. There $C=(I-ss^\top)/2$ and $R=2\sqrt{p(1-p)}$. Equation (2) gives the scalar drift and half-variance
$$
       b_1(p)=a\sqrt{p(1-p)}-p(2-p),\qquad
       A_1(p)=p^2(1-p).                                         \tag{5}
$$
In fact the control part of the $z$ drift is $aR$, continuous even at zero transverse mean. The $z$ noise row is $\sqrt2(-px,-py,(1-z^2)/2)$ on the coherent set. The target probability on that set is
$$
                 1-\langle J_z^2\rangle=2p(1-p).
$$
Section 5 proves that (5) governs the limiting distribution from the required noncoherent start.

For the benchmark let $q$ be its target population. The unique retained link has strength $\sqrt2$. In the equation of the question the two noise coefficients for $q$ are $-2q\sqrt{q(1-q)}$ and $\sqrt2 q(1-q)$. Thus the benchmark has drift and half-variance
$$
       b_2(q)=\sqrt2 a\sqrt{q(1-q)}-2q,\qquad
       A_2(q)=q^2(1-q^2).                                       \tag{6}
$$
The two noises can equivalently be combined into one by an adapted orthogonal rotation.

We detail the elementary convergence facts needed for both generators $A_i\partial^2+b_i\partial$ on the open unit interval. Both have smooth coefficients there with positive variance. Neither endpoint is accessible from inside. Near zero the generator of $-\log q$ is bounded above. Near one use $-\log(1-q)-K\sqrt{1-q}$ for sufficiently large $K$, using $q$ for the generic scalar variable. Indeed for $h=1-q$ the inward drift and half-variance are $c-O(\sqrt h)$ and $ch+O(h^2)$ with $c=1,2$ respectively. The log drift is at most $O(h^{-1/2})$ and the drift of $\sqrt h$ is $c/(4\sqrt h)+O(1)$. Combine the two tests smoothly and stop before either endpoint.

The transition probabilities converge uniformly in the interior start to a unique stationary law. We adapt the mixing argument of Qian [3] to the scalar interval. Near zero the generator of $\sqrt q$ is bounded below by a positive constant since $a>0$. Near one the generator of $1-q$ is also bounded below by a positive constant. Stopping these tests upon reaching a small fixed interior band $[\varepsilon,1-\varepsilon]$ or at time one shows probability at least $1/2$ of reaching the band by time one, uniformly over starts, by taking $\varepsilon$ small. Indeed the stopped tests on the respective outer pieces are at most $\sqrt\varepsilon$ and $\varepsilon$.

From that band over any time in $[1,2]$ the transition probability to any Borel subset $E$ of the band is at least $c_0\nu(E)^2$, for a fixed $c_0>0$ and uniform band probability $\nu$. To see this, work on a slightly larger compact band and change coordinate with derivative $1/\sqrt{2A_i}$. Until exit this gives unit noise and bounded drift. Brownian motion staying inside the larger interval and ending in the transformed $E$ has probability at least a constant times $\nu(E)$ by the Gaussian density and a Brownian bridge staying in a fixed tube around the joining segment. Girsanov with stopped bounded drift and Cauchy–Schwarz give the squared lower bound since the inverse likelihood has uniformly bounded second moment. Combining with the hitting estimate yields the same bound with half the constant at time two from all starts. Thus any pair of time-two transition laws have total variation distance uniformly below one, by applying the bound to an event or its complement of band mass at least $1/2$. Decomposing signed differences into positive and negative parts gives strict contraction on probability measures. Completeness and semigroup commutation give the asserted unique stationary law and uniform convergence in continuous time.

The invariant densities are proportional to
$$
             A_i^{-1}\exp\left(\int b_i/A_i\right).              \tag{7}
$$
Indeed stationarity gives $(A_i\mu_i)'=b_i\mu_i$ on the interval in distributions, with zero constant of integration since the identity holds on the real line after one more derivative and the measures are compactly supported. To obtain this identity one uses smooth tests on the closed interval with bounded derivatives. Dividing by the integrating factor gives (7).

# Passing from the actual start to (5)

We give details since the scalar equation has a degenerate coefficient at zero, and an absorbing solution there would change the answer.

Take any sequence of times tending to infinity and translate the full state paths to center those times at zero. On every compact time interval these translates are tight in the uniform path topology by the bounded coefficients and fourth-moment increment estimate $C|t-s|^2$ for intervals of length at most one. Pass to a subsequential limit on the entire time line by compact exhaustion. By (4), continuity and rational times, every limiting path lies on $d=0$ almost surely. In that limit $p$ solves the martingale problem for (5) on the closed interval. Indeed before taking the limit its drift and variance are bounded continuous functions of the state, since the only occurrence of (1) in them is $aR/2$. Thus the martingale increment identities against bounded continuous functions of the past pass to the limit for every smooth scalar test.

There is one further inequality. In the original process the radial drift of $R$ is at least
$$
                    -az+(z/2-3/4)R-\sqrt d.
$$
This follows from (2) and (3) by taking the outward radial component of the transverse drift. The transverse norm is convex, so the Itô correction is nonnegative. Subtracting the integral of this lower bound from $R$ gives a submartingale by localization and bounded convergence on finite intervals. The bound is continuous on the state space, so in the limiting path law we have
$$
 R_t-\int_{t_0}^t [-az_s+(z_s/2-3/4)R_s]\,ds
                \quad\text{a submartingale for }t\ge t_0.        \tag{8}
$$

Once the limiting path is interior it almost surely never reaches either endpoint in finite future time by the stopped tests above, applied conditionally. This assertion at all rational starting times suffices by continuity. From $p=0$ at any deterministic time, the conditional expectation of $p$ a time $t$ later is at most $at$ by (5), and that of $R$ at most $2\sqrt{at}$. Hence the conditional expectation of the integrand in (8) at that later time is at least
$$
                    a-2a^2t-\tfrac52\sqrt{at}.
$$
Choose a fixed $\tau>0$ small enough that this is at least $a/2$ for $0\le t\le\tau$. Then the conditional probability of being interior after time $\tau$ is at least $a\tau/2$, since $R\le1$ and $R$ vanishes at the endpoints. The endpoint $1$ cannot persist for an interval since the drift there is $-1$ and variance zero. More explicitly, from $1$ the mean distance from $1$ at time $t$ is at most $2t$ by (5), so the conditional expected drift tends uniformly to $-1$ as $t\downarrow0$ by continuity. Thus for a possibly smaller $\tau$ the conditional expectation of $1-p_\tau$ is at least $\tau/2$ from that endpoint. A path starting at one cannot get to zero without entering the interior, so this gives another positive lower bound for entering the interior.

Iterate these conditional estimates from times $-j\tau$ up to time zero. Since the limiting law exists on the entire time line, it follows that $p_0$ is interior almost surely. The same holds at every fixed time. Conditional on an interior value the future law is uniquely determined by the smooth interior diffusion and inaccessibility. Starting arbitrarily far in the past and using uniform convergence from Section 4 now identifies the law at zero as (7) for $i=1$. This works for every subsequential limit. Thus the actual target mean converges to the stationary expectation of $2p(1-p)$, independently of the degeneracy at zero.

# Exact separation

For either scalar variable $q$ put $\lambda=\sqrt{(1-q)/q}$. Direct substitution in (7) gives densities in $\lambda>0$ proportional respectively to
$$
 \begin{split}
 &\lambda(1+\lambda^2)^2\exp(-2a\lambda),\\
 &\lambda(1+\lambda^2)^2
     \exp(-2\sqrt2 a\lambda+2a\arctan(\lambda/\sqrt2)).
 \end{split}                                                     \tag{9}
$$
For both densities the factor before the exponential becomes proportional to $q^{-4}$ in the original variable. In the second expression the contribution of the control to $(b_2/A_2)dq$ is $-2\sqrt2 a(1+\lambda^2)/(2+\lambda^2)\,d\lambda$. The targets are $2\lambda^2/(1+\lambda^2)^2$ and $1/(1+\lambda^2)$, respectively.

Integrating the first density using factorials gives
$$
         F_{\rm ss}=\frac{48a^2}{120+48a^2+16a^4}.
$$
For the second set $w=2\sqrt2 a\lambda$, $t=a^2$. Dropping a constant factor gives
$$
 B_{\rm DS}=8t\,
 \frac{\int_0^\infty(w^3+8tw)e^{-w}H(w)\,dw}
      {\int_0^\infty(w^5+16tw^3+64t^2 w)e^{-w}H(w)\,dw},
 \qquad H(w)=\exp(-2a\arctan(4a/w)).
$$
For all $w>0$ we have
$$
       1-8t/w\le H(w)\le
       1-8t/w+32t^2/w^2+(128/3)t^2/w^3 .
$$
Use $x-x^3/3\le\arctan x\le x$ and $1-u\le e^{-u}\le1-u+u^2/2$ for nonnegative arguments. Apply the upper estimate only to the $w^3$ term of the numerator and use $H\le1$ for the other term. Apply the lower estimate to the entire denominator. This gives at $t=1/256$ a positive denominator and
$$
 B_{\rm DS}\le8t\,
        \frac{6-8t+(224/3)t^2}{120-96t-192t^2-512t^3}
       =\frac{36679}{23518650}.
$$
The actual value exceeds this bound by $5654969/11577972689850$. All inequalities here are analytic or rational. In particular the small separation needs no simulation or numerical quadrature.

# References

1. E. O'Connor, H. Ma and M. G. Genoni, [Bounding fidelity in quantum feedback control: theory and applications to Dicke state preparation](https://arxiv.org/abs/2503.19151v2), Sections IV and V.
2. Q. Qian, [Sharp stochastic comparison for a qubit and a strict current-bound gap for all nontrivial Dicke targets](https://github.com/QingyunQian/OpenProblemHunter/blob/845b934ef5f824b76d24c712c25dda77eb5174e7/problems/PC-003842-result/proof.md), [submission 7184](https://github.com/OpenRSI-Foundation/physics-commons/issues/7184).
3. Q. Qian, [Local bang-bang excitation is optimal to every algebraic order at weak fixed-phase drive](https://github.com/QingyunQian/OpenProblemHunter/blob/76fb43607b19cd60a4cdf730921dc6ad11d0d5ab/problems/PC-003843-result/proof.md), [submission 6765](https://github.com/OpenRSI-Foundation/physics-commons/issues/6765).
