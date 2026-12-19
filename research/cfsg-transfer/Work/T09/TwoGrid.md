# Mixed centralizers when the inner Sylow group is a four

## J1. Statement

Assume [T12 07 §§1,3](../T12/07-ReciprocalGrid.md), with its
matched fours $E,F$ through $b,f$ satisfying (4). Take $q$ odd,
$n=(q-\eta)_2/2=2$, with $q\equiv\eta\bmod 4$, $\eta=\pm1$.
Thus $q\equiv3,5\bmod8$ and the extension degree is odd. Write
$$
 L=E\times F,\qquad V=\langle b,f\rangle,\quad v=bf,\quad
 H=C_G(v),\quad D=C_H(b),\quad X=H/O(H).
$$
Use $S\in\operatorname{Syl}_2(D)$ through $L$. By 07 (3),
$D/O(D)$ is a two-group and the joint action
$\alpha_b\times\alpha_f$ embeds $S$ in a product of two dihedral
eights. Indeed each projected two-group centralizes the indicated
inner involution and has no field projection. The two full inner
Sylow fours are already present, as $F$ on the first coordinate
and $E$ on the second. Here and below a two-group need not occur
as the full Sylow group of the ambient automorphism group.

**Theorem.** $L\cap\Delta=E^\#\cup F^\#$ and
$$
          C_X(wO(H))\text{ is a two-group}
                         \qquad(w\in L-\langle v\rangle).         \tag{1}
$$
This supplies [T12 09 (1a)](../T12/09-GridCompletion.md) at each
of the nine mixed points. For $q\ge11$ it gives exclusion of
this grid by that result and [LineFour §2](../../HighRank/standard/LineFour.md)
under the ambient hypotheses of [T08 G](../T08/05-Reciprocal.md)
and [H](../T08/06-Pairs.md). The argument for (1) itself does not
require the generation by opposite centralizers.

## J2. Five planes cannot all be matched classes

The two inner-four normalizers give independent three-cycles on
$E^\#,F^\#$. In fact the inner normalizer of $F$ in $M_b$ contains
a three-cycle by [LineSylow §4](../../HighRank/standard/LineSylow.md).
It fixes the image of $E$ pointwise. Lift the action to $L$ by
Sylow conjugacy over $B_b$, and interchange the roles for the
other three-cycle. Thus all nine mixed points are conjugate.

Suppose they belong to $\Delta$. By [T08 (C1)](../T08/04-Singleton.md)
matching partitions $L^\#$ into the nonzero parts of subspaces
$R_i\cap L$ through each $i$. The pure planes $E,F$ are two of
these, by their faithful opposite actions. A mixed class therefore
meets both trivially as a subspace. Its dimension is at most two
by projection to $E$, and at least two because the action of $L$
at one of its members is projective of elementary rank at most two.
The last bound follows from the dihedral involution centralizer.
Consequently the partition consists of five planes, the last
three graphs of isomorphisms $E\to F$.

