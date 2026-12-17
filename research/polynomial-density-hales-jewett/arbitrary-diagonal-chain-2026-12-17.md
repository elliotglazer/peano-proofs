# Synchronizing arbitrary diagonals with off-diagonal counting rules

**Proved.** Fix k and positive rational delta. On sufficiently many sites, any density-delta binary ordered-square family whose membership depends arbitrarily on the entire diagonal word and on the k counts of off-diagonal 1s within arbitrarily specified cell classes has a legal square pair. The same proof works in the symmetric model. In particular, no histogram, low-influence, or continuity assumption is imposed on the diagonal part, and the rule jointly coupling the diagonal to the counts may be arbitrary. The bound is uniform in the cell coloring and the decision rule. This strengthens the earlier [histogram-restricted result](histogram-invariant-families-2026-12-17.md) in the square-only setting. It is not full PDHJ with an extra independent vector letter, and not the arbitrary off-diagonal family theorem.

## Synchronize with a common maximal chain

1. Use ordinary finite Ramsey on unordered pairs labeled by the pair of colors of their two orientations. Choose a reservoir U of size R in which the forward and backward colors are each constant. In the symmetric model there is just one color. Let C be the one or two occurring colors. Each such class has at least binom(R,2) cells in the ambient space. Reserve the entire count from each class in C as a variable; do not freeze its off-reservoir bits. Condition on the diagonal outside U and the counts of all other classes so the conditional density is at least delta. The remaining distribution is a uniform diagonal word on U and independent binomial counts X_c in the classes c in C.

2. Under that distribution, J=the diagonal weight on U and the X_c are independent binomials. Choose central intervals of width proportional to their standard deviations, with joint tail at most delta/2 by Chebyshev. As in the histogram proof, the product of the maximum atom masses times box cardinality is bounded in terms of delta and |C| only. Hence the section has density at least a positive gamma(delta,k) in the following mixed measure on this box: choose the integer tuple (j,x) uniformly, then draw a uniform diagonal word of weight j. The diagonal decision rule need not be a function of j.

3. Draw one uniformly random permutation of U and use the prefix word a_j for *every* j. Each prefix a_j is uniform at its weight. By averaging there is one permutation for which the integer family of (j,x) such that (a_j,x) is accepted has uniform density at least gamma in the count box. This one common chain, rather than independent diagonal strings at two weights, is the crucial coupling.

4. Apply the [finite PA polynomial recurrence statement](../polynomial-szemeredi-uniform.md) to this box, looking for displacement

       (2s, (b_c binom(2s,2))_{c in C}),

   where b_c is the number (0,1,2) of orientations whose color is c, or 1 in the symmetric model. These are integer-coefficient polynomials with zero constant term. Embed in a product of cycles of twice the respective interval lengths. The time bound H depends only on the uniform density lower bound, degree and number of shifts. Choose R in advance so all central intervals are longer than the largest displacement for s<=H, so no wrapped pair can lie inside the count box. Also choose R>=2H. This gives accepted (a_j,x) and (a_{j+t},x+(b_c binom(t,2))_c), where t=2s>0.

5. Put B equal to the t consecutive sites added on this chain between the two prefixes. Their diagonal words differ precisely from zero to one on B, and the color increments are exactly the numbers of off-diagonal cells of each class in B squared. Since the upper count vector is feasible, the lower count in each class fits outside that square. Realize those counts by one common off-diagonal exterior, and set the cells inside the square to zero and one respectively. Both arrays are in A. This is a common-exterior pair, not just two positive marginals.

Every bound here uses finite Ramsey, elementary inequalities, and the coded arithmetic recurrence target; no new use of choice or compactness is needed. The method does not allow arbitrary arrangement-sensitive off-diagonal decisions.

## A separate high-influence robustness check for parity gates

For a fixed local window U, keep two spare sites outside the active m sites. For ordered arrays let p be the two parities of forward and backward off-diagonal bits inside U (one parity in the symmetric case). Fix the outside of U and both spare diagonals. For each p and active diagonal a mark g_p(a)=1 if the conditional fiber at (a,p) is entirely in A. If a<b have equal weight modulo 4, their differing set B has size divisible by 4, so binom(|B|,2) is even and the ordered forward/backward changes preserve both parities. One spare pair outside B lets the common exterior realize any p independently in both orientations. Thus in a pair-free family each congruence slice of g_p is an antichain, giving stable density at most 4 a_m, where a_m=2^-m binom(m,floor(m/2)).

In each parity fiber of size L the difference between the mean of the indicator and its minimum is at most L times its variance: if its mean mu is neither 0 nor 1, then 1-mu>=1/L. Hence

    delta <= 4 a_m + L E Var(f | fixed outside, all diagonals, p)

for a pair-free family (L is the common fiber size). This upgrades the [mixed-influence test](mixed-influence-dichotomy-2026-12-17.md): it can ignore even maximal sensitivity coming solely from the parity gates. It does not show general indicators are stable in any bounded collection of such conditioned fibers.
