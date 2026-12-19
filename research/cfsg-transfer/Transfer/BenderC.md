# Completing the dihedral comparison, working paper

**18 December 2026.** This companion to [Characters §§9–10](Characters.md)
records a direct paper proof for the remaining branch of
[Theorem C](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L8302-L8316).
The argument uses the principal equations of
[Dihedral columns §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralColumns.md) and the
support pattern of [Dihedral linear §4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralLinear.md).
The parity argument below supplies the trace selection directly.
This is a working manuscript pending a full second review.

Use precisely the hypotheses and notation of CT-BG1. Take
$L=|S_0|\ge4$, $S_0=\langle r\rangle$, $r=t_1t_2$,
$s=t_1$, $t=r^{L/2}$, $R=[G:H]$. Suppose
$$
 U=A\times (K\rtimes B),\qquad
 A=B_1\cap K_2,\quad B'\ne B,\quad (|K|,R)=1,
$$
and if $A\ne1$ then $BK$ is Frobenius with nontrivial kernel $K$.
These are the product, intersection, commutation, coprimality
and conditional Frobenius clauses of the source by CT-BG1.
Write $a=|A|$, $m=|K|$. The involution $s$ fixes $A$ and $B$
and inverts $K$. The element $r$ inverts $A$ and centralizes
$BK$. Assume $G$ simple, so it is perfect and each nonprincipal
irreducible is faithful.

## 1. Orthogonal families and trace selection

Put $D=US_0$. For $\gamma=\alpha\delta\in\operatorname{Irr}U$,
where $\alpha$ is linear on $A$ and $\delta$ irreducible on $BK$,
its inertia in $D$ is $UZ$ with $Z=S_0$ when $\alpha=1$
and $Z=\langle r^2\rangle$ otherwise. Indeed $A$ has odd order.
Let $l=|Z|\ge2$. Extend $\gamma$ across $Z$ acting trivially
and twist by the $l$ linear characters $\lambda_j$ of $Z$,
indexed by powers of a generator modulo $l$. Inducing to $D$
gives all the distinct irreducibles $\omega_j$ over $\gamma$
by CT-04. For $j\ne0$ put
$$
 Y_j^\gamma=\operatorname{Ind}_D^G(\omega_j-\omega_0),
 \qquad
 q_\gamma(\chi)=[v\mapsto\chi(tv),\gamma]_U .
$$
Write $y_j^\gamma(\chi)$ for the ordinary coefficient of $\chi$
in $Y_j^\gamma$. All these columns are integral by CT-03.
By reciprocity and $t$ acting by $(-1)^j$ in $\omega_j$,
$$
 q_\gamma=\sum_{j\ne0}(-1)^j y_j^\gamma,\qquad
 \chi(t)=\sum_{\gamma\in\operatorname{Irr}U}
                        \gamma(1)q_\gamma(\chi).
 \tag{1}
$$
Every element of $D\setminus U$ has involution part $t$
since the projection to $S_0$ preserves its 2-part order and
$Ut$ contains just this involution. Thus transporters between
these elements lie in $H$. The differences vanish on $U$.
Restriction of the induction on $D$ is the sum of the
difference and its $s$-conjugate there. Indeed induction
stays zero on $U$, which has odd order. Consequently families
for distinct $S$-orbits on $\gamma$ are orthogonal. Within
a family the Gram entry at $i,j\ne0$ is
$$
 1+[i=j]+[\delta^s=\delta](1+[i=-j]).
 \tag{2}
$$
Here $s$ fixes $\alpha$, inverts the rotation and acts on $\delta$
as indicated. The column $q_\gamma$ is constant on its $S$-orbit.

If $\delta^s\ne\delta$, the columns have two opposite unit
entries, by norm two and degree zero. Pairwise they meet in
one entry with matching sign. They have a common entry.
Indeed two-element sets pairwise meeting once form a star
or a triangle, and a triangle is impossible since the signs
at its vertices would alternate. The single column for $l=2$
works as well. Thus $q_\gamma$ takes just the values $\pm1$
on the union of their supports by (1) and is zero elsewhere.

If $\delta^s=\delta$, then $Y_j^\gamma=Y_{-j}^\gamma$.
Take one per inverse pair. The order-two label $j=l/2$
gives a column $Y_*^\gamma$ with four unit entries, since a
single coefficient of magnitude two would contradict degree
zero. The remaining columns are triples of signed units.
Each triple meets $Y_*^\gamma$ in precisely two equal signed
entries by (2) and parity of the intersection size. Also
$q_\gamma\equiv y_*^\gamma\bmod 2$ by (1).

