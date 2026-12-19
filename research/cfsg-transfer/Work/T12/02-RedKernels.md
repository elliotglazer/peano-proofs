# Removing the odd-kernel assumption on a square line, I

## 1. Local data

Throughout §§1–6 let $G$ be finite nonabelian simple. Assume the
quotient hypothesis of [LineRoots §1](../../HighRank/standard/LineRoots.md)
(LR). Thus $t$ is an involution, $H_t=C_G(t)$, $B_t=O_{2'}(H_t)$,
$X_t=H_t/B_t$ and
$$
  L_t\lhd X_t,\qquad L_t\cong\operatorname{PSL}_2(q),\quad
  q\ge5\text{ odd},\quad Q_t=C_{X_t}(L_t),\quad
      r_2(Q_t)=1,\qquad |Q_t|_2\ge4 .
$$
There is no actual-lift assumption. Use LR and
[LineSylow](../../HighRank/standard/LineSylow.md) (LS) through §6.
For clarity their outputs needed here are the following.

* $q=r^2$, $\delta\in\{1,-1\}$ with $r\equiv\delta\bmod4$,
  $m=(r-\delta)_2\ge4$, $k=(r-\delta)/m$ odd. The group $Q_t$
  is cyclic of order $m$. The action on $L_t$ is by inner and field
  automorphisms, with field image of two-part two. Transport the data to
  the red involutions $t^G$. The subgroup $L_t$ is intrinsic since its
  centralizer and the outer action are soluble and $L_t$ is perfect.
* Distinct commuting red involutions $a,b$ have nonred product exactly
  when $b$ projects into $L_a$, equivalently $a$ projects into $L_b$.
  These pairs are conjugate as ordered pairs. All involutions above
  involutions in $L_a$ are red. In a red pair with red product each
  induces a field involution on the other's line, by LR §§2–3,5–6
  and LS §1. More explicitly an inner involutory action would put
  the representative in $L_a\times Q_a$, hence over $L_a$ or its
  translate by $a$. The second translate is nonred, and the first
  gives nonred product.
* For a red pair $t,d$ with $z=td$ nonred there is a Sylow two-group
  $S=(A_t\times A_d)\rtimes\langle\rho\rangle$ with
  $A_t,A_d$ dihedral of order $2m$, centers $\langle d\rangle$,
  $\langle t\rangle$, and $\rho$ interchanging the factors.
  The image of $A_t$ lies inside $L_t$, and likewise at $d$.
  Choose matched reflections $x\in A_t$, $y\in A_d$ as in LS §3.
  Then
  $$
        V=\langle d,x\rangle\times\langle t,y\rangle
  $$
  is elementary of order sixteen. Its five nonred points have just
  their total sum zero as a relation. The ten red points are their
  pair sums, and the normalizer induces the full $S_5$. Identify $V$
  with the even subsets on these five symbols, taking each nonred
  point to the complement of its label. We speak of the red points
  as edges. Distinct edges *meet* if they have a common symbol.
  Meeting edges sum to a red point. Disjoint ones sum to a nonred point.

The target of this note is an odd subgroup $U$ normalized by all
$H_a$ at the ten edges, with $C_U(a)\lhd H_a$ contained in $B_a$
and $B_a/C_U(a)$ cyclic of order dividing $k$. The next note will show
$U=1$. The proof uses the actual odd subgroups throughout, without
assuming that the odd core at $z$ is trivial or central.

## 2. Meeting edges and the image at a disjoint edge

For meeting edges $a,c$ we have
$$
                    C_{B_a}(c)=C_{B_c}(a).                    \tag{1}
$$
Indeed $C_G(a,c)$ maps onto $C_{X_a}(c)$ with kernel $C_{B_a}(c)$,
by taking fixed representatives in odd fibers. The latter quotient
centralizer has no normal odd subgroup. Its action on $L_a$ has kernel
inside $Q_a$, a two-group. In coordinates making $c$ a field change
the image contains the whole $\operatorname{PGL}_2(r)$, namely the
fixed group in $L_a$, and lies in the product of this group with field
changes in the sense of a semidirect product. To see the containment,
a semilinear representative commuting with the coordinate $r$-power
map has matrix fixed up to scalar, hence a subfield matrix after
division by a nonzero entry. The subgroup on the small field is
normal, and has no normal odd subgroup by its simple derived subgroup
with trivial centralizer for $r\ge5$, or by
$\operatorname{PGL}_2(3)=S_4$ at three (faithful action on four points
and order 24). An odd normal subgroup would centralize the small-field
group. A projective semilinear element centralizing all its translations
and opposite translations fixes $0,\infty$ and all small-field
parameters. Thus it is the identity or the quadratic field change.
This proves the odd-core claim in all cases. Interchange $a,c$ to get (1).

Fix disjoint edges $a,b$ and put $P_b=C_{B_a}(b)$.
Let $\Gamma_b$ be its image in $X_b$. For any edge $c$ meeting both,
$$
                             C_{\Gamma_b}(c)=1.               \tag{2}
$$
An element fixed by $c$ lifts to a $c$-fixed representative in $P_b$.
By (1) it is in $B_c$ and then in $B_b$. By (2), $c$ inverts
$\Gamma_b$, since the displacement map on this odd group is injective,
hence onto, and each displacement is inverted. In particular the image
is abelian. Its field projection is trivial, since conjugation preserves
that projection in the abelian field group and also inverts it,
whereas its order is odd. Thus $\Gamma_b\le L_b$, because the kernel of the
outer action is $L_b\times Q_b$. It lies on the rotation torus
centralizing the involution $a$ there, since the other coset in the
dihedral centralizer has even order elements only.

We now determine the sign and order. By the $S_5$ action we may use
$a=t,b=d$ and the chosen $x,y$. At $d$ the element $x$ acts on
the large split torus of $t$ by the power $\delta r$, and $y$
by inversion. Indeed in the coordinates of LR (8)–(10) and LS §2
a reflection from the opposite dihedral group acts by the quadratic
field change, with inversion for $\delta=-1$ and possibly a half-turn.
The image of $y$ is a reflection in the linear dihedral group.
The edge $xy$ meets both $t$ and $d$, since $xy,txy,dxy$ are red
by LS §3. Thus $xy$ acts as $-\delta r$ and inverts $\Gamma_b$ by (2).
It follows that
$$
               \Gamma_b\text{ is cyclic of order dividing }k.   \tag{3}
$$
Indeed its order is odd and divides $r-\delta$. In particular $x$
centralizes it and $y$ inverts it.

For any edge $a$ let $D_a$ be the four formed by the triangle of
the remaining three symbols. Its nonzero points are the three edges
disjoint from $a$. For $a=t$ it is $\langle d,x\rangle$, since
$t$ times each of $d,x,dx$ is nonred. Thus $D_a$ acts trivially on
$\Gamma_b$ for each $b\in D_a^\#$, and the subgroup
$\langle a\rangle D_a$ of index two in $V$ acts trivially. Every
edge meeting $a$ acts by inversion. Notice that an assertion that
$B_a$ itself acts trivially at a disjoint edge would discard the
cyclic group in (3).

## 3. A kernel at each edge

The maps from the three fixed groups $P_b$ into $X_b$ have respective
kernels $K_b=B_a\cap B_b$. Their restrictions to
$J=C_{B_a}(D_a)$ have the same kernel. Indeed distinct edges in
$D_a^\#$ meet one another, so apply (1). The quotients are cyclic,
of orders dividing $k$, and $D_a$ acts trivially by §2. Each quotient
is covered by $J$ by fixed lifting.

Use [FixedCharacters §1](../../HighRank/lifting/FixedCharacters.md),
formula (2), for the four $D_a$ on the soluble odd group $B_a$.
The common quotient is $J/(J\cap K_b)$ with the identifications
just given. Its extension gives a normal subgroup $Y_a$ of $B_a$
with
$$
 \begin{split}
 B_a/Y_a&\cong\Gamma_b,\\
 Y_a&=K_b[B_a,b],\qquad C_{Y_a}(b)=K_b
                       \quad(b\in D_a^\#).
 \end{split}                                                  \tag{4}
$$
The formula gives $V$-invariance, and the action of $V$ on $B_a/Y_a$
is read on $P_b/K_b$ because $P_b$ covers it. Thus an edge meeting
$a$ inverts this odd quotient. For meeting $a,c$ we have
$C_{B_a}(c)\le Y_a$, so (1) applies to the $Y$'s as well. For
disjoint edges use (4) in both directions. We obtain
$$
                   C_{Y_a}(b)=C_{Y_b}(a)
                   \quad(a,b\text{ distinct edges}).           \tag{5}
$$

## 4. Normality at each edge

We prove $Y_a\lhd H_a$. This is immediate for $k=1$, including $r=3$.
Otherwise $q\ge25$. By (4), $N_{H_a}(Y_a)$ contains $B_a$ and
$C_G(a,b)$ for each $b\in D_a^\#$. Their images in $X_a$ include the
full inner centralizers $C_{L_a}(b)$. The following elementary argument
shows that these generate $L_a$.

Consider distinct commuting involutions of $\operatorname{PSL}_2(q)$
for an odd square $q\ge25$. The first is diagonal in suitable projective
coordinates and the second swaps $0,\infty$, hence has eigenlines
$u,-u$ for some $u\ne0$ since all involutions split. The two inner
centralizers contain the respective tori of square multipliers. Write
$I$ for the generated group. If two translates of the pair $0,\infty$
meet in one point, the corresponding tori generate every translation
about a common point at infinity. Indeed reciprocal square multipliers
different from one about two distinct finite centers give a nonzero
translation, whose square multiples span the additive group by the
difference-of-two-squares identity. Since $I$ has no common fixed
point it contains another full root group at another point. These two
generate the special linear group modulo scalars by row elimination.

Otherwise distinct translates are disjoint. Choose a square $s$ of
order greater than four and act by the element of the second torus
with multiplier $s$. The images of $0,\infty$ are
$$
              u\,\frac{s-1}{s+1},\qquad u\,\frac{s+1}{s-1}
$$
in one ordering, by diagonalizing on $u,-u$. Their ratio is a square,
so a member of the first torus sends the first image to the second.
It must permute the pair by disjointness of translates. Therefore
the ratio is $-1$, giving $s^2=-1$, impossible. This proves generation.

The centralizer of a single $b$ in $X_a$ also covers $X_a/L_a$
since $L_a$ has one involution class. All these centralizers are
images of the indicated actual centralizers by odd fixed lifting.
Thus $N_{H_a}(Y_a)=H_a$. Every involution projecting into $L_a$
is $H_a$-conjugate to $b$ by odd lifting. Consequently the formula
$Y_a=(B_a\cap B_b)[B_a,b]$ works for every such $b$. It is
independent of the chosen sixteen and transported by conjugation.

## 5. Generation by two subfield groups

For use at meeting edges we record an elementary maximality
calculation. The subgroup $\operatorname{PGL}_2(r)$ on the subfield
is maximal in $\operatorname{PSL}_2(r^2)$ for each odd $r\ge3$.
It lies there since subfield determinants are squares. It is the full
stabilizer of the small projective line, by the images of a triple
of distinct rational points. It is transitive on the complement.
Indeed a projectivity over the small field fixing a nonrational point
must also fix its conjugate. The point stabilizer has order $r+1$,
as seen by representing the two conjugate eigenvalues by
$\alpha,\alpha^r$ for $\alpha\in\mathbf F_{r^2}^\times$, modulo
the $r-1$ small scalars. Thus the orbit has size $r(r-1)$.

Any strict overgroup $I$ inside the large simple group is consequently
transitive on the full line. Its stabilizer of infinity contains all
small affine maps. If it has an extra translation, conjugating by all
small multipliers and adding gives all translations. An extra multiplier
also gives an extra translation by conjugating a small translation.
An affine map with small multiplier and extra shift gives an extra
translation by multiplying off the multiplier. With all translations
we obtain the whole group as in §4. Otherwise the stabilizer has
order $r(r-1)$, so $|I|=(r^2+1)r(r-1)$ would be divisible by
$(r+1)r(r-1)$, impossible since $r+1>2$. This proves maximality.

For any fixed edge $a$ there are meeting neighbors $c,e$ with $ce$
an edge of $D_a$. For instance at $a=12$ use $c=13,e=14$.
Then $C_{L_a}(c)$ and $C_{L_a}(e)$ are distinct copies of
$\operatorname{PGL}_2(r)$. Otherwise their common group would centralize
the inner involution $ce$ and lie in a dihedral group, impossible.
Indeed the small group has a nonabelian simple derived group for
$r\ge5$. At three it is $S_4$, whose derived subgroup is also
nonabelian. Thus by maximality these two
fixed groups generate $L_a$.

## 6. Completion and its normalizer

Apply [the sparse completion theorem](01-SparseSignalizer.md) on $V$
to (5). It gives an odd group
$$
                   U=\langle Y_a:a\text{ an edge}\rangle,
                       \qquad C_U(a)=Y_a.
$$
Put $N=N_G(U)$. We have $N_G(V)\le N$ by transport, and
$C_G(F)\le N$ for each all-red four $F$ of $V$, by generation on
that four and normality in the three individual centralizers.

For a fixed edge $a$, $N$ contains $B_a$. Indeed $Y_a\le U$
and the quotient $B_a/Y_a$ is fixed under $D_a$ by (4).
Every coset has a representative in $C_{B_a}(D_a)\le N$.
For each edge $c$ meeting $a$, $C_G(a,c)\le N$ by the all-red
triangle just used. By §5 these centralizers supply $L_a$ in $X_a$.

Finally $C_{H_a}(D_a)$ maps onto $C_{X_a}(D_a)$ by odd fixed
lifting. This covers $Q_a$ and every required field coordinate.
To see the latter claim, the inner fours have at most two classes
under $L_a$. Given two of them align one involution by $L_a$.
The remaining involutions are reflections in the dihedral
centralizer with at most two reflection classes. The odd field
subgroup therefore preserves each class of fours, and the involutory
field class does too since it is represented by a reflection of the
opposite dihedral group centralizing $D_a$ in the Sylow description
(for general $a$ transport by $N_G(V)$). These classes generate the
field image, of two-part two. Once an action preserves a four up
to inner conjugacy, correct it to fix that four pointwise by the
full $S_3$ induced by its inner normalizer (LS §4).
There is no determinant sign by LS §1 and §5. Consequently
$$
                         H_a\le N\qquad(a\text{ red in }V).    \tag{6}
$$

All operations use subgroups of the initial table or fixed groups
on fields of size $q\le |G|$, since $L_t$ is a section.
The two new generation calculations have explicit finite arithmetic
proofs. The induction for the fixed-character extension is on odd
subgroups and quotients of order at most $|G|$, with targets of size
at most $|G|$ and maps bounded by $|G|^{|G|}$. The completion bounds
are in §6 of the preceding note. In particular there is no use of a
general classification result on the subgroup $N$.
