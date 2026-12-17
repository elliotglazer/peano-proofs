# A bounded obstruction to joint transport on loops

17 December 2026. Original work on the proposed transfer, independent of the arithmetic recurrence in the target model. This is a counterexample to a **method**, not to a density conjecture. I do not assume the indicator constructed here avoids pairs. In fact its square pair correlations are positive.

## HE-01. Statement that fails

Write $\mathbf e(u)=\exp(2\pi\mathrm i u/3)$ on $R=\mathbb F_3$, and use the hyperbolic pairing
\[
 H=R^2,\qquad B((x,y),(x',y'))=xy'+x'y,\qquad
 Q_h(x,y)=(x+\beta_h)y,\qquad \beta=(1,-1,0).
\]
The slot index $h$ takes the values $1,2,3$. Each $Q_h$ has polarization $B$, and its normalized Gauss sum is $1/3$ by first summing in $y$.

Consider the following hypotheses on a binary system with one loop bit and one bit on each unordered pair, all independent and fair.

* Edits flipping individual bits are commuting probability-preserving involutions, changing no other bit. The system and its marked functions are exchangeable. A star action in each slot is a measure-preserving action of a copy of $H$ at each vertex. All these actions commute with one another and with the flips and preserve the bits.
* For the variable $Y_h$ in slot $h$, assigned a Fourier label $a_i=(x_i,y_i)$ at vertex $i$ by the characters $s\mapsto\mathbf e(B(s,a_i))$ of that slot's stars, an edit of a pair $i,j$ by $D_{ij}$ has multiplier $\mathbf e(D_{ij} B(a_i,a_j))$, and a loop edit has multiplier $\mathbf e(D_{ii}Q_h(a_i))$. These are linear identities on the finite Fourier projections, for all allowed binary edits.
* Each variable has modulus one. On each finite patch the squared norms of its Fourier projections at lists of labels give the independent uniform law on $H$. The law of the full list of unshifted variables at one binary assignment is independent of the specified bits on any finite patch.

These hypotheses do **not** suffice to replace every edit by an arbitrary additive edit with the same multipliers and all the same one-point joint moments. Even an indicator given exactly by a constant and six signed slots can leave $[0,1]$ under this procedure. The failure concerns the **joint** law and is invisible in a single slot's Gram matrix. It persists on arbitrarily large logical blocks, including all factorial sizes. The example uses nonhomogeneous refinements, and does not address a claim restricted to homogeneous ones.

## HE-02. System and edit maps

Everything can be defined on any finite vertex set. Take independent variables

* fair loop bits $b_j$ and unordered edge bits $X_{ij}$ for $i<j$,
* uniform $x_j,z_j\in R$ and uniform $c_j\in\{1,-1\}$ at every vertex,
* a uniform vector $r\in V=\{r\in R^3:\sum_h r_h=0\}$.

Use the notation
\[
   w_{j,h}=z_j+\beta_h b_j,\qquad
   P_{j,h}(u)=c_j(u^2-\beta_h u),\qquad Y_h=\mathbf e(r_h).
\]
The key identity, also for a symbol $t$ outside the bit alphabet, is
\[
 \sum_{h=1}^3 P_{j,h}(z+\beta_h t)
    = 2c_j t(t-1) .                                                \tag{1}
\]
Indeed $\sum_h1=0$ in $R$, $\sum_h\beta_h=0$ and $\sum_h\beta_h^2=2$. The right side is zero on both allowed symbols.

At every operation below keep $x,c$ unchanged. When a bit flips, write $D$ for its new value minus its old value as a signed integer. For an edge flip change $z_i$ by $D x_j$ and $z_j$ by $D x_i$. For a loop flip at $j$ change $z_j$ by $D x_j$. In every update, including the stars below, add to $r_h$ the sum over changed sites of
\[
             P_{j,h}(w^{\rm new}_{j,h})-P_{j,h}(w^{\rm old}_{j,h}).
                                                                    \tag{2}
\]
For a star in slot $h$ with parameter $(u,v)\in H$ at $j$, change $z_j$ by $u$ with the rule (2) on **all** slots, and add the vector $v x_j s^{(h)}$ to $r$, where $s^{(h)}$ has a $1$ at $h$, a $-1$ at the cyclic successor and zero elsewhere.