For each of the five planes $T$ put
$$
               U_T=L\cap K_i \qquad (i\in T^\#).
$$
This is well-defined by (C1), disjoint from $T$ except for the
identity, and equivariant for $N_G(L)$. It is nontrivial. To see
this, the image of $L$ under $\alpha_i$ is a projective four.
It contains a nonidentity inner involution by determinant sign.
This element of $M_i$ is centralized by $L$. In $K_i$ its odd
fibre has a fixed point under $L$, by parity, and the two-part
of that point is an involution above it in $C_{K_i}(L)$. Now
$L$ is the unique Sylow two-subgroup of $C_G(L)$. Indeed every
two-subgroup there through $L$ injects by the joint action into
the two projective centralizers of the inner fours. Each such
centralizer is precisely the four, by the eigenline pair and
a reflection. This gives the required order bound sixteen.
Centrality of $L$ proves uniqueness.

We have $U_E=F,\ U_F=E$. For a graph $T$ of $\lambda:E\to F$,
the simultaneous action $(g,\lambda g\lambda^{-1})$ for a
three-cycle $g$ on $E^\#$ is available. It stabilizes all five
planes, since it stabilizes $E,F,T$ and cannot interchange the
two others. It has no nonzero fixed vector. Its nonzero orbits
are precisely the five triples. Since $1\ne U_T$ has dimension
at most two and is invariant, it too is one of the five planes.

Now the image of $U_T$ in $M_i$ for $i\in T^\#$ is an inner
four. Its inner normalizer gives a three-cycle of $U_T^\#$
fixing $T$ pointwise, lifted as above using $L=T\times U_T$.
This action stabilizes only $T$ and $U_T$ among the five planes,
since every other plane is the graph of an isomorphism between
them. Equivariance forces $U_{U_T}=T$. Thus $T\mapsto U_T$
would be a fixed-point-free involution on five objects. This
proves the first assertion of J1.

## J3. Commuting conjugates

On each projected dihedral eight, the inner four consists of
the half-turn and the two inner reflections, together with one.
The two exterior involutions are reflections as well, each changed
by the half-turn under conjugation by an inner reflection. Index
the coordinates by $b,f$ in that order, so the half-turns are
$f,b$ respectively. Write $s_1\in F-\langle f\rangle$ and
$s_2\in E-\langle b\rangle$ for inner reflections acting on just
one coordinate each. By joint injectivity $L$ is the kernel on
$S$ of the pair of determinant signs.

Take $y\in b^H\cap S$ other than $b,f$. Then $y,yv$ arise by
transport of $b,f$ as in [G2](Grid.md). The first paragraph of
G2 proves all four crossings between the pairs. Thus each
coordinate of $y$ is a reflection, since it is neither trivial
nor the half-turn. If both reflections are inner, $y$ is a mixed
point of $L$, impossible by J2.

The following observation handles a single exterior sign. Suppose
$e\in S$ acts as an exterior reflection on the first coordinate
and trivially on the second. Then $F'=\langle f,e\rangle$ is a
matched four since $e\in R_f$. No point
$$
                z\in E^\#\bigl(F'-\langle f\rangle\bigr)
                                                                  \tag{2}
$$
belongs to $\Delta$. Indeed in $L'=E\times F'$ the two pure
planes are matched classes, disjoint from each other by the
crossing at $b,f$. They are entire classes among the points in
$\Delta$, since the kernel class through a pure point already
contains its plane and meets the opposite plane trivially.
If $z\in\Delta$, its kernel $L'\cap R_z$ must again be a plane
disjoint from both, by rank at most two of its image. As a graph
$E\to F'$ it has a point in $E^\#f$, impossible by J2. This
proves (2), and the same assertion holds on the other coordinate.
In particular $y$ cannot have just one exterior sign, since its
other reflection could be removed by an element of the corresponding
pure plane to give exactly such an $e$.

Both coordinates of $y$ must therefore be exterior. Suppose
$S/L$ has order four. Then $S$ is the full product of the two
dihedral eights. Write $y=de$ for single-coordinate exterior
reflections, $e$ as above and $d\in R_b$. In
$\langle b,d\rangle\times\langle f,e\rangle$ the class of $y$
is again the graph of an isomorphism. It sends $d$ to $e$ and
must send $b$ to either $f$ or $fe$. The first gives $bf\in\Delta$
and the second $bfe\in\Delta$, excluded by J2 and (2). Thus
whenever there is such a $y$, we have
$$
                 S=L\rtimes\langle y\rangle,\qquad
                 b^H\cap S\subseteq\{b,f\}\cup yV .             \tag{3}
$$
Indeed each exterior reflection on one coordinate has only its
half-turn translate as the other exterior reflection there.
Both translates can be made independently by $s_1,s_2$.

## J4. No interchange is conjugate to the marked point

Suppose $g\in b^H$ interchanges $b,f$. Then $b$ interchanges
$g,gv$. At this reverse pair choose a Sylow subgroup of
$C_H(g)$ normalized by $b$, by intersection with a Sylow
subgroup of $C_H(g)\langle b\rangle$ through $b$. Move the
transported grid into this Sylow by conjugation inside $C_H(g)$.
Each component intersection in it is exactly the corresponding
inner four, by [T12 07 §3](../T12/07-ReciprocalGrid.md) and
the order at two. Thus $b$ interchanges these two fours. Take a
member $t$ of the first outside the marked line. Then
$$
          s=t t^b\notin\Delta,\qquad b^t=b s,\qquad s\in D .
$$
Indeed $s$ is a mixed point of that reverse grid by J2, and
commutes with $b$ by commutation of the two factors. Also $s\ne v$
since neither factor is the marked point. Put $s$ in $S$ by
conjugation in $D$. Now $bs\in b^H\cap S$ is distinct from $b,f$.
By J3 both its coordinates are exterior reflections. Conjugation
by $s_2$ multiplies $bs$ by $b$, giving $s\in\Delta$ after all.
This contradiction proves the assertion.

## J5. The nonisolated case

If $b^H\cap S\subseteq\{b,f\}$, J4 and [G5](Grid.md) give that
$X$ itself is a two-group. Indeed every commuting conjugate in
$D$ can be placed in $S$ by $D$. Otherwise take $y$ as in (3)
and put $W=\langle b,f,y\rangle$. We have
$$
                  N_H(W)/C_H(W)=\operatorname{GL}(W)_v .
                                                                  \tag{4}
$$
On the original grid $s_1,s_2$ fix $b,f$ and multiply $y$
respectively by $f,b$. Take a Sylow of $C_H(y)$ through $W$
and move a transported grid into it. The same calculation at
$y,yv$ with conjugate $b$ supplies commuting involutions fixing
$y,yv$ and multiplying $b$ by $y,yv$ respectively. Modulo
$\langle v\rangle$ the two sets give both elementary additions
on the basis $b,y$. Their products give both translations by
$v$ upstairs. This proves (4), including transitivity on
$W-\langle v\rangle$.

The product of the latter two involutions interchanges $b,f$
and fixes $y$. Put $N_0=N_H(V)$ and take $P$ Sylow in $N_0$
through $S$. Then $[N_0:D]=2$ and $P$ represents $N_0/O(D)$
isomorphically. The representative $g$ in $P$ of that interchange
is an involution interchanging $b,f$ and fixing $y$ in the actual
table, since these conjugations on $S$ are determined by their
images. The two inner fours $E,F$ are interchanged, by their
description as component intersections in $S$. Choose
$s_2=s_1^g$. Consequently
$$
      P=L\rtimes\langle y,g\rangle,\qquad |P|=64,\qquad
      Z(P)=\langle v\rangle,\qquad
      Z_2(P)=\langle b,f,s_1s_2\rangle .                         \tag{5}
$$
Indeed an element involving $g$ changes $s_1$ even modulo $V$,
and one involving only $y$ modulo $L$ changes $s_1$ by $f$.
Within $L$ the commutators with $y,g$ are both trivial modulo
$\langle v\rangle$ exactly when the two reflection exponents
agree. Requiring actual commutation leaves just $\langle v\rangle$.

By J2 the only points in $Z_2(P)\cap\Delta$ are $b,f$.
Thus $N_H(P)\le N_0$, making $P$ Sylow in $H$ by normalizer
growth. J4 and (3) show that $b^H\cap P\subseteq W$. Together
with (4) and centrality of $v$ in $H$ this gives strong closure
of $W$ in $P$ with respect to $H$.

## J6. The marked centralizers

Apply [T05 N1, N1a](../T05/02-closure.tex) to this elementary
strongly closed group $W$, with ambient group $H$ and image in
$X=H/O(H)$. As in [H5](FourGrid.md), a nonsimple component moved
by $W$ would have order divisible by $128$, now impossible
already by (5). A simple moving component meets $W$ in rank at
least two, precluding two such components. A unique such
component would contain $W$ by (4) and invariance of its
intersection, impossible as $v$ is central. This gives
$W\triangleleft X$. Only the elementary case of the simple
strong-closure theorem at proper sections of $G$ is used here.

The kernel of the action on $W$ is a two-group by the argument
of [H6](FourGrid.md) using $D/O(D)$. In (4) a stabilizer of
$b$ or $f$ has order four. Each $w\in L-V$ fixes $V$ pointwise
and acts by $y\mapsto y c$, $1\ne c\in V$, on $W$. In all three
cases it induces an involution in the order-$24$ group (4).
Its centralizer is a two-group. Indeed
a nontrivial image in $\operatorname{GL}_2(2)$ has centralizer
of order two there, and a nonidentity element of the four-group
kernel has stabilizer of order two under the natural dual action.
This proves (1).

All plane and partition tests here involve the fifteen points
of a binary four-space. On each side the projective two-group
has order at most eight and the coordinates of the two Sylow
tests in J4 are obtained by Sylow conjugacy in the specified
subgroups of the input table. The same finite constructions and
theorem instances as [G5](Grid.md) and [H6](FourGrid.md)
therefore give this proof uniformly in $I\Sigma_1$.
