# Stress families for the two growth estimates

17 December 2026. These are working arguments for [the growth review](README.md). CG and ET denote respectively [the coefficient](../bounds-growth/coefficients.tex) and [tower](../bounds-growth/tower.tex) supplements. The line numbers in PS refer to [the v1.23.0 source](../../../releases/v1.23.0/schanuel.tex). Lowercase $k$ counts odd zeta coordinates here. In PS's measurement calculation its letter $k$ has the role of the scale $K$ here.

## GE-P1. Why arbitrary multiplicity is essential

Fix $k=0$ and $D=1$, hence one fixed exponent $C$ under either theorem. Take
$$
 P_0(t)=a t-b,\qquad a=2^j-1,\qquad 1\le b\le4\cdot 2^j.
$$
This range even allows choosing $b$ near $a\pi$. OZ5 176–189 gives $P(T)=a^2T^2+4b^2$. The two coordinates of $Q$ in CG 99–105 occur on distinct powers $T^{d-2},T^d$. For $j\ge2$,
$$
 (2^j-1)^2=1+\sum_{h=j+1}^{2j-1}2^h .
$$
The first coordinate already gives $j$ signed positions for the ordinary binary expansion. Thus $N\ge2^j$, whereas for $j\ge 900$ the ceiling conventions give $2j\le H\le 2j+10$. Take $j=2^{C^2}$. Then $\log_2 K\le C(C^2+3)$, so $N>K^C$. One can similarly exceed any preassigned polynomial in $K$ at fixed degree and arity. Moreover the largest diagonal entry of $\mathcal D$ has logarithm at least $(\log2)(j-1)j$. Its norm cannot possibly be charged as a tempered norm. None of this uses an approximation theorem about $\pi$.

This example refutes several tempting shortcuts. A union bound over all subsets against failure probability $K^{-1/x}$ could be useless. A sequence of $b_*$ shears with separate power losses cannot be counted as a fixed tree. Even the $O(H^2)$ *distinct* calls need not fit a fixed tree size. Summing the degree allowance $D_1$ for a separately truncated Taylor expansion on every copy would multiply that allowance by $N$. Taking a determinant of a nearly singular matrix on the whole family of $N$ copies could cost $N$ in a logarithmic frame bound.

### Actual mechanisms in this regime

1. The graph of CG 272–292 is integral even modulo $2^w$ because it prescribes only input blocks by a shear from still free blocks. Its inverse has the negative off-diagonal. A creation or deletion on one exterior position is a signed partial permutation. Their sums have norm at most $b_*$. Only the active equations after restriction involve the two diagonal matrices. The log of each such norm is at most $(\log2)b_* H$. The signs on different positions anticommute in either order. Equal positions give complementary projections with coefficient $\epsilon_j2^{e_j}$. This gives $b_i f$ in every copy simultaneously.
2. In the four residual equations of CG 310–340 solve $A_i,C'_i$ first and $B'_i,D'_i$ next. Write $r_A,r_B,r_C,r_D$ for their residuals. Then
$$
 u_i=b_i f+C_i r_B+r_D+C_i\mathcal D L_i r_A+\mathcal D L_i r_C .
