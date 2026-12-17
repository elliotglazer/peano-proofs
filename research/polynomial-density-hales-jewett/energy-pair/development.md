# Original derivation

## EN-D1. The change of strategy

The immediate question suggested by HJ-H §25.1 was whether an
energy maximizer for active tests can be retained at every original
singleton assignment. Here HJ-H is Ryan Alweiss, *Polynomial density
Hales–Jewett. A proposed proof*, [2612.02600v1](https://hexagonmath.org/pdf/2612.02600v1),
13 December 2026, PDF digest
`218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6`.
The proposed argument is only motivational. No verification was
assumed. Consulted passages include §§24–27 on mixed tests and
§30 on products.

The earlier square proof allowed weights on a binary edit orbit
whose average over physical placements was nearly one in $L^2$.
For the present application one could force the test letter $\beta$
on each chosen block before evaluating the weight. This would make
the rule independent of the requested singleton settings, formally.
But in proving that all the old marginals survive, one needs bounds
on the average weight **seen at each other singleton assignment**.
In a joint table, each alternate reading may depend on which
positions were prescribed. A bound proved for the all-$\beta$
reading leaves this interaction open. I considered conditioning
on disjoint replicas and on latent covariance fields at the other
settings. I did not use such a lift. The decisive input instead is
the partial flatness from the common auxiliary construction in
[split.tex](../pair-price/split.tex). It turns an average variance
on the single background into a restriction on every proper split.
The full-alphabet assumptions enter that preceding input.

## EN-D2. Variance in a split

If $H=E\oplus A$ orthogonally, partial averaging in $A$ gives the
diagonal of the $E$ density matrix after multiplication by a random
off-diagonal quadratic phase followed by Fourier transformation.
A small variance should force the density matrix to be diffuse.
Taking the Fourier coefficient at $r$ gives the modified diagonal
of $\rho$ evaluated at $Cr$. At typical $r$, random symmetric bit
mixing fills the orthocomplement of the skew rows $Tr$. Using the
alternating rows alone, as in the independent-loop argument, misses
terms. One surviving term is $\operatorname{tr}(\rho^2)$ and another
in exponent two is nonnegative. The rest might cancel the first.
For these the four strings form a self-annihilating relation.
Spectrally truncate the two copies of $\rho$ at a fixed threshold.
A large eigenvector has controlled cyclic projections by contraction
against its other singular vector. Then a degenerate cut is small
by cyclic diffuseness. A proper two-slot link is small by the
induction on summand size. The remaining three-slot term is small
by the fourth Weyl sum. This leaves that fourth-sum assumption on
proper summands.

## EN-D3. Removing the fourth-sum assumption

Suppose a large Weyl statistic gives overlap with a quadratic ray.
At an edge word $C$ the transformed ray is supported on fraction
$1/I(C)$, where $I(C)$ is the size of its restricted radical.
Thus large $I$ is incompatible with the flat diagonal, and moments
of $I$ are controlled by the original wave. The missing assertion
is that large radical sizes occur with positive probability.
I counted ordered $k$-tuples in the radical using the same mixing
formula on $E^k$. Scalar skew matrices already supply
$e^{k(k-1)/2}$ contributions. Extra endomorphisms may carry phases.
The useful device is to spend a bounded index once, before $k$,
on the finite list of single-coordinate summand endomorphisms.
First force those with bounded domain defects to act into $S$.
Next kill the bounded bilinear and polar ranks, imposing one
additional kernel when a quadratic has become additive. Every
remaining unbounded defect has small domain or small quadratic
average. This costs at most $D_0^k$ against the superexponential
number of scalar skew matrices. The positivity used to restrict
the sum is available on tuples before summing over operators,
where each inner sum is a whole character sum. It would fail
for an arbitrary subcollection of operators.

The last contradiction uses each moment at just one fixed finite
order, however large, and then the next order to discard tails.
No quantitative control on moment growth is required. For $E=H$,
the resulting lower bound alone would be compatible with rapid
moment growth since there is no nonzero complementary average.
This is why the unrestricted conclusions are confined to proper
summands.
