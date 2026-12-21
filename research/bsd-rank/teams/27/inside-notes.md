# Research notes on the lower eighth and one upper test

These notes accompany the local finite proof fragments in this directory. The intended application is the upper inequality for U in weak arithmetic. The numerical implication runs in IΣ₁ with a supplied finite representative. The construction of all of that representative on the same shifted point system remains open in this argument.

## Where to put the common restriction

In the earlier argument (`teams/27/uc-joint.tex`) at b27uc:inside the auxiliary mask could be chosen inside all eight actual masks. On the reflected tape the relative heights are \(A/16-\chi\sigma_i\langle\gamma,qb\rangle/4\), hence they lie between \(1/4\) and \(13/16\). Restrict the first occupied station to its bottom eighth. Its log width is at most \(1/16\), much shorter than a nontrivial prime step. In particular the local projection index of this restricted set has no internal prime-pair contribution. This is useful for its kernel budget. It does not remove the prime terms of the eight original masks.

Two versions of the restriction turned out to be useful.

* For the scalar full eighth use the whole angular roster. The old scalar coefficient test continues to make sense. Three fixed external pairs suffice for the section calculation, and the four translating units give the same pointwise mean cancellation on each retained phase. If the scalar identities extend to one varying unit in a two-plane, the proof in inside-circles (`teams/27/inside-circles.tex`) reduces the comparisons further to two probes per grade. The varying-unit test must be included explicitly.
* For the small patch keep a narrow log interval and the initial short arc of one circle in the first eighth. In inside-patch (`teams/27/inside-patch.tex`), b27in:site gives positive mass at least \(|J|\theta W/8192\), with \(\theta=a/256\). In the chosen chart the normalized four phases differ from the basis units by at most \(\theta\). Only two probes are required together in each profile comparison. The two-column polarization bounds are local to this patch. A left rotation of the ordinary presentation preserves the right residue action, but an existing receiving circle need not support that rotation. The patch requires a charged upper reading on the actual restriction. Keeping the full eighth avoids assuming this extra angular restriction has such a reading.

## Reducing the number of probes

The first determinant approach used two copies of each imaginary pair to express the contraction. A more economical identity comes from commuting the ordered vertical pair through one oriented three-cycle. The local four-occurrence identity, with the two occurrences of the same argument numbered separately, yields

\[
 [ABCYV]+[YABCV]
 =2[Y][ABCV]+2[AY][BCV]-2[BY][ACV]+2[CY][ABV].
\]