$$
Thus after these known corrections the remaining residual is $w-\widetilde Q f$. On setting $w=0$, a right inverse on its image is minus the orthogonal coefficient along $\widetilde Q$ in each copy. Its norm is $\|\widetilde Q\|^{-1}\le1$, even when individual lists $B_i$ are empty. This last argument uses a single column, with no determinant on the subset family. Orthogonal lifting followed by these corrections gives the simultaneous frames on the active steps. On the reference steps the word coordinates are independent of the unit graph, hence the word projection retains its gauge. This is also true integrally on the projected lattice.
3. There are at most $2b_*H+1$ distinct powers $2^p$. Each pays $1+r+|p|\log2$ in the call budget, where $r=\log K$. PS 15760–82 uses degree addition in $(s,t-p')$ at a bridge vertex $p'$. For a product of $n'$ frames with coefficient bound $\exp(B_i+a\ell)$ at total degree $\ell$, the coefficient of degree $u$ costs at most
$$
 \exp\left(\sum_i B_i+(a+1)u\right)(1-e^{-1})^{-2n'}
$$
in archimedean norm. Indeed distribute $u$ and sum the weights $e^{-\ell}$ over both nonnegative indices at each factor. The nonarchimedean bound uses a maximum. The maximum local slope before this extra unit is integrable by summing over distinct calls. The term depending on $n'$ goes into the fixed-data offset. The Taylor cutoff in the other variable comes *after* taking the product (PS 15676–94). Only a bounded list of gate compositions can add these cutoffs. This yields the allowance PS 20638–68, including the inverse operations. If the order were reversed one could lose a whole factor $N$.
4. One representative cover for each fixed summand suffices for the two-hole estimate. Pullback to the common cover multiplies energy by degree and normalization removes it (PS 15519–28, 21044–52). In PS 16939–79 the offset need only have finite integral at fixed data. The later contribution $\lambda_B B_0/R$ tends to zero as $B$ tends to infinity, separately for each fixed replica count and all the fixed input including $N$. Here $B_0$ is the integrated offset in that paragraph. The diagram uses a single test per packet, quotient, mesh entry and midpoint on an entire block. The numerical union bound PS 17684–17717 does not split that test into separate events for each subset.
5. On a single operation with $O(vN)$ independent scalar inputs, absolute length errors add before division by $N$. Distances combine in square sum before division by $\sqrt N$. A non-block-diagonal shear is reduced by singular values on its source and target blocks (PS 13239–57). Composition with the same real wire automorphism does not amplify a defect. For an arbitrary graph between the prescribed unit positions, the norm bound is obtained before applying this rule. The number of layers depends only on the fixed diagram. A row applied to all copies with one cold target per copy uses the same grades in each copy, with the same worst Smith allowance. The product of their kernel cardinalities has logarithm $N$ times the one-copy loss. This cancels in the prescribed normalization.

The argument works with internally finite $N$ larger than every element of a proposed size cut. No set-theoretic induction on membership in that cut is needed. All diagrams in these five checks are finite number-coded lists for fixed inputs. The asymptotic variable in the offset calculation is the inner block length, taken before the replica limit.

## GE-P2. Where a tower of variable height would enter

A hypothetical rule
$$
 \text{new error}\le \epsilon+\exp(12/\epsilon)\sqrt{\text{old error}}
$$
would be a serious obstruction. To certify output at most $\alpha$ by this rule, one needs $\epsilon\le\alpha$ and old error at most $\alpha^2\exp(-24/\alpha)$. Applying the rule backwards for $P$ successive stages permits a loss of tower height proportional to $P$. For example an inherited error equal to $\epsilon^8$ would give a term $\exp(12/\epsilon)\epsilon^4$ tending to infinity. It would be invalid to put such a term into ET's $G_t$ iteration with $t$ chosen before the radius.

Here is the check at a single downward square, using the indexing of PS 11841–82. Write
$$
 x=W_{i,j},\quad b=W_{i,j+1},\quad c=W_{i+1,j},\quad a=W_{i+1,j+1}.
$$
If $i+j=0$, then $a$ is literally the higher comparator output of $b,c$. If $i+j<0$, the two lower comparator outputs $b,c$ are each formed using $a$ and one of its neighbors on the diagonal of $a$. In either case both incoming sides at $a$ are direct input-output edges. For $i+j=1$ the common lower corner $x$ is on the initial path and $b,c$ are higher outputs from pairs containing $x$. For $i+j>1$ this last description remains true. The two initial outputs at weights zero and two may also be treated together. The argument does not use the assertion that the opposite corner recovered from a later layer is an exact comparator output of the already formed diagonal.

Hence the defect of a directed side of the disk is bounded by actual signed self-defects on inputs, using PS 11380–95. Conjugation with reversed order gives the complementary orientation. Each such input is a full-pad Maxwell node. The scalar bound is at most $2/r$ in these units. The path energy is multiplied by at most $2^{2P}$, independent of the disk accuracy. This controls exactly the error *inside* the radius factor in PS 11826–39. In contrast the inherited omitted gain $\sigma$ first occurs at PS 11899–11905. For $|z|\le R+1$ the repeated-node shear costs at most $T\log(4+(R+1)^2)/r$ in either direction. Each intermediate offset on an omitted piece is bounded by the two endpoint offsets and directional defects. Two grades therefore cost at most $64e$ per defect per grade at
$$
 e=16\left(\sigma+e_0+\log(4+(R+1)^2)/r\right).
$$
The change of order of centering and grading costs $64\sqrt e$ in distance. In the good dyadic shear the two integral unimodular changes preserve common bands, and the shifts are bounded by $p$ when both denominators divide $2^p$. The at most six switches use only the defect and reversal estimates. These transformations preserve distances before grading. No operator norm of the inverse shear is used on an inherited distance. Thus the additional term in the restricted disk bound is $2^{32}(V+1)e^{1/8}$ (PS 11943–61). The final chord comparison costs a fixed additional power. Only the independent logarithmic term above depends on the common radius.

This check covers the actual sides used to construct successive diagonals. It does not assert a direct signed self-defect bound for any pasted arrow, an arbitrary restriction, or an arbitrary reconstructed corner. Later rectangles and the rank-two comparisons take their propagated errors in a list of fixed-power bounds, as in PS 11868–80 and 12717–49.

## GE-P3. Two apparent loops in the precision order

**Sweep and local bounds.** Choosing the residual width $T/q$ affects the localization constants in the shifted sweep. If these constants were included in the same $V$ used to define $q$ this could be circular. The last clamp bounds localization and orbit speeds uniformly in the path iteration (PS 11161–96, 11334–50). The two distinguished comparisons at shift $1/8$ and the sweep at zero give a coarse bound on the symmetric defects using $O(P)$ consecutive edges, before any fine-mesh propagation. At a fixed endpoint of the mesh, propagate by summing path errors there. Monotonicity then costs at most $T/q$ against a linear profile and $4V/q$ for its metric integral. Thus $q$ belongs only in the constants $t'$ for the initial path, after $V$ is chosen. At $a'=R(t')$ the terminal condition $2^{m'}\ge4(p'+1)A_1a'$ makes the geometric term at most $1/(4a')$. The other terms in PS 11329 are bounded by PS 12818–39 at $r\ge E_{518}(a')$. In particular even the path constant $2^{m'p'+4}(A_1+1)$ only needs to be small after multiplying by $r^{-1/4}$. Neither the number of later propagations nor their exponent depends on this constant.

**The second activation interval.** Taking the midpoint precision itself as the new activation parameter would change the block count after the required test precision had been selected. Instead keep $v=100z^3$, $v'=200v^3$, the two block widths $1/(100v^2),1/(100(v')^2)$ and the auxiliary interval $[1/(200v^3),1/(100v^3)]$ fixed. Their reciprocal lengths, the summed blocks and the required powers enter $t_1$ before $v''=R(t_1)^2$. The bound
$$
  2/(100(v')^2)+1/(4v')<1/(100v^3)
$$
leaves the auxiliary contraction loss at most $8P/(100v^3)$ plus the alignment errors. For $P\le v$ this and $2/(100v^2)+1/(4v)$ together are less than $1/z$ with slack. A common interval count $m''\ge100(v'')^3$ suffices for each oscillation test. The two tests may choose different midpoints. The tested functions have total decrease per grid at most $4P+1$ after a $4/r$ envelope correction. There are at most $t_1$ grids. Thus summing the disjoint decreases then taking a minimum gives order $1/v''$ without adding $m''$ errors. The gap condition $\log v''/r<|J'|/(3m'')$ follows at $m''\le r^{1/4}$ and $r\ge E_6(v'')$ for either interval. Only the original exponent interval is used in the probability list.
