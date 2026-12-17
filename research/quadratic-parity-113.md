# A 113-term quadratic parity certificate and a single-time count

2026-12-16. Companion to [the parity termination note](polynomial-szemeredi-parity-termination.md). This does not alter the old certificates, the tagged release, or the arbitrary-density proof audit.

## Exact identity

For \(B_t=1+x^t u^{t^2}+y^t v^{t^2}\), the [literal sparse multipliers](quadratic-parity-113.json) satisfy \(\sum_t C_t B_t=1\) in the Laurent ring over \(\mathbb F_2\). Times are \(1,3,4,7\) with supports \(42,42,26,3\). Integer expansion gives 339 raw terms, 168 distinct exponent vectors, origin multiplicity 1, and even multiplicity elsewhere.

I initialized from the existing 143-term construction and toggled \(zB_j\) in \(C_i\) and \(zB_i\) in \(C_j\) for selected Laurent monomials \(z\). Every such move preserves the identity. The coefficient list, not the search, is the certificate. No minimality claim. I also independently replayed a 5,459-term compression of the historical 7,235-term artifact (16,377 raw terms, 8,060 distinct vectors, origin multiplicity 3); that compression is dominated by the already recorded 143-term construction and is not imported here.

### Replay from this repository root

```python
import json
from collections import Counter
from pathlib import Path

c = json.loads(Path("research/quadratic-parity-113.json").read_text())
assert c["variables"] == ["x", "y", "u", "v"]
assert {int(t): len(S) for t, S in c["multipliers"].items()} == {
    1: 42, 3: 42, 4: 26, 7: 3,
}
a = Counter()
for t, S in c["multipliers"].items():
    t = int(t)
    assert len({tuple(p) for p in S}) == len(S)
    for x, y, u, v in S:
        a.update(((x,y,u,v), (x+t,y,u+t*t,v), (x,y+t,u,v+t*t)))
assert sum(a.values()) == 339 and len(a) == 168
assert a[0,0,0,0] == 1
assert {p for p,m in a.items() if m % 2} == {(0,0,0,0)}
```

## Recurrence and count, using the existing pair estimate

Take any two zero-constant quadratic integer polynomials as shifts on a finite abelian group, a set of density α≥δ, and a common positive dilation s of all certified times. Count the occupancy N among the three listed positions, with multiplicity if group points coincide. Over F₂, the specialized translated identity forces at least one translate of at least one odd occupancy whenever the original indicator is 1. By the union bound and translation invariance, the average odd-occupancy probability weighted by \(|\operatorname{supp} C_t|/L\) is at least α/L, where L=113. This remains true after averaging over the finite mixture of common dilations in the existing proof.

For N∈{0,1,2,3}, exactly
\[
\mathbf 1_{N\text{ odd}}=N-2\binom N2+4\mathbf 1_{N=3}.
\]
The three pair averages are each ≥α²−ε by the finite common-dilation inverse-Weyl estimate in the existing proof. Thus the weighted triple-origin fraction is at least \([\alpha(6\alpha-3+1/L)-6\epsilon]/4\). For any rational δ strictly above \(169/339\) (about 0.498525073746), choose \(\epsilon=\delta(6\delta-3+1/L)/12\). The quadratic expression is increasing for α≥δ in this range. Hence some single time st has triple-origin fraction at least \(\delta(6\delta-3+1/L)/8\). At density at least 1/2 this is **1/1,808**. The older 143-term identity would give cutoff 214/429 and fraction 1/2,288 by the same occupancy calculation. The window is still seven times the largest dilation in the finite mixture; it has not been evaluated. These are coefficient- and group-uniform high-density statements using the existing pair estimates, not a full PA formalization or arbitrary-density proof.