The brackets use \((-1)^{l-1}/2\) on an \(l\)-cycle and the mixed degree coefficient is taken with the negative sign. Passing across three positions gives signs \(+,-,+\). Replacing both left paths by \([YV]\) needs actual near equality in a positive direction. A cycle of rank one alone cannot justify that replacement. The comparisons in inside-cycle (`teams/27/inside-cycle.tex`) use just \(Q(P'-P\pm aZ)\ge-a^2\) at each of three paths and pure diagonal data. An easy mistake is to discard every monomial with a missing probe. Its untouched rank is positive at the measured width. Either a different probe was hit twice or a separate repeated-square test is needed. The explicit sign average in b27in:insert checks these terms.

The new section interface has at most three external pairs together. Products split off the section only where stated. The measured horizontal coefficients must be common across the four phases, or the error must be weighted by the actual vertical entries. The sum of their products can be tested in one direction. The sign of this comparison matters. Write \(D=F-M_0J\), \(U=P_0X_i\), \(V'=\sum_jt_{\alpha ij}P_\alpha X_j\). Then

\[
 2\lambda\{M_0\textstyle\sum_j t_{\alpha ij} W_{\alpha ij}-F(U,V')\}
 = D[U-\lambda V']-D[U]-\lambda^2D[V'] .
\]

Only the first term needs the expensive upper test. The opposite signs of the whole cross are still needed to remove its linear part. For \(s=r+1\), \(a=1/(65536s^2)\) and \(\lambda=a/(128s^2)\), the coarse lower test \(-40s^2\) on the last term suffices. This leaves \(12r\) contributing row directions before the two signs. Rounding the coefficients after a choice that destroys the earlier point measurements is invalid. Either preserve them under continuation or schedule the whole finite coefficient mesh beforehand. There is a difference between the number of contributing terms and the size of such a mesh.

## The single comparison

There can be two strikes, \(x\le y\). In inside-test (`teams/27/inside-test.tex`) put the high-strike top faces and the low-strike bottom faces in a common middle reference \(H\). The three bonuses on \(R,H,N\) are \(P+x,y-x,P-y\), all nonnegative and summing to \(2P\). Grading an arbitrary competitor by the copies bounds the old maximum by the sum of the individual ones. The reverse direction uses sums of near witnesses. One old upper scalar and a comparison on one weighted sum of new witnesses suffice. On the actual preimages one may bypass the old maximum entirely if the clamped inequality is established directly.

The generic identity for the incidence uses both directed image errors. The coefficient of \([U_Y:J]\) is \(p+T-\alpha\), and the one of \([J:U_Y]\) is \(p-T+\alpha\). If an image is only known up to a rank defect, the positive parts must be retained when replacing these terms by upper bounds. Local reductions of different images need their own comparison. The signed mixed term retained in the row estimate cancels at the auxiliary weight \(1/(2\lambda M_0mk^2)\). This is the reason for carrying the signed sum through the incidence instead of demanding small absolute errors on every profile entry. The total remaining tolerance is \(7/8\), with a further \(1/128\) available for the changed upper strike.

## Ordinary matrices and a failure of cheap lifts

A small factorization of the form \(\sum_g U_gBCV_g^{-1}\) leaves the common kernel of the stacked \(CV_g^{-1}\). Large coefficients in \(B\) do nothing to that kernel. This rules out inferring an arbitrary kernel upper bound from the local-generation proof with such a factorization. A second tempting shortcut is to diagonalize the rows on the generic tape. The rows \((1,0,0),(1,2,0)\) then give a counterexample at two. The actual two saturated kernel reductions coincide, while the coordinate kernels are distinct. The graph in inside-graph (`teams/27/inside-graph.tex`) is useful for individual calls and interval prices, and cannot replace the local array.

For a free large upper tape the replacement construction in inside-lattice (`teams/27/inside-lattice.tex`) works in the prescribed congruence lattices themselves. Choose columns in boxes of side \(H_i\) and fixed residue classes modulo \(\Pi\Lambda\). For primitive \(z\) of height \(t\), fixing a coordinate attaining \(t\) leaves a congruence from the other columns onto \(\Lambda_A/t\Lambda_A\). A point atom in the remaining column supplies the factor \(I(A)/\prod_{i\in A}H_i\). Summing over the shells costs \(B_A^{n_A-r_A}\). Using this bound on the full mask list yields actual simultaneous near-semistability at \(\theta_A=(C_A-g(A))/(v-\mu_A)\). The projected index rate \(g(A)\) is essential. Ignoring it would contradict the determinant of the saturated kernel. The largest elementary exponent of a local jet lattice is controlled by the total jet order in a collision block. Its bound is suitable before the fine mesh, unlike a direct bound by the whole determinant.

A lower-rate old prefix cannot be replaced freely. A cheap vector supported in that prefix survives every extension. The fixed-prefix and carry lemmas require an inherited old upper bound or a valid old determinant certificate and enough free columns. Symmetrization uses copies with relabeling. It preserves the actual chosen local lattices on those copies.

## A test on an operator already chosen

The first tensor bound in inside-tensor (`teams/27/inside-tensor.tex`) used near-semistability and a near-optimal opposite subspace. The alternative in inside-count (`teams/27/inside-count.tex`) works for an arbitrary actual kernel \(L\). Set \(Q_x(L)=\sup_{U\le L}(d(U)+x|U|)\). Count lattice vectors at one rational outer radius \(B\) for \(e^{Kx}\). With \(b\) the rational ambient dimension, \(\sigma_b=\log(4b^2)/K\), and \(u\) the rank unit, the useful estimate is

\[
 Q_{x-h}(L\otimes E)\le
 |E|\{uK^{-1}\log N_L(B)+2|L|\sigma_b\}+|L|Q_{-h}(E).
\]

The proof filters by successive short independent vectors. The true rank-one quotient lengths multiply to the covolume and are each at most the corresponding minimum. The loss in substituting them is bounded by the product estimate from the lattice count. The upper counting argument halves the diameter within each residue class, not the radius after choosing an arbitrary new center. This keeps the loss per rank logarithmic in the ambient dimension. No approximation to membership on an irrational sphere is needed. The complementary projected rows cost \((w-|L|)Q_{-h}(E)\). This gives a single count on each actual upper kernel and an opposite upper scalar, with no dual estimate and no separate tensor maximizers. The count can tolerate a few forced short vectors. A bound for a freely chosen matrix is insufficient if the point section uses a different matrix.

## Paying for the main determinant

Two finite repairs are in inside-deficit (`teams/27/inside-deficit.tex`). At upper width \(v=w+J^2t\), lower the main strike by \(\sigma=1/(128(1+w))\). Make \(v-\mu_{\rm env}>4(1+D_*)/\sigma\) before refining the mesh. This absorbs the determinant defect on every free upper copy. It costs \(\sigma(w-\mu)\) on the measured mixed rank after combining the incidences. Paying on every containing rank would lose control.

Alternatively the signed list can be chosen with \(\int F\ge511/512\). A bound on the probability of bad samples alone does not control the possible score on the discarded set. The score is a sum of functions of at most two cells. Preserve their marginals exactly using the projection \(Q\) to at most two coordinates and solve \((1-Q1_B)u=Q1_B\) on the finite product, where \(1_B\) acts by multiplication. The conditional twelfth moment bound makes the inverse a bounded rational linear solve. The law with density \(1_{B^c}(1+u)\) has the original pair marginals and retains the score. This permits charging the positive determinant deficit once on the target. It gives no permission to pay it separately for every copy.

## Remaining incidence problem

The weakest price form here is b27in:clamped with the actual signed sum of witnesses. The stronger test b27in:actualcount applies when the original tape metric and interval quotient really are the ones in the mixed preimages. Neither grants equality between those preimages and a reconstructed free array. One still needs the charged translated images, the required cyclic section identities with their directional upper bounds on the same corrected point chart, and the actual local loss and signed target comparison. A height estimate for one center, a generic equality of ranks, and a separately realized phase table do not imply this simultaneous statement. No ordered PA limit was used to assert finite joint existence.

## Removing the factorization entirely

There is a shorter route than the tensor bound when actual projected lattices are available. In inside-actual (`teams/27/inside-actual.tex`) take a near upper witness \(Y\) in the pressure at \(K\). For a lower bound on the bottom pressure test just \(Y\cap N\). Two applications of supermodularity leave the relative scores at \((Y\cap R)+N\) and \(Y+R\). For \(N\le K\le R\) the distance on \(Y\) is exactly
\[
 [Y:R]+[N:Y]+\Delta((Y\cap R)+N,K).
\]
This cancels the bottom penalty and leaves the outside interval at strike \(-P\). The cost from a common submodular charge is at most \(\rho(N)-\rho(Y+N)\), hence nonpositive for the nonnegative edge charges of b29dg:price on cylindrical bottoms. No uncharged bottom identification is required in this case.

Only a weighted sum of two scores per actual witness is needed. Upper bounds independent of the witness use the two interval calls instead. The integer test b27in:jointcount then uses the product of counts on the actual projected lattices with multiplicities, without any prescribed tensor coordinates. The tail can vanish if the degree is already Lipschitz at \(P\). Otherwise the example \(N=\langle(1,8,0)\rangle\), \(K=R=\langle N,(0,1,8)\rangle\) has both pressures equal to \(-1\) at \(P=1\), yet \(Q_{1/2}(N,K)=0\). At the upper strike \(1/2\) dropping the tail would incorrectly force \(1/2\le0\). This direct test weakens the remaining common-representative requirement to the restriction, count or score, and incidence comparisons. Their smallness on the point system has to be proved.