Take any $S$-invariant linear $\theta$ on $U$ constant on
intersections with $U$ of $G$-classes. For any row $\chi$ in
$Y_*^\theta$, all $q_\gamma(\chi)$ with $\gamma\ne\theta$
are even. To see this extend the coefficients of
$|U|^{-1}\sum_{v\in U}\overline{\theta(v)}v$ to those whole
$G$-classes and put zero elsewhere, obtaining central $z$.
Then $v\mapsto\chi(tv z)$ is proportional to $v\mapsto\chi(tv)$.
Modulo two, conjugating indices by $t$ cancels all terms
off $C_G(t)$. The remaining odd-order indices are exactly $U$.
Hence by CT-02 the first function is congruent to
$q_\theta(\chi)\theta$. Taking coefficients on $U$ preserves
congruence as $|U|$ is odd. The determinant at $\theta,\gamma$
would be odd if $q_\gamma(\chi)$ were odd, since $q_\theta(\chi)$
is odd. This contradicts proportionality, by CT-06.

In fact every such $q_\gamma$ vanishes there. This is immediate
for the two-entry families. In each fixed family the quadruple
has disjoint support from $Y_*^\theta$ by parity, and each
triple has just one position outside that quadruple. Orthogonality
with $Y_*^\theta$ precludes meeting it in that one position.
This proves the vanishing. Each triple of the $\theta$ family
also has only one position outside $Y_*^\theta$, and is orthogonal
to every $q_\gamma$ with $\gamma\ne\theta$. Hence on the entire
support of the $\theta$ family
$$
                          \chi(t)=q_\theta(\chi).
 \tag{3}
$$

## 2. Supports and class products

For this $\theta$ one has $Z=S_0$. Suppress the superscript
$\theta$. Put $k=Lm(1+a)/2$, $w=Lm(1-a)/2$.
At $r^jv\in D\setminus U$ the value of $Y_i$ is
$\theta(v)(\lambda_i(r^j)+\bar\lambda_i(r^j)-2)$.
Put $Z_1=2k^2/R$, $Z_0=2(k^2-w^2)/R$. Then
$$
 \sum_\chi y_i(\chi)\frac{\chi(t)^2}{\chi(1)}
  =\begin{cases}-Z_1&i\ne *,\\-Z_0&i=*.\end{cases}
 \tag{4}
$$
In fact, as in CT-BG4, trace the square of the sum of involutions
and divide by $R^2$. A product with involution part $t$ is
inverted by both factors so they lie in $H$. For its image
$r^j\ne1$ both images must be reflections. A reflection of
the class of $s$ has $m$ involution lifts, and the other class
has $am$, by the inverted sets in $U$. For each first reflection
the second is determined in $S$ and of the same type exactly
when $j$ is even. Thus the count is $(k^2+(-1)^jw^2)/L$.
The extension of $\theta$ trivial on $S$ kills each involution
by odd image order. All $R$ choices of the involution part give
equal totals. Summing the geometric series over $j$, including
the zero term at $j=0$, gives (4).

The triples all meet the quadruple in the same pair. Here is
the check. If two use different pairs, the pairs must meet once
and their third positions outside the quadruple must agree with
the same sign, by (2). Every triple then has this same outside
position, with distinct, pairwise intersecting pairs inside.
There are at most three such pairs on four vertices, so
$L/2-1=3$ and $L=8$. They are the edges of a star or a triangle.
The signed degrees of the three leaves or the three triangle
vertices agree since every triple has degree zero. The values
$(-1)^i$ for the three labels are $-1,1,-1$. At the leaves
or triangle vertices (1) and (3) therefore give squares
$1,1,9$ in some order. Subtracting two of the ordinary
identities (4) comparing vertices of different squares is
impossible. For $L=4$ there was just one triple.

Consequently on the shared pair, in the shared signs, the values
at $t$ are both $-1$ by (1) and (3), since
$1+2\sum_i(-1)^i=-1$ over the ordinary representatives.
On the other two signed rows of $Y_*$ the values are $1$,
and on the private row of each ordinary triple the square is 4.
Each signed degree is congruent modulo four to its signed value
at $t$ by restriction to a four-group, since all involutions are
conjugate.

## 3. Eliminating a nontrivial direct factor

