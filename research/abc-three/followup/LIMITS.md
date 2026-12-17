# Which shortcuts have been tested?

[Reader's guide](README.md) · [Constants](RESEARCH.md) · [The transport test](TESTS.md)

Each entry gives a useful local fact, the hypothesis that limits it, and a test for a successor. The auxiliary symbols in each entry are local. In particular $N$ in the angular source counts nodes, whereas $N$ in the abc inequality controls the loss.

## T3H-11. Exact matching and the cost of extra directions

**Local factorization.** [T3-P04–06](../attempt/price/notes/dilation.md) verify interpolation along a single first-step line over a split field. With a rational coefficient lattice, multiplying a step in position 12 by $\alpha$ and a step in 23 by $\alpha^{-1}$ makes one commutator rational. It still leaves masks $(i,j/\alpha,z+ij/\alpha)$ on which a subsequent 12-line at constant third coordinate cannot in general vary $i$. The [worked example](TESTS.md) tests the related division by $\ell$.

[T3-P07–10](../attempt/price/notes/polynomial-masks.md) permit a separate univariate mask for each summand of a channel. For $B$ an indeterminate and $u$ a lift at $\ell$, the polynomial
$$
 Q(B)=\sum_{j<s}\binom rj u^{r-j}(B-u)^j,\qquad r\ge s,
$$
gives $B^r-Q(B)$ divisible by $(B-u)^s$. This is useful when a large root has been written as $\beta^r$ and $\beta\equiv u$ locally. However the companion residual $\widehat v-Q(B)^k$ has derivative $-kr u^{kr-1}$ at $u$, a unit modulo $\ell$ for $\ell\nmid kru$. It cannot belong to $(\ell,B-u)^s$ for $s\ge2$, since differentiating any product of $s$ factors leaves at least one factor vanishing modulo $\ell$ there. A word with simple shifts in this ideal reaches step $s$ only in its $s$th power, by the matrix product law. This argument applies to **formal identities**. Equality after using $\beta^{kr}=v$ can change the derivative. One needs a height and box calculation for any use of this high relation.

**Displacement ranks.** [AR3-D01–04](../attempt/arrays/notes/displacement.md) bound the height needed for an $m\times m$ matrix $R$ when $Z_j(t)_{ab}=R_{ab}(x_a(t)-y_b(t))^j$ with affine offsets and invertible leading coefficient matrix. For $r_1=\operatorname{rank} Z_1(\lambda)$ and $L_0$ the joint positive log height of the slopes and constants,
$$
 j(1-\Delta/m)h(\lambda)
 \le h_{\rm pr}(R)+\log m+j(L_0+\log8),\qquad
 \Delta=\min\{m,\tbinom{j+1}{2}r_1\}.
$$
Here $h$ is absolute logarithmic height and $h_{\rm pr}$ the projective version. The corrected multiplicity argument uses the joint column span at **all orders below $j$**. Constant-term rank by itself does not give $j$ times the nullity as multiplicity. The counterexample in AR3-D03 has zero determinant at zero and derivative $6$. Small leakage of a packet of growing dimension over varying prime fields has not been shown to imply small characteristic-zero displacement rank.

**Changing where the data sit.** [T3-P11–13](../attempt/price/notes/output-profile.md) give a common output space for one interpolation error. [T3-P14–16](../attempt/price/notes/two-mask.md) put both masks at the same outside site with a second packet and place the stack on the left. The horizontal comparison can use a common image instead of a common kernel under that orientation. Its cost includes the ambient-to-packet dimension ratio. One must still bound the vertical span of the actual blocks and the target price with the proposed stack location. The collinear target test there assumes a column-independent motion. Check this if using many branches.

[AR3-X13](../attempt/arrays-next/notes/mask-limit.md) tests even an invertible dense matrix with equal-fiber outside address maps of sizes $a,b$. Compared with the reference $P=|AL|\log a+|LM|\log D+|MT_0|\log b$ for an address of size $D$, the price is at most
$$
 P-\tfrac12\max\{(|AL|+|LM|-|AM|)\log a,
             (|LM|+|MT_0|-|LT_0|)\log b\}.
$$
Merging two sites removes one duplicated index and allows an inverse matrix operation on one side. The resulting exact three-site diagonal price gives the corresponding deficit. The stack itself can sometimes use the first saving, so this is a warning against a particular reference lower bound.

[T3-P29–30](../attempt/price/checks/three-route.md) test the alternative of reserving one coordinate per helper. On full words of length $I$ with $D_0$ symbols let only coordinate $i$ move at helper $i$, every row having an off-diagonal nonzero entry. With $x,x,(y,i),y$ at $A,L,M,T_0$ the cut $ALT_0\mid M$ has rank $D_0^I I$, while the identity target has rank $D_0^I$. For fixed $y$, changing just $x_i$ gives a separate pivot for each $i$. This costs the log of $I$ times the distance **on the collapsed two-site placement**. There is no inference of that exact price gap at every noncollinear placement. Replacing the full address by a sum modulo $D_0$ also fails to identify a displacement when changing two coordinates by $+1,-1$ changes the physical value by the difference of two independent directions.

## T3H-12. Triangular columns and high Witt coefficients

[AR3-X07–09](../attempt/arrays-next/notes/triangular.tex) give a useful operation in the original four-site geometry. With a curve $z(t)$ having distinguished coordinate $X'(t)=d+t$, let the columns at the stack site be
$$
 C_h=[t^h]\,W(t)\otimes(Q_r(z(t)))_r,\qquad 0\le h\le K .
$$
Assume the test at the opposite site can pair the rows $Q_r$ against $(X'-d)^bG$ on all required packet inputs. All other packet operations are fixed as $t$ varies, though they may depend on the actual masks. Its output at $(h,b)$ is the coefficient of $t^{h-b}$ with $G$ alone. It vanishes below the diagonal and on the diagonal uses only $W(0)$ and $G$ at $z(0)$. In the whole word the two outside sites know a test position $j$, while $M$ knows the insertion position $k$. For each $j$, all $k\ne j$ terms together are the shorter insertion word times the tested helper stack up to relabeling. **Subtract these terms before applying the grading.** Only then can the two sites grade by $h,-b$ on one and the same tested factor. For clarity, scale the local indices by $a$ raised to their grades, for nonzero field elements $a$. Once total grades lie in $[0,K]$, the $l$th tensor power has degree at most $Kl$. Interpolate its constant with $Kl+1$ nonzero nodes. Dividing the sum charge by $l$ costs at most $w\log(Kl+1)/l$ for width $w$ before the residue errors. Fix $K$, then $l$ and the necessary format exponent before taking the prime sufficiently large. See [the original checks](../attempt/arrays-next/notes/triangular-check.md).

The gain is a full diagonal wire of length $K+1$ without a separate soft-sum charge for extracting the diagonal. The hypotheses still include expanded row sets, helper errors, a charged insertion **with all its high coefficients**, and common motion overheads. For integer digits $v=P(d)$ the curve $E(t)=v-P(d+t)$ fixes $P(d+t)+E(t)=v$. Even $[t^a]E(t)^a=(-P'(d))^a$ can be large. An upper bound at $E=0$ cannot replace this coefficient bound. A Laurent scaling in AR3-X09 enforces the row cost if a common polynomial family $W$ exists. At helpers the scalar must then be inverted in the Witt ring, including the positive slots.

Two checks apply to attempts to avoid those costs.

* [T3-P25](../attempt/price/notes/digits.md) uses $P(X)=P_0(X^r)$ with $P_0$ monic of degree $k_0$. Reduce in the free basis $X^i,\ 0\le i<rk_0$ over polynomials in $P$. If $W=\sum_{a=0}^{d_x} X^a W_a(E)$ with $d_x<r$, wrapping from $X^{i+a}$ can affect only output indices congruent to $0,\ldots,d_x-1\bmod r$. Discarding those indices removes the dependence on the digit coefficients in the retained formula. This needs the stated degree bound on the **whole motion**, with $E$ treated as a separate argument, and a decoder on the retained indices. [T3-P06](../attempt/price/notes/dilation.md) tests symbolic moving lines using $dz-x\,dy$. Incidences of horizontal lines at three distinct parameters preserve vanishing of this form along the line, while adding the formal parameter to $z$ changes the form by its differential.
* In length two, for odd $p$, [AR3-X04](../attempt/arrays-next/notes/carry-rank.md) computes $C(X)=(P(X^p)-P(X)^p)/p\bmod p$ for $P\in\mathbb Z[X]$ of degree $1\le k<p$ preserved modulo $p$. In $C=\sum_{a=0}^{p-1} X^a C_a(X^p)$ the span of the $C_a$ with $a>0$ has dimension the number of distinct nonzero roots of $P\bmod p$ over the algebraic closure. A squarefree polynomial of degree $k$ with nonzero constant modulo $p$ therefore already costs $k$ in the indicated decomposition. Small order $T$ or few ordinary powers of $P$ alone give no bound eliminating this contribution. This is an identity of polynomials, not a lower bound on every family restricted to finitely many jets.

A second diagnostic from [AR3-X04–05](../attempt/arrays-next/notes/carry-rank.md) concerns branch selection. Suppose a two-variable tag $(X,C')=(\eta d,\eta^{-1})$ uses $k$ branches, and all allowable rows are spanned by $X^i(C')^j$ with $|i-j|\le l$. On the joint jets through ordinary order $J$ the row rank is at most $(2l+1)(J+1)$. Remove the unmatched power, then truncate the expansion in $XC'-d$ after order $J$. To recover $k\binom{J+2}{2}$ columns would require $2l+1\ge k(J+2)/2$. For a fixed matrix $A$ over algebraic integers of rank $D$ and reduction ranks $r_v$ at a finite list of places over primes $\ell_v$, a nonzero $D$-minor yields
$$
 \sum_v n_v (D-r_v)\frac{\log\ell_v}{e_v}
 \le D\sum_{w\mid\infty} n_w\log^+\|A\|_w+\log(D!),
$$
where $e_v$ denotes ramification index. Row elimination with unit pivots puts at least $D-r_v$ rows of that minor in the maximal ideal. Apply the product formula to the determinant. Replacing $D-r_v$ by a larger factor times it needs a higher-order divisibility proof. Applying this to a different matrix at each prime would also lose the summed estimate.

The brief renewed examination stopped here. A candidate that keeps the physical motion fixed while varying only ordinary columns must verify the helper identity to the **enlarged** column order. The [old transfer through $2J$](../attempt/arrays/checks/partial.tex#L1960-L2085) uses $J$ for each increment family. For example, with the Witt center fixed and $X'=d+t$, the discarded factor $(d-X')^{2J+1}=(-t)^{2J+1}$ is visible at that higher order. This countertest concerns justification by the old truncation alone. A special cancellation along a new curve would require its own identity. There is no construction here of the required polynomial transport.

## T3H-13. Laurent parameters, angular interpolation and ordinary projection

The [cyclotomic paper](../attempt/arrays/checks/cyclotomic.tex#L1629-L1821) gives a parametrization $z(\theta)$ of the records solving the mark and auxiliary equations by Laurent identities. Roots of unity can match unit residues at a chosen degree-one place, one tuple per extended place at first precision. A separate exact interpolation works when the **entire** array $W(\theta)$, with common index sets and every tag, has the prescribed Laurent degree $D_W$. A product grid of roots of order $m>2(D_W+k^4T)$ suffices to append $W(\theta_*)\otimes D_*$ at the stack site by a single linear map. Lift the free parameters first, then evaluate the formulas by Witt operations. For example, in $\mathbb Z/9$ the Teichmüller values $[1]+[1]=2$ and $[2]=-1$ differ. The [Witt certificate](../attempt/arrays/checks/cyclotomic.tex#L1822-L1976) does not produce the polynomial array or bound the height of its target.

[AX3-1–3](../audit/ordinary.md) give a sharply specified possible shortcut at $T=L^{60}$. On the full Laurent family, one ordinary row $h$ of weighted degree at most $kT/16$ in the small labels, satisfying $h(z(\theta))D(\theta)=0$ identically but $h(z_*)S_1\ne0$ for unboundedly many split primes, would contradict the integer kernel estimate. A single maximal minor controls a spanning list of the modular kernel outside finitely many primes. On the target, divisibility from the second block exceeds the height bound from the first.

For a permitted shifted choice of the representatives, [the graded calculation](../attempt/arrays/checks/cyclotomic.tex#L1985-L2042) and [its corollary](../attempt/arrays/checks/cyclotomic.tex#L2216-L2230) show why the shortcut cannot be obtained by a general projection onto the bases. Under the stated weights and algebraic independence of the free parameters, a nonzero multiple $P=m_0^h Q$ in label polynomials on that family costs weighted degree at least $kh(\lambda_2+D_g)$, with $D_g=\sum_\nu b_\nu a_\nu$. At $h=T-3J$ this exceeds the available $kT(D_0-1/20)$. Hence the proposed row annihilates the first block identically too. See [AR3-Y06–08](../attempt/arrays/checks/cyclotomic.md) and [the related monic-extension and Taylor tests](../attempt/arrays-next/notes/specializations.md). Restricting to finitely many specializations may introduce new relations. One then needs a new small-height kernel or reconstruction proof for those specializations.

[T3-P17–20](../attempt/price/notes/frequencies.md) achieve useful polynomial dependence for certain **scalar** motions. [The angular theorem](../attempt/price/modules/angular.tex#L36-L61) and [corollaries](../attempt/price/modules/angular.tex#L607-L676) supply interpolation on a restricted band $D-P<u\le D$, including positive slots under stronger hypotheses. The endpoint restriction matters. For a grid of order $N$ with $p\equiv1\bmod N$, $h=\lceil M/P\rceil\le d$ and $u+hP\le D$, $Z_0^u(1-Z_0^P)^h$ has order at least $M$ at $[1]$ and coefficient one at $u$. Its weight residues lie in the allowed $u,\ldots,u+d$ classes. For $t$ on that grid, the version with $1-t Z_0^P$ has order at least $M$ at $[t^{-1}]$. Applying a proposed reading of degree below $N-d$ gives a polynomial of degree below $N$ in $t$ vanishing on all $N$ nodes with constant one. This obstructs that recovery at zero. See [AR3-W03](../attempt/arrays-next/notes/ang-check.md) and [T3-P21–24](../attempt/price/notes/noncentral.md). An activation must specify its exact subspace and why those obstructing powers are absent.

## T3H-14. Moving the target lift

[The variable-lift calculation](../attempt/arrays-next/variable.tex#L1644-L1683) shortens the records to the two coordinates and the three types of entries per group. Keeping the mark and Bézout equations, for $k>s^{100}$ and the stated prime exclusions it achieves $C'=s^{30}$ in the degree and energy bounds in that proposition. The common nonzero value is at **some** lift of the target bases, possibly depending on $p$. It is not guaranteed at the reduction of the original integer records. [The prime lemma](../attempt/arrays-next/variable.tex#L1744-L1761) uses R29 to produce arbitrarily large primes with $j\mid\operatorname{ord}_p(r)$ and $v_p(r^{p-1}-1)=1$ for one fixed positive rational $r\ne1$ and $j\ge1$. A nonzero first slot alone has not been shown to force the required nonvanishing. [The unramified-place version](../attempt/arrays-next/variable.tex#L1856-L1900) uses the last ghost isomorphism with residue $Z_0^P$, not an identification of $Z_0$ with the ordinary reduction at arbitrary residue degree.

[The rigidity theorem](../attempt/arrays-next/variable.tex#L2225-L2299) concerns a fixed short list of polynomials through total degree $s-1$. Write the target defects as $F_\nu^*=M_\nu(X)-G_\nu^{e_\nu}Y_\nu$ in $r$ perturbations, with original constants. Assume the $F_\nu^*$ are in the field span of the fixed helper equations, or each agrees coefficientwise with a helper equation modulo each of finitely many unramified places over distinct primes. Let $e^{h_*},e^{h_1}$ bound absolute coefficient sums for target defects and helper equations respectively at every embedding. Let $ae^{h_x},be^{h_x}$ bound the sums for the coordinates. With nonnegative $h_*,h_1,h_x$, put $d=(r+1)^s,\ h=d(h_1+\log(sd))$. Require
$$
 h+2h_x+\log(2s)<(1/N-6/s)H,\qquad
 \sum_v n_v\log\ell_v>h+h_* \quad\text{in the congruence case}.
$$
Under these hypotheses, any common zero-base perturbation solving the helper equations keeps $bX_1=aX_2$ modulo $t^s$ on characteristic-zero arcs and modulo $p^s$ for sufficiently large unramified residue characteristics. The group product giving the rigidity is $\prod_\nu g_\nu^{e_\nu-1}\ge ab\exp((1/N-6/s)H)$. This constrains the ratio, while common radial variation remains possible. See [AR3-V01–07](../attempt/arrays-next/checks/author.md) for the precise size and list conditions.

One cannot simply combine this line with the [conditional Euler extraction AX-03](../four/attempts-price.md). The latter requires a nonzero pairing with the largest distribution profile on the diagonal. [AR3-X06](../attempt/arrays-next/notes/profile.tex#L169-L236) proves this pairing vanishes for the stated three-mark auxiliary forms when $p>2A$, even choosing a new largest profile after a nonzero derivative of loss at most $3sP$. With the profile's total degree $L_{\rm prof}\le 2D+\Lambda$ and $m=D-4s+1$, a derivative of order $b$ restricted to the diagonal would have three linear factors each to at least $m-b$ if $b<m$. For $2b<3m-L_{\rm prof}$ the degrees force zero. The diagonal case is $b=0$. This correction concerns the proposed noncancellation assumption, not R32's determinant elimination.

## T3H-15. Integral representatives and small units

For an algebraic integer $\alpha$ of degree $D$ and conjugate bound $A\ge1$ write $C=D A^{D-1}$. [T3-P26–27](../attempt/price/notes/digits.md) construct small integral representatives in extensions at all places over a modulus and give a shared list of digit directions. [AR3-X11–12](../attempt/arrays-next/notes/units.tex#L21-L46) give a two-sided bound when $\alpha$ is invertible modulo $m>1$ in $\mathbb Z[\alpha]$. There is an algebraic unit $\eta\equiv\alpha\bmod m$ in an extension with
$$
 \max\{|\sigma\eta|,|\sigma\eta|^{-1}\}\le 2 C^{1/r} m^{2+2/r}
$$
for all embeddings and any prescribed integer $r\ge1$. This controls Laurent evaluations even with negative powers. The exhibited polynomial degree can be very large. No short family of directions closed under the required offset products follows.

With $n>r\ge1$, $\alpha\ne0$ and every prime of an integer $m\ge2$ avoiding its norm and $\binom nr$, [T3-P28](../attempt/price/checks/three-route.md) gives a root of relative degree at most $n$ with conjugate bound $2m C^{1/(r+1)}$. For any specified rational probability weights on primes of $m$, the weighted bad-place mass where $(\eta-\alpha)/m$ fails to be integral is at most $r/n$. The root is selected by averaging with multiplicities and normalized extension weights. This conclusion is an average, and the log cost of a denominator raised to power $h$ can still reach $h\log m$ at a bad place. A family needs joint height bounds and one admissible masking system. [A4-HO1–2](../../../verification/four-level.md) explicitly keep this issue open.

## T3H-16. A distinct prime criterion

The alternative [implementation map](../../abc/notes/alpoge-criterion.md) uses one prime $p>k$ avoiding a specified nonzero $M$ at which **every** member of the final bounded null space vanishes. Starting from $V=0$, write one stage schematically as
$$
 V\ \longleftarrow\ V+\left(D_k\cap D_{\tau,\gamma_j}
       \cap\bigcap_f\big[(\operatorname{span}\{U_{jf}\}+R+V)D_k\big]\right).
$$
Here $D_k,D_{\tau,\gamma_j}$ are the ordinary and weighted cutoffs in the source's normalized Witt degrees, $R$ is its bounded relation space and the $U_{jf}$ are the prescribed Frobenius powers at the bases. Products denote spans of products. The multiplier cutoff $D_k$ is a separate requirement. Vanishing of one preferred polynomial or of a separate specialization does not prove the criterion. The rational abc application takes $J=4\log c$, $M=bc$ and two stages. The exhibited evaluation $(bc)^{p^m(2\kappa+1)}$ is nonzero there. The same prime must work for the whole space. For the intermediate lifting criterion the order is
$$
 \exists q\le2J^{10}\ (q\nmid M),\quad
 \forall\text{ permitted lifts }(y,e,\rho),\quad
 \exists p>k\ (p\nmid qM),\quad
 \forall\text{ permitted integral }z\text{ with }
 q^{e_i} z_i\equiv y_i\pmod {p^{n'}}.
$$
Here $p,q$ are primes and $n'$ is the Witt length. Both the numerator heights and the growth of $q^{e_i}$ have separate bounds. The graded lattice comparisons and scale-sensitive residue estimates in that argument have not been derived from R32's prices. The smaller constant is a comparison target, with no PA transfer asserted.

The [Kummer computation AR3-X10](../attempt/arrays-next/notes/kummer.md) is also a separate relaxation. Its numerical scores do not construct simultaneous rows in the required integral comparison. None is an input here.
