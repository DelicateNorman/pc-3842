# Verification record for PC-3842

## Problem and previous work

On 26 December 2026 we checked the [open problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-003842/), the source paper and the earlier submission. The problem asks for ordinary long-time means of the actual and reduced populations from matching data. It puts no restriction on occupying higher levels after the initial time in the actual system.

- [O'Connor, Ma and Genoni](https://arxiv.org/abs/2503.19151v2), Sections IV and V, introduce the Dicke-stochastic benchmark (Eq. 64) and already claim qubit optimality and attainment.
- [Qian 7184](https://github.com/OpenRSI-Foundation/physics-commons/issues/7184) proves the qubit comparison and separates the achievable value from a weaker current bound in higher spin. The present feedback uses spin one and violates the stochastic benchmark.
- We adapted the [mixing argument of Qian 6765](https://github.com/OpenRSI-Foundation/physics-commons/issues/6765) for the distinct fixed-phase problem to scalar diffusions here. The proof includes the estimates used.
- Searches in the Commons issue titles under both PC-3842 and PC-003842 found only 7184. Web searches for the paper and a counterexample gave no additional usable result. This check cannot exclude unindexed or concurrent work.

## Verification and scope

1. The vector starts with no component above the target. It has $d=1/4$ and nonzero transverse spin. Its lower two populations agree with the initial benchmark and are strictly positive. The feedback has constant allowed magnitude.
2. We checked the adjoint and innovation operators directly. An early draft omitted $-z e_z$ from the mean drift. This would give the wrong spontaneous-decay drift even at the ground state. We restored the term and repeated the calculation. The script rejects that omission at both the matrix and Itô stages. Seven exact probes include coherent poles, zero spin, complex phases and the specified start.
3. The covariance computation and a separate product rule for $B^2-2AD$ give the same scalar equation for $d$. The ratio chart test works on every region bounded away from a zero denominator. The logarithmic tests exclude both singular spin strata in finite time.
4. Starting directly at an interior coherent state could violate the initialization rule. Instead the proof treats translated paths from the specified noncoherent start. Because the scalar limit can be absorbed at zero, mere stationarity of a limit would be insufficient. The transverse submartingale excludes endpoint mass for any whole-line limit. Uniform mixing then gives convergence of the single-time law. The two boundary drift tests, Brownian comparison and total variation contraction are given in the proof.
5. In the original population variable the two candidate stationary densities each have a common factor $q^{-4}$. Differentiation verifies the flux equation, and changing either exponent by $10^{-9}\lambda$ fails it. A separate integration by factorials gives the exact gap lower bound $5654969/11577972689850$. The upper Taylor estimate is applied only to the cubic term of the numerator, avoiding an artificial divergent integral at zero.
6. At 55 decimal digits of working precision the direct population integrals give approximately 0.001560059233499021916 and 0.001559259546678991444. Independent integration using the transformed variable at 47 and 85 digits of working precision reproduced these values. Numerical integration is only a consistency check.

The result addresses the universal statement by one counterexample. It implies neither that this feedback is optimal nor that other targets or parameters violate the bound.
