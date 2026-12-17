# Polynomial Szemerédi in PA: finite parity certificate handoff

Companion to [the main checkpoint](polynomial-szemeredi-pa.md). This gives a direct arithmetic termination proof and an effective high-density time window, with a new numerical cutoff recorded below, not an arbitrary-density theorem.

## Laurent shift argument

For \(m\) points and degree \(d\), let \(R=\mathbb F_p[z_{ij}^{\pm1}:i<m,0\le j\le d]\). Let \(\Phi\) be the monomial automorphism sending each \(z_{ij}\) to \(z_{ij}z_{i,j+1}\) for \(j<d\), fixing the last column. Put \(B=\sum_i z_{i0}\). Then \(\Phi^tB=\sum_i\prod_j z_{ij}^{\binom tj}\).

The ascending chain \(J_n=(\Phi B,\ldots,\Phi^nB)\) stabilizes at \(J\) with \(\Phi J\subseteq J\). The ascending chain \(J\subseteq\Phi^{-1}J\subseteq\Phi^{-2}J\subseteq\cdots\) likewise stabilizes, so \(\Phi J=J\). Since \(\Phi B\in J\), we get \(B\in J\). Set all \(z_{i0}=1\) and divide by \(m\) in any characteristic not dividing \(m\). This gives a literal positive-time identity \(1=\sum_{t=1}^h C_t B_t\) for the binomial-basis translation polynomials, which specialize by assigning \(z_{ij}\) the translation \(\Delta^jP_i(0)\).

PA can implement these Laurent ideals as polynomial ideals with inverse variables and relations \(zw-1\) and compute Gröbner bases with membership witnesses. Strict ideal inclusion strictly increases leading monomial ideals, by division. Both Buchberger termination and stabilization of any computable increasing chain here reduce to Dickson's lemma for coded total programs: induct on the tuple dimension, using an infinitely repeated first coordinate if one exists and a computably selected strictly increasing subsequence otherwise. The next coordinate projection is again computed by a total program. For an increasing chain alleged not to stabilize, search for each next strict inclusion and select a new leading monomial; the resulting total program contradicts Dickson. This needs arithmetic induction, not an internally constructed algebraic closure. This is a paper argument, not a mechanized derivation.

## From certificate to a finite recurrence window

For three points use \(p=2\); let \(L\) count all multiplier monomials. For every dilation \(s\), the identity and union bound give \(\alpha\le\sum_t |\operatorname{supp} C_t|\Pr[\text{odd occupancy at }st]\), where \(\alpha\) is the density. With no triples, odd occupancy is singleton occupancy: its probability is \(3\alpha-2\sum_{\text{three pairs}}\mathrm{corr}_{st}\). Apply the finite inverse-Weyl block mixture in the main checkpoint to **one common dilation** \(s\): its uniform lower bound on the multiplier transform applies simultaneously to every pair polynomial at each certified \(t\), so each weighted average pair correlation is at least \(\alpha^2-\epsilon\). Thus \(\alpha/L\le3\alpha-6\alpha^2+6\epsilon\). For \(\delta>1/2-1/(6L)\), take \(\epsilon<\delta(6\delta-3+1/L)/6\). An effective window is \(h\) times the largest dilation in the mixture. For general \(m\ge3\) use any prime divisor of \(m-1\) and the occupancy inequality \(\mathbf1_{p\nmid N}\le N(m-1-N)\) when \(0\le N<m\).

## Quadratic torus-zero check

Over an algebraic closure of \(\mathbb F_2\) let \(B_t=1+x^tu^{t^2}+y^tv^{t^2}\). Times \(1,2,3,4,7\) suffice. Take square roots of \(B_2\) and fourth roots of \(B_4\). Compare these to the squares of \(B_1\) and of the square root of \(B_2\), respectively. If \(u\ne v\), the resulting two linear equations in \(x^2+x,y^2+y\) have nonzero determinant on the torus, so \(x=y=1\) and \(u+v=1\). Then \(u^9+v^9=1+uv(u^7+v^7)\), so \(B_3=0\) implies \(u^7=v^7\). The ratio \(u/v\) is in \(\mathbb F_8\), and \(u+v=1\) puts both in \(\mathbb F_8^*\), giving \(B_7=1\). If \(u=v\), the first two equations force \(u=v=1,x+y=1\), hence \(B_3=xy\ne0\). The exact certificate below uses precisely those five times.

