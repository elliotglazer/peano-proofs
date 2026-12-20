# Rational abc with Σ₁ induction

20 December 2026 · Scope of `abc-isigma1-v1.0.0`

## Question

Give one informal first-order $I\Sigma_1$ proof for all integers $N\ge2$ and coprime positive integers $a,b$, with $c=a+b$ and $R$ the product of the distinct prime divisors of $abc$. Put $T_0(x)=x$, $T_{j+1}(x)=2^{T_j(x)}$ and $K(N)=T_4(168N+590)$. The requested conclusion is
$$
 c\le K(N)\quad\text{or}\quad c^{N-1}\le R^N .
$$
The input $N$ can be nonstandard. All functions in the sentence have primitive recursive definitions. In the language of arithmetic one forbids a code of a successful counterexample computation. A comparison outside the cutoff is strict on the height side.

We will also track whether the same construction gives $c^{100N-99}\le R^{100N}$ for $c>K(N)$ and an exact finite search for the best constant at rational loss $u/v>0$. These are separate claims. The search should return a maximizing triple and the numerator and denominator of the *powered* constant. The paper need not expand the search.

## Proof and materials

Use the [PA argument](../../releases/v1.28.0/abc4.tex) for the explicit scales, the [Fermat manuscript](../../releases/flt-isigma1-v1.0.0/flt.tex) for the arithmetic of the comparison at one prime, and the [proof of the adelic comparison](../../releases/v1.28.0/erh-isigma1.tex) with its [finite constructions](../erh/erh.tex). Check the actual proofs in the weaker theory. No arithmetical conclusion of a paper about Fermat, zeros or Vojta is a hypothesis. The target has no additional number theoretic assumptions. No formal derivation, optimality of the cutoff or three-exponential estimate is proposed.

The [manuscript](../../releases/abc-isigma1-v1.0.0/abc.tex) and [PDF](../../releases/abc-isigma1-v1.0.0/abc.pdf) belong in `releases/abc-isigma1-v1.0.0`. The [applications](VERIFICATION.md), [findings](FINDINGS.md), [arithmetic checks](CHECKS.md) and [research handoff](RESEARCH.md) belong in `research/abc-isigma1`. The intended destination is the Peano Proofs collection, with the same visibility for the paper, mathematical notes and verification materials. Preserve prior editions and the scope of their reviews. Include only research materials suitable for release.