By (1) and $\sum_i s_i^{(h)}=0$ these updates preserve $V$. They commute because all changes to the $z$ coordinates add independently and (2) telescopes, while all extra translations depend only on fixed data. The inverse of a flip is itself, and the stars have the additive group laws. They preserve the probability by triangularity, translating uniform coordinates and flipping independent bits. They respect the action of permutations of sites. The root law is independent of all the bits and all the $z,x,c$ as stated. Forcing a finite assignment gives exactly the law conditioned on it by the flip rules. All finite subsets have consistent laws for their root data and operations, with no infinite sum in the definition of any edit. Stars of other slots need not fix a particular $Y_h$. No such independence is being asserted.

## HE-03. Fourier rule and the joint obstruction

For slot $h$ at vertex $j$ the ratio of the translate by $(u,v)$ to $Y_h$ is
\[
      \mathbf e\big(vx_j+P_{j,h}(w_{j,h}+u)-P_{j,h}(w_{j,h})\big).
\]
Fourier expansion has first label $x_j$ exactly. At any second label $y$ the coefficient after factoring off $Y_h$ is
\[
 C_{j,h}(y)=\frac13\sum_{u\in R}
       \mathbf e(P_{j,h}(w_{j,h}+u)-P_{j,h}(w_{j,h})-yu).
\]
Its squared modulus is $1/3$, since in the squared sum the difference $v$ leaves a sum over the other variable with linear coefficient $2c_j v$. Only $v=0$ survives. The formula factors across sites. Thus at each specified list of $m$ labels the squared norm of the projection is $3^{-2m}$, using also independent uniform $x_j$. Conditioning on **any** finite bit pattern has no effect on these weights. Orthogonality follows from the measure-preserving star action and the elementary character sums.

On an edge $i,j$ rule (2) for $Y_h$ evaluates the two expansions at $D x_j,D x_i$, giving the multiplier with $B$. On a loop the change to $w_{j,h}$ is $D(x_j+\beta_h)$, giving exactly $Q_h$. The same expansion works for simultaneous edits. All terms keep their $x_j$, so the multiplier argument can also be read after projection to the first labels. The conjugate variables have the same formulas with negated phases. In particular ordinary binary joint moments and linear combinations are computed on one common outside point.

