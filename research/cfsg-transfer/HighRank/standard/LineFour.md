# A four in the centralizer of an odd projective line

**Theorem LF.** Let $G$ be nonabelian finite simple,
$L$ a standard component with
$L/Z(L)\cong\operatorname{PSL}_2(q)$, $q\ge5$ odd,
and $r_2(C_G(L))\ge2$. There are just three possible
outcomes.
$$
 \begin{array}{c|c|c|c}
      q& L & C_G(L)&G\\ \hline
      5&A_5&A_4&A_9\text{ or }J_2\\
      9&A_6&A_4&A_{10}
 \end{array}
$$
There is no proper-section hypothesis.

## 1. Four fixed subgroups

Use the hypotheses and notation of [Four §1](Four.md).
Write $L_i$ for the conjugates, $C_i=C_G(L_i)$ and
$N_i=N_G(L_i)$. Each involution of $C_i$ has unique
attachment $i$, so its centralizer is contained in
$N_i$. By [QuaternionFour](QuaternionFour.md) the
center is odd since the simple quotient has dihedral
Sylow groups at two, allowing order four. The cases
$q=5,9$ are the five- and six-letter results by
[III.15](../../RankTwo/15-indices.tex),
[SmallFive](SmallFive.md), [PureFive](PureFive.md),
[SharedGlue](SharedGlue.md) and [Six](Six.md).
In the rest of the argument $q=7$ or $q\ge11$.
The odd center is then trivial by
[III.8, r08:central](../../RankTwo/08-four-recognition.tex).
Thus $L_i$ itself is the projective line group.

