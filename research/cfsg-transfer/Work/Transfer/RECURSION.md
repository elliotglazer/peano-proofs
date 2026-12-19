# Recursions in the local calculations

The existence of a decreasing ordinal or of a well-founded order on abstract descriptions would leave an arithmetic question. Here are explicit bounds and tests for recursions with less immediately apparent domains. The [finite interpretation](transfer.tex) and [uniformity check](T01/Uniformity.md) give the rule for using the resulting tables. References are to the same revision as the paper.

## Collection at the double cover of $F_4(2)$

Consider the three mutually recursive operations in [PcGroup, 201–225][pc]. Two arguments in the lexicographic descent can restart when the first decreases. There is no need for an induction schema on an iterated unbounded order.

Write $g_0,\ldots,g_{n-1}$ for involutions (allowing the identity). For a mask $E<2^n$ write $v(E)$ for their product in increasing order over its set bits. The table in [PcData, 248–252][rel] has precisely the hypotheses
$$
 g_i g_j g_i = g_j v(c_{ji})\qquad(i<j<n),
 \qquad c_{ji}<2^n,\qquad 2^{j+1}\mid c_{ji}.
$$
Construct $n$ tables $T_i$ of $2^n$ entries each, in decreasing order of $i$. They have the property
$$
   0\le T_i(E)<2^n,\qquad v(T_i(E))=v(E)g_i.
$$
Write $v(E)=u g_i^\epsilon w$ with $u$ on lower and $w$ on higher indices. Start a register at the mask for $u g_i^{1-\epsilon}$. For each letter $g_j$ of $w$ in order apply $T_j$ and then apply the tables for the successive letters of $v(c_{ji})$. Every table called has already been built. The final value represents
$$
     u g_i^{1-\epsilon}\prod_{j\ {\rm in}\ w}g_j v(c_{ji})
       =u g_i^{1-\epsilon}(g_i w g_i)=v(E)g_i .
$$
The empty higher part at $i=n-1$ causes no calls. The empty list of generators for $n=0$ has one mask. Each entry requires at most $n(n+1)$ previous table lookups. Thus one primitive recursion with a bounded loop per entry proves the result, with a multiplication-table equality at each step. If letters are instead supplied with word derivations, retain the same substitutions and cancellations with their derivations in each record.

These are also the values returned by the actual recursion with depth parameter $n$. In the notation of the source, for $f+i\ge n$, $\mathrm{mg}(f,E,i)=T_i(E)$ on the allowed masks. To see this, compute rows of depth $f=0,\ldots,n$. The assertion is empty at zero. For $f+1$ the calls made by $\mathrm{tl}$ and $\mathrm{mw}$ have $j>i$, hence $f+j\ge n$. They delete the least set bit at each stage and visit exactly the letters in the preceding product. This verifies compatibility with the tabulated answer, including the order of letters. To multiply by $v(F)$ apply the tables in increasing order of the indices in $F$, and to multiply by its inverse apply them in reverse order. This gives [Moves, 17–30][moves].

The [application at 25 letters][model] distinguishes the last central letter from the preceding 24. Its correction word is empty. The calculation proves that $2^{25}$ masks cover the generated subgroup. The reverse inequality is from the supplied order of the preimage, used separately in [Classes, 15–27][cl]. Only then do the masks give distinct elements. No uniqueness of normal forms was needed to perform the recursion.

[pc]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSmallLie/FFourTwo/PcGroup.lean#L201-L225
[rel]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSmallLie/FFourTwo/PcGroup.lean#L248-L252
[moves]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSmallLie/FFourTwo/Moves.lean#L17-L30
[model]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSmallLie/FFourTwo/Model.lean#L239-L258
[cl]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSmallLie/FFourTwo/Classes.lean#L15-L27

## Four recursions on Cartan diagrams

Each of the following choices is on the vertices of one finite tree. In the applications the directed parent edges point to smaller depth, with exactly one root. At a nonroot $i$ put $j=\operatorname{par}(i)$. Start the scalar at the root at one. To obtain the child value multiply the parent value by the factor in the second column.

