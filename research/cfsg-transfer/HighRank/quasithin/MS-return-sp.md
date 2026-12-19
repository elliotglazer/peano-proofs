# Assembly for symplectic four-space of order parameter at least four

**Claim.** Assume PUHyp and $D_0\simeq\mathrm{Sp}_4(2^k)$, $k\ge2$, in the notation of [MS-offenders](MS-offenders.md). The original critical distance equals two. With $X=\Omega_1 Z(Q)$ and $V=[Q,L]$,
$$
 V=U\le X,\qquad V/C_V(L)\simeq F^4,\qquad L^{F^4}=\mathrm{Sp}_4(F),
                       \qquad |F|=2^k.
$$
If $T=O_2(N_M(T))$ and $[M:N_M(T)]$ is odd then $k=2$. This is Case3 in [SkConcl](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/SkConcl.lean), Git blob e6693ca16d6f6ae6b06664de2b0bf87f637b2b0e. There is no further $X\le ZU$ clause in this case.

## Proof

The calculation of [MS-offenders-sp](MS-offenders-sp.md) gives (334) for every such triple, with the same field size by the order of the simple quotient. Apply the bounded minimum construction of [MS-endpoint §1](MS-endpoint.md). The resulting triple $(M_1,T_1,L)$ has the same $L/O_2(L)$ and the same $V$ as the original one. Its distance cannot exceed two. Otherwise (334) there has precisely the antecedent of Theorem S in [MS-symplectic](MS-symplectic.md) and the conclusion of that theorem gives IsSp4Full. The distance-greater-than-two exclusion culminating in [MS-root-four](MS-root-four.md) applies since the chosen triple satisfies PUMin.

Now (336) of [MS-two-sp](MS-two-sp.md) gives $V=U_1$ in the chosen triple. Thus $V$ is elementary abelian and $V/C_V(L)$ is simple as a binary module by transitivity on the nonzero vectors of the natural space. The return argument (332)–(333) of [MS-return](MS-return.md) forces distance two at the original triple too, and (336) gives $V=U$ there. Apply (344)–(366) to the **original** triple for the extra implication. The field size in the natural identification is also determined by $|V:C_V(L)|=q^4$.

## Inputs and scope

* The argument uses the simple quotient branch in the initial module calculation. No hypothesis that the whole $M$ already acts symplectically is imposed. The potential field component is retained in (335) and removed at the appropriate step of each branch.
* Theorem S and the longer-distance exclusion are needed only at the selected minimal triple. The normalizer hypothesis is never transported from one triple to another.
* Equations (344)–(366) do not assume that $L\cap Q=U$. In (348) the cocycle on $L$ factors after projection. The index comparison (355) retains the actual order of the kernel. In the plane case the final comparison of two lifts uses (365).
* At $q=4$ the rank test on a possible outside involution of the offender and the fixed-vector lifting both apply. The field size four is **not** ruled out by the diagonal symmetry of (359) or the graph argument of (363). At $q=2$ one has a different derived simple quotient, outside this claim.
* The paper chain handles this row under PUHyp. It gives no conclusion here about an arbitrary module of a Lie group outside the specified pushing-up hypotheses. All size bounds are those of the linked finite paths and module calculations.

Local SHA-256 inputs follow.

```
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
MS-offenders-sp.md FE68B7135B9EAD0D8ADFF59223F0F21CB0EEC5C194DCFAFD834852E84FD54459
MS-endpoint.md 967EB6B51BFCD1B603812625377B9EB063E2A5DC1EB380557F6E25090C458477
MS-symplectic.md 0F3021B869EBC642BCFF1D1BA511E5A10B6EB6B75BFA5922F85D19B88190C3C0
MS-root-four.md 88D936905127FF9EC2075647C0250AD25FFB4D72AA5DCFCC2D4FC9CA208F7523
MS-return.md 4870AB413B614BD7E335C751E9D6DD7403D5BDE2E8F31E1027ACC22B4FF90CC4
MS-two-sp.md 5F176EF209456084E1C811EF92A9FCFE654617283F4895D516D75734EB06BB71
MS-odd-radical.md 56D6DA77D8508A367DA674BD8CEDDFF803CDEA313427C77736083EAF31CCAA84
MS-odd-point.md D5120E1A25F50BE531D1D1982D1C220B5E911DC3E35AF71C17F1BAA505CFB63B
MS-odd-plane.md 6EE1A254E8307347EBB60463087F513BFF22A79A365F355C01D047E4A849A3B2
```
