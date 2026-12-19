# A nontrivial action on every marked neighbor

## Y1. Odd elements in perfect groups

Let $X$ be any finite perfect group and let $p$ be an odd prime dividing its order. Then $X$ has an element of order $p$ outside its center. We give the details since a noncentral image of an order-$p$ lift cannot be inferred just from an order formula for a central quotient.

Suppose every element of order $p$ is central in $X$. For each $p$-subgroup $U\le X$,
$$
                           N_X(U)/C_X(U)\text{ is a }p\text{-group}. \tag{51}
$$
Otherwise there is a nonidentity automorphism $\alpha$ in this quotient of prime order different from $p$. Choose a least-order $\alpha$-invariant subgroup $D\le U$ on which $\alpha$ acts nontrivially. We have $[D,\alpha]=D$. Indeed the displacement subgroup is invariant, so if proper it is fixed pointwise. Then $\alpha^i(d)=d(d^{-1}\alpha(d))^i$ for positive $i$, contradicting the order of $\alpha$ for some $d$.

The proper characteristic subgroup $\Phi=D^p[D,D]$ of $D$ is fixed pointwise. Properness follows by taking a maximal subgroup, normal of index $p$ by normalizer growth. For $d\in D$, its conjugation and that of $\alpha(d)$ agree on $\Phi$ by pointwise fixation. Thus $[D,\alpha]$ centralizes $\Phi$ and $\Phi\le Z(D)$. All commutators have order dividing $p$, since $[u,v]^p=[u^p,v]=1$. The $p$th power map is a homomorphism on $D$, since the commutator correction has exponent $\binom p2$ and $p$ is odd. Every displacement therefore has order dividing $p$ and is fixed by $\alpha$ by the initial assumption. This contradicts $[D,\alpha]=D$ and proves (51).

Here is the needed fusion argument. Fix $P\in\operatorname{Syl}_p(X)$. If $gUg^{-1}\le P$ for $U\le P$, some member of $P$ has the same conjugation on $U$ as $g$. Prove this by downward induction on $|U|$. For $U=P$, (51) says the image of $N_X(P)$ already comes from $P$. In general choose a conjugate $W$ of $U$ in $P$ maximizing $|N_P(W)|$. Then $N_P(W)$ is Sylow in $N_X(W)$. A Sylow subgroup of this normalizer containing $N_P(W)$ can be conjugated into $P$ and would otherwise increase that maximum. Thus the image of $N_X(W)$ on $W$ comes from $N_P(W)$ by (51).

For a map $h:U\to W$ by conjugation in $X$, correct $h$ at the target by a conjugation in $N_X(W)$ so that the conjugating element sends $N_P(U)$ into $N_P(W)$. This uses Sylow conjugacy inside $N_X(W)$. The corrected map agrees on $U$ with a conjugation in $P$ by induction, since $N_P(U)>U$ when $U<P$. Undo the correction on $W$ using $N_P(W)$. Composing two such maps through $W$ treats arbitrary targets and proves the assertion.

Finally use transfer to $P/(P^p[P,P])$. For representatives $t$ of the right cosets $Pt$ take the product of the images of $tg(t')^{-1}$, where $Pt'=Ptg$. This defines a homomorphism on $X$ by coset permutation. For $g\in P$ a cycle of length $j$ contributes the image of $tg^j t^{-1}$, equal to the image of $g^j$ by the fusion assertion applied to the subgroup it generates. The map restricted to $P$ is therefore the power $[X:P]$ followed by projection, nontrivial by maximal subgroups and $p\nmid[X:P]$. This contradicts perfection.

## Y2. A degree calculation

Let $K=\mathrm{SL}_k(q)$ with $k\ge3$, $q=2^f$, and let it act nontrivially on an $m$-dimensional space over any finite field of odd characteristic. Then
$$
                    m\ge q^{k-1}-1 .
$$
In fact the kernel of the action is central by A2. On the elementary first-row shear subgroup restrict to simultaneous sign eigenspaces, obtained by successively splitting at its commuting involutions. The special linear group on the other positions is transitive on the nontrivial characters. To see this, fix any nonzero binary linear functional $\eta$ of the field of size $q$. The characters on a row $v$ are exactly $(-1)^{\eta(vw)}$ for columns $w$, by injectivity and counting. Any nonzero column can be taken to any other by a determinant-one matrix since $k-1\ge2$. At least one nontrivial character occurs by faithfulness on these shears. All then occur, giving the bound.

If the representation is by permutation matrices, a given nonidentity first-row transvection $t$ has at least $q^{k-1}/2$ two-cycles. Indeed it acts by $-1$ on at least this many dimensions by the character count, while each two-cycle contributes exactly one such dimension. For permutation applications one can always take the field of three elements.

## Y3. The action

Use the hypotheses of [I1](LinearInput.md) through $e_p(G)=n$, without **either** neighbor test. Write $k=n-1$, $E$ for one of its coordinate planes, and $K=\mathrm{SL}_k(q)$ for the common block. Let $(y,J)$ be any neighbor there, and set $S=J/Z(J)$. Then
$$
 \begin{split}
 &K\le N_G(J),\qquad [K,J]\ne1,\\
 &\text{either }K\le J,\quad K\triangleleft C_J(x),
       \qquad\text{or } \operatorname{Out}(S)
              \text{ contains a nontrivial image of }K .          \tag{52}
 \end{split}
$$
The induced action on $S$ has kernel in $Z(K)$.

Indeed the marked $J$ is perfect with nonabelian simple central quotient, and is subnormal in $C_G(y)$. The neighbor test $[J,x]\not\le O_{p'}(J)$ implies $p\mid |J|$. Thus Y1 supplies a noncentral order-$p$ element in each of its conjugates. If $K$ moves $J$, consider its permutation action on this orbit of components of $C_G(y)$. By Y2 a fixed nonidentity first-row transvection $t$ has at least $q^{k-1}/2$ two-cycles. For each two-cycle pick a noncentral order-$p$ element $z$ in its first component and form $z(tzt^{-1})$. The factors commute by F7, and $t$ centralizes their product. The products over different two-cycles are independent by projection modulo the component centers, so the $2$-local $C_G(t)$ has elementary rank at least $q^{k-1}/2>k+1$. This contradiction proves the normalization, without any parity assumption on $J$.

The proof of [R3](LinearLabels.md) that the $p$-layer of $C_G(y)$ normalizes $J$ uses only subnormality, the $p$-component conditions and perfection. Thus if $K$ centralized $J$, every conjugate of $K$ under this $p$-layer would centralize $J$, contrary to the neighbor inclusion of $J$ in the group they generate. An automorphism trivial on $S$ is trivial on $J$ by perfection. The nontrivial action of $K$ therefore has kernel in its center. If the action is inner then [R2](LinearLabels.md) gives $K\le J$ and normality in $C_J(x)$ since $K\triangleleft C_G(E)$. This proves (52).

## Y4. Bounds

All minimal subgroup choices and normalizer, Sylow and transfer tests use masks and tuples on at most $|G|$ entries, or the analogous bounds with $|X|$ for Y1. The induction for fusion concerns the finite list of restrictions of conjugations to subsets in a single table. The eigenspace tests are over the given finite field on at most $m$ coordinates. In Y3 the orbit has at most $|K|$ members. The order of the chart field and the dimensions of the matrices have the bounds of I7. This gives the uniform $I\Sigma_1$ version of all three assertions.