Take $\theta=1$. The principal coefficient is $-1$ throughout.
Write the signed degrees on the common pair as $-1,x$, those
on the other two rows of $Y_*$ as $c,d$, and the ordinary
private signed degree as $b_0$. Degree zero gives
$b_0=1-x=c+d$. Equations (4) give
$$
 Z_1=1-\frac1x-\frac4{1-x}
      =\frac{(x+1)^2}{x(x-1)},\qquad
 Z_0=1-\frac1x-\frac1c-\frac1d
      =\frac{4a}{(a+1)^2}Z_1 .
 \tag{5}
$$
In particular $x\ne-1$. Put $E=(x+1)/2$, a nonzero even
integer. Then
$$
 R=(k/E)^2(2E-1)(E-1),\qquad
 Z_1=\frac{2E^2}{(2E-1)(E-1)}.
$$
Hence $E\mid k$ by coprimality, $k/E$ is odd since $R$ is
odd, and $m\mid E$ since $(m,R)=1$ and $m\mid k$.

Suppose $a>1$. Then $m\ge3$ by the Frobenius assumption.
As $4\mid k$ one has $|E|\ge4m\ge12$. It follows
$Z_1\le288/253$ by dividing by $E^2$ and using $1/E\le1/12$.
Every positive $c,d$ is at least 5 since it is $1\bmod4$
and nonprincipal. If both are positive, one is at least 11
by $c+d=2-2E$. Hence
$$
 Z_0\ge 1-1/23-1/5-1/11>(5/9)(288/253).
$$
For $a\ge5$ this contradicts (5). Thus $a=3$ and $8\mid k$,
giving $|E|\ge24$. Substitution into (5) yields
$$
 cd=\frac{-4(E-1)^2(2E-1)}{E^2-8E+4}.
$$
The denominator $J=E^2-8E+4$ is coprime to $2E-1$ since
$4J=(2E-1)(2E-15)+1$, and $(J,E-1)\mid3$.
Therefore $J\mid36$, whereas $J\ge388$. This excludes $a>1$.

## 4. The final linear character

Now $a=1$, $k=Lm$, and $Z_0=Z_1\ge32/45$ from $|E|\ge4$.
The centralizer in $S$ of $U$ contains $S_0$. Every fusion
between members of $U$ is controlled by $H$. Indeed in the
target centralizer both $S_0$ and its transported image
have order $L$. In a common Sylow 2-subgroup of $G$ there
is only one cyclic subgroup of order $L\ge4$. Sylow conjugacy
inside the target centralizer therefore adjusts the transporter
to normalize $S_0$, hence to centralize $t$. Choose a
nonprincipal linear character of $B$ by $B'\ne B$ and inflate
it through $U/K$. This $\theta$ is invariant under $H$, so it
satisfies §1 and has no principal row in any of its columns.

Every nonprincipal irreducible has degree at least four here.
Indeed faithfulness and restriction to a four-group with all
involutions conjugate require at least one copy of each
nonprincipal linear character. In degree three the eigenspaces
of $t$ have dimensions 1 and 2 for signs $+,-$. The negative
space is simple on $S$, because every linear character of $S$
kills $t\in S'$. Hence $B=C_U(S)$ acts by scalars on each
space. Every nonidentity member of $B$ has two distinct scalars
by centerlessness and faithfulness, so $N_G(B)$ preserves the
two spaces by their different dimensions and centralizes $t$.
But for any reflection $v$, the odd elements of
$C_G(\langle t,v\rangle)$ are exactly $B$ since $a=1$.
Take a conjugator sending $v$ to $t$. The transported four-group
lies in $H$ and can be moved by $H$ into $S$. Its image is
another such four-group. Thus the adjusted transporter
normalizes $B$ but does not centralize $t$, a contradiction.

For the chosen $\theta$ the four signed degrees of $Y_*$ sum
to zero and are congruent respectively to $-1,-1,1,1\bmod4$.
There are at most three negatives. A negative in the first
pair has magnitude at least 5, one in the second at least 7.
The last equation of (4) therefore gives
$Z_0\le 2/5+1/7<32/45$, impossible.

All operations use CT-01–06, finite Sylow adjustments, elementary
integer arithmetic and finite counts. The $A\ne1$ branch used
only the principal label. The additional fusion condition on
the nonprincipal label has been established only after $A=1$.
No extension of that condition to general $U$ is assumed.