| Use | Factor | Hypothesis used at this step |
| --- | --- | --- |
| [Sign change][sign] | $-c_{ij}$ | The edge labels being used are signs. |
| [Symmetrizer][sym] | $P_{ji}/P_{ij}$ | Both directed entries on an edge are nonzero. |
| [Root reflection][root] | $P_{ij}/A_{ij}$ | The Cartan entry remains nonzero in the field. The product identity $P_{ij}P_{ji}=A_{ij}A_{ji}$ gives the reverse edge as well. |
| [Unit entries][unit] | $-P_{ij}$ | On the normalized edge the reverse entry has the reciprocal value. |

A path to the root has at most the number of vertices minus one edges, since any repetition contradicts strict descent. Form the lists of parent paths and multiply in reverse path order. For instance the third construction gives $c_i^{-1}c_jP_{ij}=A_{ij}$ at the child. At the parent the same expression with $i,j$ interchanged is $P_{ij}P_{ji}/A_{ij}=A_{ji}$. Away from edges both sides vanish. This gives one simultaneous rescaling of all the indexed vectors with inverse rescaling of their functionals. The vectors need not be independent, as the [examples and order inductions](T14/Orders.md) explain. It would not justify independently chosen ratios on a cycle. The use with entries over the algebraic closure is a multiplication on a finite table containing the given coefficients.

[sign]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGCorFiveTwentyExcTreeSignGauge.lean#L17-L30
[sym]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGFLWTree.lean#L89-L105
[root]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGSecFiveRootRefl.lean#L17-L41
[unit]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGSpJoinReflAlgebra.lean#L97-L115

## The order-seven calculation

The [last part of §6](T01/section.tex) shows why the recursion on the square subgroup can be used even in an exact sequence in which taking squares fails to preserve the kernel. For example for $C_2\le C_4$ the subgroup generated by squares of $C_2$ is trivial, whereas its intersection with the square subgroup of $C_4$ is $C_2$. Use the intersection filtration, and compare it to the intrinsic filtration by refinement. The equivariant factor isomorphism at $(i,j)$ in the proof is induced by the **two inclusions** from $A_i\cap B_j$. For the first kernel intersect with $A_{i+1}(A_i\cap B_{j+1})$. As $A_i\cap B_{j+1}$ is inside $A_i\cap B_j$, the intersection is precisely $(A_{i+1}\cap B_j)(A_i\cap B_{j+1})$. The other map has the same kernel.

Write $\chi_C(X,g)$ for $\chi$ on $X$ with the automorphism $x\mapsto gxg^{-1}$. The theorem uses [this orientation][conj]. At the [application][app] choose the lift of the first element. For the other parabolic use its conjugate by a lift of the specified matrix. A preimage of an element of order seven need not have order seven. If its order is $7\cdot 2^a$, raise it to a multiple of $2^a$ which is one modulo seven. The order has this form since the kernel is a $2$-group. The conjugated lift still has order seven. This supplies the common action required to compare the two totals on $O_2(L)$.

The [module list][layers] does not prescribe the order of the fixed central factor in this version of the argument. Its contribution is zero, since $P(1)=Q(1)=1$ and the same holds on every square quotient. The linear factors have field size two, using the given quotient $\mathrm{SL}_3(2)$ in [the reduction][layeruse]. Their multiplicities are counted with the same operator. The abstract function parameter in [the general exactness argument][exact] is instantiated by [the concrete difference of dimensions][instance]. Thus this use never calls for quantification over functions on the class of all finite groups.

[conj]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4ChirConj.lean#L42-L71
[app]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4A38Real.lean#L204-L251
[layers]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C134L32CorrM.lean#L16-L26
[layeruse]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4A38Real.lean#L49-L108
[exact]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4ChiGrpKey.lean#L9-L25
[instance]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/SzC4ChiInst.lean#L35-L54
