# A universal negative direction for legal square-pair averages

## Proven statement

Let X be the cube of binary ordered N by N arrays. Let nu be **any** probability distribution on legal square-flip pairs (x,y), with nonempty B and common exterior. The distribution may depend arbitrarily on the exterior and on the direction. Then some nonconstant Walsh character chi on X satisfies

    E_nu chi(x) chi(y) <= -1/3.

The symmetric model with loops has the same obstruction. In particular, if a symmetrized such distribution defines an operator in the uniform inner product, that operator has a Rayleigh quotient at most -1/3 on the mean-zero subspace. There is no all-frequency near-positive-semidefinite legal-pair sampler. This is not a lower bound on independent-set density, nor does it refute a density-dependent certificate with further constraints.

## Proof

Color each physical site independently into U,V,W with probability 1/3 each. Use the Walsh character indexed by all diagonals in U union V and all cells in U x V (only one direction in the ordered model; one unoriented edge in the symmetric model). For a legal pair on B, let a=|B intersect U| mod 2 and b=|B intersect V| mod 2. The character product is

    (-1)^(a+b+ab) = 2*1[a=b=0]-1.

The outside bits, ordering of the endpoints and source law disappear. If s=|B| then E(-1)^a=E(-1)^b=3^(-s) and E(-1)^(a+b)=(-1/3)^s. Hence its expectation over the site coloring is

    -1/2 + (2*3^(-s)+(-1/3)^s)/2.

For s=1 or 2 this is -1/3; for all s>=3 it is smaller. Average also over nu. Some site coloring attains at most -1/3, and that character cannot be constant. If all sampled s are >=L, the same proof gives at most -1/2+3/(2*3^L).

## What this excludes and what to try instead

- Unlike the all-character nonnegativity already available in the [Hadwiger–Nelson transfer](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/RESEARCH.md), the analogous premise is false for an averaged legal square-flip operator. Changing the block-size distribution, weighting selective exteriors, or using larger blocks cannot fix that premise.
- This uses genuinely dense Walsh masks: limiting the attack to low coordinate-Fourier degree is not the answer. Indeed for independent random U,V, Chebyshev gives Pr[min(|U|,|V|)<N/4] <=64/N. For sufficiently large N the same averaging restricted to balanced colorings yields a negative Rayleigh quotient bounded away from zero; its support includes at least N^2/16 mixed entries. But each character is a *degree-one torus phase*, which the [phase density increment](phase-density-increment-2026-12-17.md) already knows how to detect in an indicator. So it is coherent to seek an inverse theorem that says an arbitrary negative **indicator** direction must correlate with a controlled phase. The existence of individual negative phase directions does not prove that.
- A basic vector relaxation also cannot force arbitrarily many colors: map each array to the unit vector of its character values over all site colorings with normalized coordinates. Every legal edge has inner product at most -1/3, giving a vector 4-coloring in the non-strict convention. This makes no claim about the strict vector chromatic number or a specific stronger semidefinite hierarchy.
- The concrete target for the general family is thus a stability/inverse statement for near-negative indicator directions after removing the structured phase correlations, or a stronger certificate using simultaneous overlapping chart constraints. No PA proof of the arbitrary-family statement is supplied.