The formal extension from current zero loop at $j$ to the value $2$ evaluates the same expansion at $2(x_j+\beta_h)$. Thus the putative three new variables are $\mathbf e(r'_h)$ with
\[
 r'_h-r_h=P_{j,h}(z_j+2x_j+2\beta_h)-P_{j,h}(z_j).
\]
Their product is $\mathbf e(c_j)$ by (1), whereas $Y_1Y_2Y_3=1$ everywhere on the binary space. Even its real expectation changes from one to $-1/2$.

Here the frequency obstruction can be identified explicitly. A joint Fourier triple at a site has the form $((x,y_1),(x,y_2),(x,y_3))$. In its expected contribution to the product, summing over $z$ forces $\sum_h y_h=0$. To see this, substitute $u'=w_{j,h}+u$ into the formula for $C_{j,h}$, factor out $\mathbf e(-P_{j,h}(w_{j,h})+y_h w_{j,h})$ and use (1). Thus the contributing joint group is contained in
\[
 L=\{((x,y_1),(x,y_2),(x,y_3)):\ \sum_h y_h=0\}.
\]
It is totally isotropic for the sum of the pairings and projects onto each slot. Nevertheless the sum of the refinements restricts there to $y_1-y_2$. Testing it at powers zero and one gives one in both cases, while testing at power two gives $-1/2$. This shows exactly why a signed-frequency argument inferring full support in the kernel of the sum of refinements fails. The concentration on $L$ itself is compatible with the counterexample.

## HE-04. An actual indicator and an independent projection warning

Let
\[
 A=\{(0,0,0),(1,0,2),(1,2,0)\}\subset V.
\]
Let $A_h(t)$ count points of $A$ with coordinate $h$ equal to $t$. In the order $0,1,2$ the three tables are
\[
      A_1=(1,2,0),\qquad A_2=A_3=(2,0,1).
\]
The following identity holds pointwise on $V$:
\[
       \mathbf 1_A(r)=\frac{\sum_h A_h(r_h)-2}{3}.                 \tag{3}
\]
For a direct proof, a point of $V$ matching two coordinates of any point of $A$ equals it. For a fixed point of $V$, the three possible differences $r_1-r_2$ are represented exactly once by the three points of $A$. A different point lying on its difference line matches no coordinate, since its vector difference is a nonzero multiple of $(1,1,1)$. A point off that line matches exactly one coordinate, because a sum-zero vector with first two entries different has distinct entries and includes zero. Counting the three contributions gives (3).

Each $A_h$ is a linear combination of the three characters of $R$. Thus (3) provides an exact compact representation by the constant and the six terms $Y_h,\overline{Y_h}$. Each of the six is nonzero in the expansion, since the count entries are not all equal. All nonconstant single-slot Gauss sums have the same modulus $1/3$. The density is $1/3$. With current loop zero the extended function is (3) at $r'$. When $c_j=1$ the result $r'$ is uniform on the coset $\sum r'_h=1$ conditional on $c_j,x_j,z_j$, by translation of $r$. The point $(2,1,1)$ gives value $-2/3$. It has probability $1/18$ in the unconditional experiment after the prescribed edit. Thus preserving even positivity for a bounded indicator fails.

This indicator is not avoiding. For example a fresh one-loop replacement has positive probability of leaving $r$ unchanged if $x=0,z=0$, by the binary zeros of each $P_h(\beta_h t)$. The same holds for a fixed prescribed finite square when all its $x,z$ vanish. The construction is a negative test of the extension rule only.

There is a separate danger with **projecting out zero Gauss terms before trying to prove positivity**. For $f_*=\mathbf1_{\{r=0\}}$ the expansion has coefficient $1/9$ on every character of $V$, including the constant. Besides the six coordinate terms there are two conjugate characters $\mathbf e(\pm(r_1-r_2))$. At each site their changes come from differences of $\pm 2c_j(2b_j-1)z_j$ by expanding the two polynomials. For any nonempty square overwritten from zero to one the $z_j$ average kills these characters, since each active $z_j$ has nonzero coefficient. The same holds with an inverse move and in pairings on disjoint squares. The six other terms survive the fresh square average with multiplier $1/3$ by the uniform Gram law or directly by the finite label sums. Dropping the killed terms gives $(1+\sum_h(Y_h+\overline Y_h))/9$, equal to $-2/9$ at $(1,1,1)$. The orthogonal projection here differs from a conditional expectation onto a generated algebra.

## HE-05. Regrouping does not remove the defect

For a logical vertex consisting of $p$ sites put one bit on **all** the loops and internal unordered edges of that block. For distinct blocks put one bit throughout the cross edges. On slot frequencies the logical label is the sum of the microscopic labels. Bilinearity gives the cross multiplier of the two sums. The internal multiplier is the refinement of the sum because
\[
       \sum_j Q_h(a_j)+\sum_{j<k}B(a_j,a_k)=Q_h\Big(\sum_j a_j\Big).
\]
Consequently the logical additive extension with those multipliers is exactly the simultaneous microscopic extension with the constant prescribed value, even when it is outside the binary alphabet. Grouped labels still have independent uniform squared weights. This follows also by orthogonal projection and summing the squared weights over all decompositions of each label.

For the edit from zero to $2$ on the whole block write $S=\sum_j x_j$. Every $z_j$ in the block changes by $2S$ and every affected $w_{j,h}$ by $2(S+\beta_h)$. Equation (1) gives the total defect
\[
              C_p=\sum_{j=1}^p c_j\in R.
\]
The characteristic mean is $(-1/2)^p$. By symmetry
\[
         \Pr(C_p=1)=\frac{1-(-1/2)^p}{3},
   \qquad \Pr(r'=(2,1,1))=\frac{1-(-1/2)^p}{27}.
\]
In particular no subsequence of larger and larger blocks removes this negative event. With all $c_j=1$ instead, multiples of three would remove the obstruction, which explains the use of the signs. Grouping *adaptively* subject to $\sum c_j=0$ is different. Here that condition neutralizes the defect on that group for every constant diagonal symbol, with no restriction on the $x_j$.

## HE-06. Deterministic finite arrays approaching the model

The system can be used as an asymptotic fixed-size square chart of genuine bounded deterministic functions of bits. This observation ensures the failure is not just an artifact of an auxiliary random variable unconnected with arrays. It is enough to give one sequence tending to infinity. Use $n$ active sites and reserve disjoint sets of $s$ vertices twice, where $s=\lfloor\sqrt n\rfloor$, ignoring interactions not specified below. On active sites use the uniform symmetric bits, or in the ordered-bit case take the diagonal and one orientation of each unordered pair, according to a fixed order. Write $X$ for this symmetric matrix. Use the same convention for the edges to the reserves. Give active sites deterministic $(x_j,c_j)$ with the six possible pairs in nearly equal proportions.

For each active $j$ let $u_j$ be the sum in $R$ of its bits to the first reserve. On the loops of the second reserve take sums in two disjoint near-equal halves for the first two coordinates of $r^0$, setting the third by the zero sum. Define
\[
     z_j=u_j+\sum_{l=1}^n X_{jl}x_l,\qquad b_j=X_{jj},
       \qquad
     r_h=r_h^0+\sum_{j=1}^n P_{j,h}(z_j+\beta_h b_j).
\]
Evaluate (3). No choice of a random function is involved.

A prescribed chart on $m$ uniformly sampled distinct positions, with $m$ fixed first, hits a reserve with probability at most $2ms/(n+2s)$. Otherwise the chart labels tend to the independent uniform six-element law by sampling without replacement. A sum of $t$ independent fair bits modulo three differs from uniform in total variation by at most $2^{-t}$, by the two nontrivial Fourier coefficients of modulus $2^{-t}$. Thus the joint law of the $u_j$ and $r^0$ differs from the independent uniform one by at most $n2^{-s}+2\cdot 2^{-\lfloor s/2\rfloor}$ using a telescoping product estimate. This tends to zero. In that uniform law the displayed transformations translate independent $u_j$ and then $r^0$, producing exactly independent $z_j$ and $r$ as in HE-02 by (1). On forcing any binary subchart every subsequent update is exactly (2). This compares the **whole** joint chart, not merely pairs of its entries. Taking limits for fixed sizes and then factorial regroupings preserves HE-05.

## HE-07. Interpretation and exact controls

The failure arises despite independent uniform labels inside every single slot. In the three-slot calculation the subgroup
\[
         T=\{((0,y_1),(0,y_2),(0,y_3)):\sum y_i=0\}\le L
\]
satisfies $|T|^2=81>27=\prod_i|\pi_i T|$. Thus this example does not challenge arguments assuming that last inequality in the other direction for every subgroup. In each individual slot the subgroup of star parameters $(0,v)$ acts by a single character at each point, determined by $x$. In particular no diffuseness condition on all cyclic projections could be inferred from the uniform individual squared weights.

See [control source](obstruction.py) and [output](obstruction.txt). From this directory run `python3 obstruction.py | diff -u obstruction.txt -`. The program works with exact residues and integer coefficients in the basis $1,\omega$ for $\omega^2+\omega+1=0$. It checks the binary equations and the additive failure on the one-site case, the indicator expansion on the nine root points, the probability calculation under grouping, and the signed Fourier weights of the joint residual character. These are diagnostics, not assumptions in the proof.