By Four, Theorem F we have a four $U\le C_i\cap N_j$
for some distinct points $i,j$. Indeed the component
has noncentral involutions and trivial center. With
$S=L_j$ the action of $U$ on $S$ is faithful, and
$$
 M_j=L_j\cap N_i<S,\qquad D_j=L_j\cap C_i\triangleleft M_j,
 \qquad C_S(u)\le M_j,\quad [U,C_S(u)]\le D_j
                         \quad (u\in U^\#).                   \tag{1}
$$
For properness use the argument of Four §5. If
$L_j\le N_i$ it maps onto the inner group on
$L_i$, by simplicity, noncommutation and the outer
order bound. A fixed involution for the action of
$U$ on the odd-sized set of involutions of $C_j$
then lies in $N_i$ and centralizes that entire
inner group. It belongs to $C_i\cap C_j$, impossible.
The outer group has size $2f<|S|$ for $q=p^f$ by
[III.8, r08:automorphisms](../../RankTwo/08-four-recognition.tex).
The fixed groups are in $N_i$ by attachment, and
their commutators with $U$ are in both indicated
subgroups.

There is an involution $a$ of $U$ acting by an inner
automorphism. If the field image is trivial use
the determinant sign. If nontrivial, the two
involutions with field image have trivial determinant
sign. In fact such an involution is conjugate by
a projectivity to the coordinate field change by
the norm and fixed-basis calculation in
[LineRoots §2](LineRoots.md), and determinant sign
is a homomorphism. Their product therefore acts
by an inner automorphism. We also denote by $a$
the corresponding involution in $S$ when working
in its projective automorphism group.

## 2. Maximality by counting eigenlines

Suppose $q\ge11$ and $\eta=\pm1$ with
$q\equiv\eta\bmod4$. The group $C_S(a)$ is
dihedral of order $q-\eta$, with cyclic rotation
group of even order
$$
                         h=(q-\eta)/2\ge6 .
$$
We show it is maximal in $S$. We use only the
projective line over the quadratic extension of
$\mathbb F_q$ and its finite group action.

Let $M$ be any subgroup containing $C_S(a)$.
This subgroup fixes no point in the extended
line, since the interchanging involution of the
dihedral group interchanges the only two points
fixed by a rotation generator. Any nonidentity
member of $M$ fixes two points unless unipotent,
in which case it fixes one rational point and
has order $p$. This follows by the eigenlines
of a two by two matrix. A point stabilizer of
order prime to $p$ is cyclic by taking the
multiplier on the affine coordinate, whose kernel
consists of translations.

First suppose $p\nmid |M|$. For the orbits with
nontrivial point stabilizers of orders $d_i$,
count pairs of a fixed point and a nonidentity
element fixing it, and divide by $|M|$. This gives
$$
                    \sum_i (1-1/d_i)=2-2/|M|.                \tag{2}
$$
There must be three orbits. There are at most
three by the sum, and two would force both
stabilizers to be all of $M$. The largest
stabilizer has order at least $h$ by a rotation.
The other two must both have order two, since
$1/2+1/3+1/6=1$ while the reciprocal sum is
strictly greater than one. The largest stabilizer
therefore has index two and is cyclic. Its
involution is central in $M$, hence commutes with
$C_S(a)$. Since $a$ belongs to the latter group,
this involution belongs to $C_S(a)$, whose unique
central involution is $a$. Thus $M=C_S(a)$.

Suppose $p\mid |M|$. A Sylow $p$-subgroup has a
common rational fixed point by the action on
$q+1$ points. It consists of translations in
the coordinate at that point, which is unique.
The entire translation subgroup in the stabilizer
is therefore Sylow. All points with stabilizers
of order divisible by $p$ form one orbit of length
$l>1$. Write the stabilizer order as $bc$, with
$b=|M|_p$ and $c$ the order of its multiplier group.
This cyclic group acts freely on the nonzero
translations, so $c\mid b-1$. The number of
nonidentity unipotents is $l(b-1)$ by uniqueness
of their fixed points. Subtracting their loss of
one fixed point from (2) and removing the orbit
of length $l$ gives
$$
       \sum_i(1-1/d_i)=1-\frac{b-2}{bc}-\frac{2}{|M|}<1       \tag{3}
$$
for the remaining nontrivial stabilizers. Thus
there is at most one remaining orbit, of stabilizer
order
$$
                         \frac{bc}{b-2+2/l}.
$$
Every element of order prime to $p$ fixes points
and has order dividing $c$ or at most this last
number. If $b=3$ this bounds the order by five.
If $b\ge5$ the latter number is less than
$b(b-1)/(b-2)=b+1+2/(b-2)$ and hence at most $b+1$.
For $b<q$ we have $b\le q/3$, and
$$
                \max(5,q/3+1)<(q-1)/2\quad(q\ge13).
$$
For $q=11$ the same contradiction with $h\ge6$
is immediate, since $b<q$ is impossible. Thus
$b=q$. At two distinct points the corresponding
full translation groups generate $S$ by elementary
row reduction. This proves maximality.

Now take another involution $u$ of $U$. If inner,
its centralizer has the same order as $C_S(a)$
but a different central involution. If projectively
linear and outer, its centralizer has order
$q+\eta$ from the opposite torus and its
interchange. This order cannot divide $q-\eta$
since their difference is two. If its field image
is nontrivial, write $q=r^2$. Its fixed group in
$S$ is $\operatorname{PGL}_2(r)$ by the same
subfield calculation as in §1, of order
$r(r^2-1)>q+1$. Each case contradicts (1) and
maximality. This excludes $q\ge11$.

## 3. The two subgroups of order twenty-four

Let $q=7$. We have $|S|=168$ and $C_S(a)$ dihedral
of order eight. Choose another involution $u$ of
$U$. If its action is inner the corresponding
centralizer is a different dihedral eight, by
the central involutions. Otherwise its centralizer
has order six, using the split torus. Thus
$|M_j|>8$. Since $8\mid |M_j|$, properness forces
$|M_j|=24$. The other proper multiple $56$ would
give a faithful action of the simple $S$ on three
cosets.

In fact $M_j\cong S_4$. Its Sylow three-groups
have order three and there are four of them.
There cannot be just one, since its normalizer
in $S$ is the split dihedral group of order six,
by the two eigenlines. The action on four objects
has kernel of order dividing six. A kernel with
order divisible by three would give a normal
three-group since a group of order six has a
unique Sylow three-group. A kernel of order two
would be central, contrary to the centralizer
order eight in $S$.

The centralizer in $\operatorname{Aut}(S)$ of
the dihedral eight $C_S(a)$ is just $\langle a\rangle$.
Indeed it lies in the full projective centralizer
of $a$, dihedral of order sixteen. There an
element centralizing a rotation of order four
is a rotation and an element of that cyclic
group centralizing a reflection is a half-turn
or the identity. Thus $u$ does not centralize
$C_S(a)$. By (1) the normal subgroup $D_j$ of
$M_j$ is nontrivial. It contains the unique
minimal normal subgroup $V_j$ of the symmetric
group of degree four, the group of double
transpositions with the identity. This follows
also by conjugacy of the three doubles. A normal
subgroup meeting their four trivially would centralize
it and hence lie in it, since its centralizer in
$S_4$ has order four.

Hence $C_j\le N_i$, by centralizing a nonidentity
element of $V_j\le C_i\cap L_j$. Choose a four
inside $C_j\le N_i$ and repeat the argument,
interchanging $i,j$. We obtain $M_i=L_i\cap N_j$
of order twenty-four and
$V_i\le D_i=L_i\cap C_j$ as above.

Now $M_i,M_j$ are normal in $N_i\cap N_j$.
If their intersection were nontrivial it would
contain both $V_i,V_j$. But $V_i\le M_j$ would
then give a normal four in $M_j$ and hence
$V_i=V_j$, contrary to odd intersection of the
centralizers. Therefore $M_i,M_j$ commute.
The action of $M_i$ on $L_j$ centralizes $M_j$
pointwise and is thus trivial, since the latter
contains $C_S(a)$ and is too large to centralize
$a$. This puts $M_i$ inside $C_j$.

Finally all nine involutions of $M_i$ are attached
at $j$. Its seven conjugates under $L_i$ corresponding
to the seven cosets of $M_i=L_i\cap N_j$ supply
nine involutions apiece at distinct attachments.
But $L_i$ has only $168/8=21$ involutions. This
contradiction eliminates $q=7$ and finishes LF.

All counting takes place in explicitly given finite
tables or on at most $q^2+1$ projective points.
The proof needs neither a maximal-subgroup list nor
a classification of the finite projective subgroups.
