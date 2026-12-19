# T15. The projected linear covers

## Binary field

Suppose $n\ge5$, $D$ perfect and $D/Z(D)$ supplied as $\operatorname{PSL}_n(2)=\operatorname{SL}_n(2)$. Then $Z(D)=1$. We give the extra binary argument to accompany [T28 LinearCover](../T28/LinearCover.md). The fifth index here replaces nonidentity diagonal scalings.

Write $X_{ij}=1+E_{ij}$, $i\ne j$, and take arbitrary lifts to $D$. Lifts of any two commuting elementary positions $(i,j),(k,l)$ of the usual kind $j\ne k$, $i\ne l$ commute. Choose $s$ outside the four indices. A lift of $X_{ij}$ differs by a central element from the commutator of lifts of $X_{is}$ and $X_{sj}$. Conjugation by a lift at $(k,l)$ multiplies each of the two inputs by a central element and hence fixes the commutator. This includes coincident positions.

For distinct $i,s,j$ let $u_{ij}$ be the commutator of lifts of $X_{is},X_{sj}$. Then $u_{ij}$ commutes with both inputs by the preceding conclusion. Its square is one by taking the commutator with the square of the first input, which is central. It is independent of $s$. Indeed for another choice $v$, the coordinate swap of $s,v$ has a lift given by the three letters at $(s,v),(v,s),(s,v)$. Each commutes with any lift of $X_{ij}$. Conjugating the commutator by this swap gives the construction with $v$, since changes of the two input lifts by central factors do not affect the value.

Thus the $u_{ij}$ are consistent involutions satisfying exactly the three-index commutator and commuting relations used in [T28 A5](../T28/LinearRoots.md). Every lift of a permutation acts on them by relabeling the defining commutator. In particular $w_{ij}=u_{ij}u_{ji}u_{ij}$ lifts the swap and is an involution. Its action interchanges $u_{ij}$ and $u_{ji}$, yielding $u_{ij}u_{ji}u_{ij}=u_{ji}u_{ij}u_{ji}$. The swaps conjugate one another by relabeling and $u_{ij}w_{ij}=u_{ji}u_{ij}$.

Apply the cell count of A5 with $q=2$ and trivial diagonal group. To spell out the specialization, the simultaneous letters $(X_{ij},u_{ij})$ generate a subgroup of $\operatorname{SL}_n(2)\times D$. Positive letters collect by height since each commutator is trivial or of larger height. Thus their group $B$ has order at most $2^{n(n-1)/2}$ and collects in any chosen order. The swaps generate a permutation subgroup by their conjugations, symmetry and squares: collect swaps involving the last letter first, reducing two such swaps to at most one by $(i\ n)(j\ n)=(j\ n)(i\ j)$ for $i\ne j$, then induct. Projection makes the order exactly $n!$. The cells $BwB$ cover, since for right multiplication by an adjacent swap one moves all positive letters except its own pair across that swap and uses $u_{ij}w_{ij}=u_{ji}u_{ij}$ when the pair is reversed by $w$. The left factors going negative under $w^{-1}$ give at most $2^{\ell(w)}$ choices beyond $|B|$, where $\ell$ counts inversions. Summing gives
$$
 2^{n(n-1)/2}\prod_{i=1}^n(1+2+\cdots+2^{i-1})=|\operatorname{SL}_n(2)|
$$
by inserting one new position at a time. The first projection is onto by elimination and hence an isomorphism. The second projection is onto by perfectness since its image times the center is all of $D$. This proves the assertion.

## Application to all the large linear labels

For even $q\ge4$, $n\ge4$, use [T28 C1–C4](../T28/LinearCover.md) to get the surjection from $\operatorname{SL}_n(q)$ over the given projective identification. Its center maps onto the center of the perfect quotient, so this center has odd order. Every component of $X_t=H_t/O(H_t)$ has center of 2-power order by subnormality. Thus all its covers of these labels are simple. The binary result supplies the same conclusion for $n\ge5$.

In the ranges of [Internal §1](Internal.md), the three directions (27) give an elementary group of rank three containing a generating four by [Internal §7](Internal.md). Hence the two tests (J1) in [T08 Multiple](../T08/07-Multiple.md) hold at the maximal quotient order with the required largest cover condition. This supplies the interface for the separate T08 multiplicity argument.

All operations of the binary proof are on the two given tables and their product. One may use the bound $2^{n^2}|D|$ for the size of the product and for the number of strict closure steps, as in [T28 A6](../T28/LinearRoots.md). The lifts are finite choices from central fibers. The argument never uses a list of multipliers or an arbitrary presentation test.

