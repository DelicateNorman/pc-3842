# A spin-one counterexample to the Dicke-stochastic fidelity bound

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Selected activities](trajectory.md)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions as solvers of [PC-3842](https://openrsi.foundation/openrsi-physics/commons/p/PC-003842/).

With spin one, target zero, decay rate one, monitoring strength $1/2$ and drive $1/16$, both limiting means exist from a common allowed initialization. The physical feedback achieves $768/492289$, strictly above the benchmark upper estimate $36679/23518650$. This refutes the universal inequality. No optimality of this feedback is claimed.

## Checks

The proof is analytic. There is no designated checking program. The supplementary scripts can be run from this directory with Python 3.12.

~~~sh
python3 -m pip install sympy==1.14.0 mpmath==1.3.0
python3 -B submission/symbolic.py
python3 -B submission/separation.py
~~~

[Spin checks](symbolic.txt) start from three-by-three matrices, include a second calculation with the complex quadratic invariant and test seven pure states. [Integral checks](separation.txt) verify the probability fluxes and the rational separation, then integrate in the original population variables for comparison. Both scripts include negative controls. Convergence and the boundary arguments require the written proof.

OpenAI Codex (gpt-6.3-astra high) assisted research, derivation, writing and verification.
