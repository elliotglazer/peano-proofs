# Balance and fixed spaces in four corrected arguments

References use the [pinned CFSG source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG) at `a41915e0ff87cecea74bdae2913db9b498a39c90`, omitting `CFSG/` and `.lean`. The case numbers refer to [Selected Departures](https://cfsg.axiommath.ai/CFSG_errata.pdf). This is a source comparison and arithmetic argument. No Lean or certificate replay is claimed.

## Case 12

In Solomon (1975), 6.3–6.4, a three-cycle on the unused points of the degree-eleven cover can contribute to the odd core of a *subgroup* centralizer in the auxiliary Lyons product. Vanishing at the individual involutions would miss it. With prefix `LocalAnalysis/OddStandard/Solomon75Sec6`, `Defs` 11–33, 59–80 takes $H_b=C_X(b)$, $M=\mathrm{Sec6M}(X,n,H_t)$ and
$$
 \Sigma=\bigvee_{b\in M,\ |b|=2}O(H_b).
$$
This is `sec6Sig`. The later `sec6V` joins different groups.

`Lambda1` 390–430 uses component control and conjugacy by $O(H_t)\cap H_b$ to get $O(H_a)\cap H_b\le O(H_b)$ for commuting involutions in $M$. In `Lambda2` 17–51 apply [T02 §3](../T02.md) inside each elementary $E\le M$ of order at least eight. Its join is odd with the prescribed fixed groups. Any four in $E$ gives the same join by coprime generation. The four itself never needs a rank-three completion theorem.

In `SigOdd` 990–1130 the four-subgroup paths in an odd-kernel quotient of $M$ lift up to kernel conjugacy. To remove that ambiguity put the terminal four in an elementary eight. Its four-subgroups have a common join, normalized by each of their centralizers in the kernel and hence by the kernel, by hyperplane generation. Every involution belongs to a four, so that common odd join is $\Sigma$. Quotient paths need at most $2^{|M|}$ vertices after deleting loops. All lifts, joins and conjugators are bounded table operations.

If $\Sigma\ne1$, its normalizer is proper by simplicity. `Final` 62–87 uses the two centralizer cases there and `SE` 46–144 to obtain the fusion and strong embedding contradiction. Thus every $O(H_b)$ in the definition vanishes. Lines 80–93 use the separate normalizer of `sec6V` to finish the non-HypA branch for `Solomon2AnInput`. This agrees with [T07 S5](../T07/Solomon.md) and requires no extra local vanishing assumption.

## Case 38

The issue concerns the author manuscript of Guralnick–Malle II, Corollary 2.11 and (2.1). Write $z=\dim V^A$, $n=\dim V$. Over $\mathbf F_3$ use $1+x,1+y$ on $(x,y)^2$ in $\mathbf F_3[x,y]/(x^3,y^3)$. In the ordered monomial basis $(a,b,c,d,e,f)=(x^2,xy,y^2,x^2y,xy^2,x^2y^2)$ one has $z=1$. The symmetric square has the independent fixed vectors
$$
 f^2,\quad bf-de,\quad 2af-d^2+df,\quad 2cf-e^2+ef.
$$
Their number exceeds $z(n+1)/2$. On $(x,y)^3$ the two fixed vectors $d\wedge f,e\wedge f$ give dimension at least $2>zn/2$. Row reduction modulo three of the two stacked differences from the identity gives ranks 17 of 21 and 1 of 3 respectively.

**Retained inputs.** In `HardMathSupport/GuralnickMalle/`, `CyclicTwoBounds` 421–432 and `InvolutionRank` 29–58 treat a single tensor operator in characteristic two. `ElemAbelianTwoHom` 75–86, 495–510, 660–697 bounds $\dim(V\otimes W)^A\le z\dim W$ for a commuting family of involutions. Contraction injects into equivariant maps $V^*\to W$. The dual modulo the images of $g-1$ has dimension $z$, and a lifting basis generates the dual because the commuting square-zero differences have zero products of length exceeding their number. This gives the bound at `HardMathSupport/Meierfrankenfeld/PSUScalar/KroneckerFixed` 104–110, 232–246 and `NaturalPair` 190–210. The disputed square estimates drop out of these applications. No separate odd-characteristic square theorem was located in `HardMathSupport/GuralnickMalle/` at this pin.

**Independent check of the correction.** For elementary abelian $A$ in defining characteristic put $D=V^*$, $R=[A,D]$, $w=n-z=\dim R$. Interpret the two fixed spaces as invariant symmetric (odd characteristic) and alternating forms on $D$. For $w>0$ choose $0\ne d=(g-1)v$ fixed by $A$, by successively taking kernels of the commuting nilpotent differences on a nonzero image. The functional $B(d,-)$ annihilates $\ker(g-1)$ by invariance, and for symmetric $B$ also $v$ by expanding $B(gv,gv)$ and using $B(d,d)=0$. The dimensions of the two evaluation images are at most $w-1$ and $w$, respectively. Forms in the kernel descend to $D/\langle d\rangle$, reducing $w$ by one with $z$ unchanged. Summing gives
$$
 \binom{z+1}2+\binom w2,\qquad \binom z2+\binom{w+1}2.
$$
For a cyclic actor, two distinct Jordan blocks of lengths $i,j$ contribute at most $\min(i,j)$ by equivariance. On one block of length $i$, invariance gives $b_{r-1,s}+b_{r,s-1}+b_{r-1,s-1}=0$ with zero boundary. Only anti-diagonals of sums $i+1$ through $2i$ can add a parameter, one per even sum for symmetric forms or odd sum for alternating forms. Summing over $z$ blocks with $\min(i,j)\le(i+j)/2$ gives the stronger cyclic bounds. These inductions need only row operations and at most $n$ dimension drops.

## Case 44

In Gorenstein–Lyons I (20–7)(1), the order-$57$ torus of $\mathrm{SU}_3(8)$ contributes a $19$-group normalized by the scalar three and a normalizing element of order three. Their plane is insufficient. In `HardMathSupport/Dickson/Bal207/`, `Corr` 13–33, `Final` 337–369 and `Holds` 17–18 retain the finite $K$-group, component $K$, odd prime $p$, `IsSCp` actor $B$ normalizing $K$ and specified quotient index. For the $G_2(8)$ index they require
$$
 r_p(B)\ge r_p(B\cap C_X(K))+3.
$$
This is a condition on the image at $K$. In `SU38G2` 62–101, 143–213 choose a complement to the kernel and an elementary $27$ in it. Perfectness makes its action on $Q=K/Z(K)$ faithful. A tested $B$-invariant $3'$-subgroup normalizing the nonabelian local component $J\le K$ normalizes $K$, since distinct components commute. Its image $W$ in $\operatorname{Aut}Q$ is normalized by that $27$ and lies in $\operatorname{Inn}Q$ because $|\operatorname{Out}Q|=3$.

With prefix `RankThree/PartTwo/Sec4/T444/Item434G28`, `Hyper` 31–142 generates $W$ by its hyperplane fixed groups. For an inner plane the centralizer has exponent dividing nine (`Cent` 66–100). Since the outer group has order three, the actor contains an inner plane of order nine. For an outer element $\sigma$ of any hyperplane this nine normalizes $C_W(\sigma)$ and is itself fixed by $\sigma$. `TwentySeven` 49–99 conjugates the action to a field action, so both groups lie in $G_2(2)$. The fixed tests `RFact` 28–37, 209–251 exclude a commuting $3,7$ pair, a four centralized by a three and an involution centralized by the nine. Since $|G_2(2)|=2^6\cdot3^3\cdot7$, an invariant nontrivial Sylow seven would be cyclic of order seven, with nontrivial action kernel in the nine. In the center of a nontrivial invariant Sylow two a minimal invariant elementary subgroup has dimension one or two by splitting over $\mathbf F_4$, giving one of the other exclusions. Hence $W=1$ and perfectness gives centralization upstairs. The two finite tests (9548, 9549) are fixed in size. Subgroups are masks and automorphisms are permutations, each bounded in terms of the input table size.

Returning to `HardMathSupport/Dickson/Bal207/`, `SU38` 20–44 also keeps the classical rank-or-torus alternatives. `SU38Exc` 44–78, 136–167 excludes the unitary component in $U_6(2),{}^3D_4(2),F_4(2)$ and the Tits group by $19\mid |J/Z(J)|\mid |K/Z(K)|$. In [T25's Chevalley input](../T25/Inputs.md), `HardMathSupport/Solomon/Coordinator/ChevQ/MainD44` 38–61 uses the index exclusion in the plane branch and rank at least four minus kernel rank one in the last branch. In [the rank-three application](Applications.md) `LocalAnalysis/UniquenessCase/PartOne/Theorem82E3/A10EndStarExcBal` 105–154 excludes the index directly in the unitary and symplectic cases and handles $A_9$ separately. Neither use infers the needed image rank from ambient rank three alone.

## Case 76

For Aschbacher II (23.8), write $H_x=C_Y(x)$, $O_x=O(H_x)$. In `ClassicalInvolution/Asc77/WP2Defs` 50–55,
$$
 \alpha(A)=\langle [O_x,A]:x\in A^\#\rangle\vee\bigcap_{x\in A^\#}O_x.
$$
One cannot identify the prescribed two-generated subgroup with the entire centralizer, even at $\mathrm{Sp}_6(2)$. In the characteristic-three argument take file prefix `ClassicalInvolution/Q3/PhilipHall/Frame/TwinPerp23`. Keep `Defs` 57–72, 118–123 with $ue\in Z^*(\mathrm{rLayer}(u))$, failure of `SecNoExit` at $e$ and `SecAE` at $e$ of parameter six.

* $\alpha=\alpha(\langle u,t\rangle)$ is odd and equal on the fours in $\langle ue,u,t\rangle$. For $H_u$ change to $\langle u,ue\rangle$. Each element factors into an odd-core element and one centralizing both entries (`R8ZOdd` 209–239). Both normalize $\alpha$.
* For $H_t$ use $\langle t,e\rangle$ and the Frattini factorization through $O_t$ and $H_t\cap N_Y(Z)$ from `R8ZData` 40–184. For $m$ in the latter put $y=m e m^{-1}$. The fours $\langle t,e\rangle,\langle t,y\rangle$ coincide or generate an elementary eight. In the second case the local weak balance and intersection comparisons require `Hyp51At` only at $t,e,te,y,ty$. Component centralization witnesses for the first three and their conjugates supply these conditions (`R8ZNormT` 89–203, 319–487). Thus $m$ normalizes $\alpha$, and so does $O_t$ by the odd-core normalizer lemma at lines 480–482.
* $H_u,H_t$ generate $Y$ by `R7TwoWTr` 110–112. Hence $\alpha\le O(Y)=1$ (`R8AE` 80–94). Now $O_u$ centralizes $t$ and conversely. On the components of $H_t/O_t$ the image of $u$ acts trivially, and likewise with the letters exchanged (`R8AOdd` 74 ff., `R8ZOdd` 78–153). The moved-component premise of `ClassicalInvolution/Q3/PhilipHall/Frame/TwinOddCent` 78–91 and `ClassicalInvolution/Q3/TL4OddKey` 91–122 is therefore vacuous in each direction. This gives $O_u=O_t$, again normal and odd in $Y$, hence trivial.

`R8ZOdd` 268–277 supplies this vanishing together with $e\in O_2(H_t)$ at `R8PkgMain` 134–150. `ClassicalInvolution/Q3/PhilipHall/Frame/TwinPerpSEProved` 163–176 keeps both strict lower-order hypotheses of [T12 §5](../T12.md). All added subgroup, quotient-action and normalizer comparisons take place on the current finite table. Neither normality argument assumes simplicity or calls classification at that order.