## Exact 7,235-term certificate (Dec. 11)

The [literal artifact](quadratic-parity-7235.json) has multiplier support sizes 3,876, 2,619, 213, 524 and 3 for times 1, 2, 3, 4 and 7. Integer-multiplicity expansion in the original coordinates gives 10,300 distinct monomials before reduction mod 2, with origin multiplicity three and all others even. Thus it proves the identity with right-hand side 1. This improves the strict density cutoff from 0.499992929 to **10,852/21,705 ≈ 0.499976963833**, for coefficient- and modulus-uniform two-shift quadratic recurrence. For density δ strictly above this rational, use ε = δ(6δ−3+1/7235)/12 in the common finite inverse-Weyl mixture; the window is seven times its largest dilation. No window numeral was evaluated, and arbitrary density and mechanization remain open.

Run from this directory with Python's standard library:

```python
import base64
import json

with open("quadratic-parity-7235.json", encoding="utf-8") as f:
    c = json.load(f)
raw = base64.b64decode(c["data"], validate=True)
assert c["times"] == [1, 2, 3, 4, 7]
assert c["counts"] == [3876, 2619, 213, 524, 3]
assert len(raw) == 4 * sum(c["counts"])
pos, odd = 0, set()
for t, count in zip(c["times"], c["counts"]):
    support = set()
    for _ in range(count):
        a, b, d, e = tuple(x - c["exponent_bias"] for x in raw[pos:pos+4])
        pos += 4
        v = (a, b, d, e)
        assert v not in support
        support.add(v)
        for w in (v, (a+t, b, d+t*t, e), (a, b+t, d, e+t*t)):
            odd.symmetric_difference_update((w,))
assert odd == {(0, 0, 0, 0)}
```

## Dec. 13 delta: four-time, 143-term quadratic certificate

Mathematical addendum from the earlier handoff. The older cutoff remains as a historical check. This does not change the scope of the arbitrary-density audit.

In the same Laurent ring put (a=xu, b=yv, c=u^2, d=v^2), so (B_t=1+a^t c^{t(t-1)/2}+b^t d^{t(t-1)/2}). Let (U=ac^3, V=bd^3, T=1+aU+bV). Then (B_4=T^2), (B_3=1+a^2U+b^2V), and (B_7=1+U^7+V^7). The two identities are
```text
a(1+U) = B3 + bT + (1+aU)B1
b(1+V) = B3 + aT + (1+bV)B1.
```
Square them and put `GU=a^-2 sum_{j=0}^6 U^(2j)`, `GV=b^-2 sum_{j=0}^6 V^(2j)`. The resulting multipliers in `1=C1 B1+C3 B3+C4 B4+C7 B7` are
```text
C1 = B1 [GU(1+aU)^2 + GV(1+bV)^2]
C3 = B3 (GU+GV)
C4 = b^2 GU+a^2 GV
C7 = B7
```
Indeed the first three terms add to `(1+U^14)+(1+V^14)` by geometric telescoping. Independent expansion in the original exponents gives support sizes 84, 42, 14, 3. Among the 429 raw terms, 209 exponent vectors occur twice, two occur four times, and only the origin occurs an odd number of times (three).

The existing common-dilation transfer with (L=143) gives **strict cutoff (214/429 ≈ 0.4988344988)**, so 49.9% now suffices, uniformly in both coefficient lists and modulus for the quadratic two-shift instance. Use the existing mixture with `epsilon = delta*(6*delta-3+1/143)/12`; the window is seven times its largest dilation. The proof is not mechanized, the window numeral is unevaluated, and this does not verify the separate all-density candidate.

## Dec. 16 delta: 113-term quadratic certificate

See [the separate 113-term replay and count note](quadratic-parity-113.md). The four times stay the same; the strict density cutoff improves to 169/339. With the existing pair estimates, a single certified time has triple-origin fraction at least 1/1,808 at density 1/2. No evaluated time window or full multidimensional proof.
