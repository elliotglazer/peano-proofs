# Consequence at a maximum, including ties

## 1. Statement

On the common B5 domain of [PROJECT](PROJECT.md) let

$$
                       m=\max_{i,M}|M/Z(M)|
$$

over the components of all $X_i$. Fix **any one** occurring simple type $S$ of order $m$ having an odd classical description in the ranges of [Smaller §1](Smaller.md). Then $G$ has the indexed output of Smaller. Neither normality nor the rank condition at the initial occurrence is an extra hypothesis of this implication. The chosen final involution can differ from the initial one. Its component quotient is still of the given type $S$.

Here and below the finite-table inputs on the literal rows are [Checks](Checks.md). The selection uses the existing [ClassicalMaximum §§2–5](../../HighRank/outer/ClassicalMaximum.md). We check its exact interface and the new dimension tests. The direct result in Smaller is independent of the lift used for selection.

## 2. Selecting the occurrence

The implication we need from the lifting rows is that **every** component in any $X_i$ over this $S$ has an actual quasisimple canonical lift in $H_i$, centralizing $U_i$. One may use [T07, TwoStep R1–R7](../T07/TwoStep.md) with its frame and exchange inputs. For linear or unitary type its requirements are degree eleven above three and thirteen at three. For symplectic type they are twelve at $q\ge7$, fourteen at five and sixteen at three with [T06, Three](../T06/Three.md). For quadratic type they are twenty-one above three and twenty-three at three. These are all met. The simple coordinate of each occurrence can be identified with our fixed model by a finite bijection. Thus there is no requirement that the input witness for another copy already use the same index. Nor is lifting invoked for a different tied simple type.

There is a shorter alternative in [T06, Maximum T1](../T06/Maximum.md) wherever its own dimension range holds. If any occurrence over $S$ has centralizer of rank one, no second component over $S$ can occur there since its prescribed signs give a four. Thus the component is normal and Smaller already applies. Otherwise T1 supplies all the required lifts. In our ranges this alternative covers everything except quadratic degrees $25$ through $32$ at three. It does not need the order exclusion specific to symplectic degree ten at five.

Now use the choice of ClassicalMaximum §2. Among actual occurrences of the chosen simple type maximize the order of the quasisimple group $K$, then the rank $d$ of a four or larger elementary group centralizing it and containing the anchor, allowing $d=1$ when necessary. Write $s=r_2(K)$. We have $s\ge2$ by [Signs §1](Signs.md) with disjoint supports. For a commuting step between involutions centralizing $K$, starting where $K$ is a component, the image on the second odd-core quotient is in the layer by [LocalTransfer §§1–3](../../HighRank/outer/LocalTransfer.md). Maximality of $m$ makes that image a whole component or a whole diagonal, with only the selected simple quotient in its support. By the lift just stated all supporting groups are actual, and $K$ is in their product by odd solvability. In the diagonal case the map from one actual factor to the diagonal is a central quotient and hence an isomorphism by the first maximization. Its intersection with its mate has odd order since otherwise an anchor-fixed central involution would be in the kernel.

The rank and propagation argument of ClassicalMaximum §2 is now applicable. On the chosen elementary group a swapped pair would give a kernel of rank $d-1$ centralizing both factors. It meets the other factor trivially by injectivity of the diagonal map, so adjoining a rank-$s$ group in that factor yields $d-1+s>d$ at the other anchor. For propagation to all involutions the two cases $d\le s$ and $d>s$ use [B5, Components §§4.2–4.3](../../B5/Components.md) as there. In particular this step does not assume that every involution centralizing the selected lift belongs to the original $H_i$. It proves that $K$ is a component of the centralizer of **every** involution centralizing it.

## 3. Excluding commuting conjugates and a larger centralizer

We check the three conditions in ClassicalMaximum §3 on the actual perfect central extension $K$.

1. Each automorphism of order dividing two fixes a four pointwise. For the identity action on the simple quotient use perfectness and two disjoint signs. Otherwise a largest fixed natural special block has degree at least nine in type A, ten in symplectic type or thirteen in quadratic type by the calculation in Smaller §2. Its perfect lift in $K$ is fixed pointwise by central displacement. In that block choose two disjoint support-four signs by quaternion commutators, with nonzero unused space. They and their product are noncentral involutions after projection and they commute in the cover by the disjoint commutator argument of Signs §1. This works also on a doubled or descended block, since the calculation is made on its simple coordinates.
2. Generation by the three fixed groups of an acting four holds by [FixedGeneration §1](../../HighRank/outer/FixedGeneration.md), including its central-kernel argument. Its dimension hypotheses are weaker than ours, and the symplectic degree-four exception does not arise.
3. For the two classes take $a,c$ on disjoint four-spaces of $V$ and $b_0=ac$. All three are noncentral. The dimension pairs $\{4,n-4\}$ and $\{8,n-8\}$ differ in the current ranges. Natural semilinear or dual actions preserve these unordered dimensions. An automorphism of $K$ induces one on its projective quotient, so none sends $a$ to $b_0$.

Thus the block argument of ClassicalMaximum §3 excludes distinct commuting conjugates. In consequence $C=C_G(K)$ has odd intersection with its conjugates outside $N_G(K)$ since a common involution would exhibit both groups as components in its centralizer. Also $N_G(C)=N_G(K)$ because $C$ contains the anchor. If $r_2(C)\ge2$, apply [Four §§1–4](../../HighRank/standard/Four.md). A four in $C\cap N_G(K^g)$ with $g\notin N_G(K)$ forces the three fixed groups in $K^g$ to normalize $K$ by the uniqueness of attachment. Consequently $K^g\le N_G(K)$ by condition 2. A nontrivial displacement by the four then puts a noncentral normal subgroup of $K^g$ inside $C$, impossible since $K^g$ would commute with $K$. In the other alternative the nonzero central involutions of $K$ form a transitive set of odd size greater than one under $N_G(K)$. This contradicts [Separation §§2–3](../../HighRank/outer/Separation.md), since every odd-order automorphism fixes them and the exceptional split eight-space does not occur. Thus $r_2(C)=1$.

## 4. The input to recognition

Take the anchor $t$ at the selected occurrence. Its whole centralizer normalizes $K$ by the same attachment rule. Thus $M_t=\pi_t(K)$ is normal in $X_t$. If $h\in H_t$ centralizes $M_t$ on projection, $[K,h]\le K\cap U_t\le Z(K)$, so $h$ centralizes $K$ by perfectness. Therefore $C_{X_t}(M_t)=\pi_t(C\cap H_t)$ has rank one by odd Sylow lifting and the surviving central involution. The one-sided bound at the support-four signs follows from the definition of $m$. These are precisely the hypotheses in Smaller §1. In particular the possible smaller generalized quaternion component in $X_t$ mentioned in T06 T1 was never excluded by a counting assumption.

All selections and supporting labels use subgroup masks, ordinary finite-table isomorphism searches and strict chains bounded by the original order as in ClassicalMaximum §6. The graph and proper-section requirements of T06 and T07 are on the original $G$. The occurrence to which recognition is applied has not been changed to an abstract isomorphic subgroup without its position in $G$.
