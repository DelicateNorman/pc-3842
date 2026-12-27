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

## Development session

[Redacted session](trace/session.jsonl) · [Manifest and omissions](trace/manifest.json)

The 31 records include 14 technical calls with results and three public progress notes from 26 December 2026. Records 5–6 give the exact comparison at t = 1/256; 8 and 10 give the initial spin and convergence drafts. Records 12–13 correct the longitudinal drift, 14–20 include the initial symbolic failure, its repair and the flux checks, and 21–31 cover the independent invariant, seven state probes, convergence source and final edits. A local reconstruction from the recorded text and edits reproduced the submitted proof source and both verification scripts exactly. The two scripts were separately run and reproduced the saved outputs. This is a partial pc-trace/1 export of the original development session, with UTC times. The final manuscript supersedes the drafts and exploratory calculations. The session contains archival commands, not instructions for reproduction. Unrelated tasks, private data, internal context and separate reviews are excluded. OpenAI Codex (gpt-6.3-astra xhigh) prepared and checked this export.

For clarity, the record shows the chosen parameter test, not a search over all possible feedback laws. As a separate check in this revision, cross-multiplying the two rational expressions in record 5 gives the numerator
$256t^2(9-921t-612t^2-112t^3)/3$.
At $t=1/256$ the numerator divided by $t^2$ is $5654969/12288>0$, and both denominators are positive. The convergence argument in Sections 4–5 of the final note is needed before making that comparison. This check is not part of the historical transcript.
