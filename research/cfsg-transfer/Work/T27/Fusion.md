# Connecting the ambient root graph

Assume [Charts](Charts.md). Call members of $\mathcal X=x^G$ roots, and join distinct roots by an edge if one belongs to the other's extraspecial core. This is symmetric by [Mutual](../../B8/Mutual.md). Call a vector in the class orbit on the binary core quotient *pure*. Both lifts of a pure vector are roots by the extraspecial pairing. This note proves connectivity. In particular §§2–3 give a shorter proof at width sixteen, using equalities of fixed spaces in place of the two-involution estimates of [SpinFusion](../../HighRank/large/SpinFusion.md).

## 1. The common setup

Let $N_\alpha$ be the stabilizer of a component. It contains $M_y=C_G(y)$ for $y\in\alpha$. A Sylow 2-subgroup of $M_y$ has center $\langle y\rangle$, hence is Sylow in $G$ by the normalizer condition. Each component has odd cardinality by transitivity of its stabilizer. Suppose $N_\alpha$ contains a root of a different component $\beta$. A Sylow 2-subgroup $S$ of $N_\alpha\cap N_\beta$ containing that root fixes some $y\in\alpha$, which thus belongs to $N_\beta$ too, and to $Z(S)$ by the Sylow property. A fixed $z\in\beta$ then likewise lies in $Z(S)$. As in [TenFusion §4](../../HighRank/large/TenFusion.md),

$$
 A=C_{Q_y}(z)=Q_y\cap S=Q_y\cap N_\beta,\qquad
 B=C_{Q_z}(y)=Q_z\cap S=Q_z\cap N_\alpha,\qquad K=Q_y\cap Q_z.
 \tag{1}
$$

The rightmost groups are normalized by $S$ and lie in the intersection, hence in $S$, proving the equalities. Consequently $[A,B]\le K$ and the image $K_z$ of $K$ in $V_z$ contains no pure vector. Otherwise a root in both cores would join the components. Write $a=\pi_z(y)$ and $a'=\pi_y(z)$, nonidentity involutions of the respective local quotients. At any vertex write $W_b=(b-1)V$ and $F_b=C_V(b)=W_b^\perp$. Lifts commuting with an involution above $b$ project to a subspace of codimension at most one in $F_b$, by the central commutator bit. On $W_b$ this bit is precisely the original binary norm $q$, since a commutator with an involution is inverted by it.

For every root $u\in A-\langle y\rangle$, both $u,uy$ belong to $\alpha$, so $b=\pi_z(u)$ is an involution distinct from $a$, commuting with it. By (1)

$$
 C_{Q_z}(u),\ C_{Q_z}(uy)\ \le B .
 \tag{2}
$$

The analogous assertions hold interchanging $y,z$.

## 2. A fixed-space argument for widths sixteen and twenty-eight

We need these properties for every nonidentity local involution $b$.

1. $W_b$ contains a binary three-space all of whose nonzero vectors are pure.
2. If $\dim W_b<w$, the kernel of every linear functional on $F_b$ contains two pure vectors pairing to one.
3. If $\dim W_b=w$ and $q|_{W_b}\ne0$, some pure vector is interchanged by $b$ with an opposite pure vector.

First suppose $\dim W_{a'}<w$. Apply property 2 to the lift sign in $Q_y$. This gives roots $u_1,u_2\in A$ with commutator $y$. At $z$ their images $b,c$ have commutator $a$. By (2) the images of $c-1$ lie in $B/\langle z\rangle$ up to at most one dimension, and $b-1$ maps the latter space into $K_z$ by (1). Interchange the two roots for the reverse product. Now

$$
 a-1=(bc+cb)bc
     =\big((b-1)(c-1)+(c-1)(b-1)\big)bc .
$$

Thus $W_a$ lies in $K_z$ up to two dimensions, contradicting property 1. This is the argument of [CubicFusion §4](../../HighRank/large/CubicFusion.md), valid for either width. By symmetry $a,a'$ both have full difference rank $w$.

In this situation $F_a=W_a$, a maximal polar-isotropic space, and $B/\langle z\rangle$ is precisely its singular kernel $F_a^0$ by the lift sign formula. Property 1 at $y$ gives in $A/\langle y\rangle$ an entire three-space of pure vectors and zero. For every root $u\in A-\langle y\rangle$, the spaces $F_b,F_{ab}$ have dimension at most $w+1$ by (2). **All involution ranks in the models below are even.** Since they are at most $w$ and $w$ is even, both differences have full rank too. Hence

$$
 F_b^0,F_{ab}^0\le F_a^0 .
$$

We claim the stronger equality

$$
                         F_b=F_a=F_{ab}.
 \tag{3}
$$

If $F_a^0$ has dimension $w-1$, the singular kernels are equal and the three fixed spaces extend it by the unique nonsingular line in $(F_a^0)^\perp/F_a^0$, a binary hyperbolic plane. Otherwise $F_a$ is totally singular. If $F_b\ne F_a$, then $F_b$ has singular kernel $L=F_b^0\le F_a$ of dimension $w-1$. All three fixed spaces contain $L$ and are pairwise distinct, since a common fixed space for any two would be fixed pointwise by the third. They therefore give the three lines of $L^\perp/L$. Only one is nonsingular, so $F_{ab}$ is totally singular. The inclusion $F_{ab}^0\le F_a$ contradicts distinctness. This proves (3), including the case with no sign loss at $a$.

If $F_a$ contains a nonsingular vector, use property 3. The sum of two opposite pure vectors $v,u$ has a unique expression as an unordered sum of two pure vectors. Indeed one summand must pair to one with $v$, so has the form $u+t+t^\#+f(t)v$ by [Charts (3)](Charts.md). For $t\ne0$ the other summand lies over $t$ in $v^\perp$, hence $t$ has rank one. Then this summand is $v+t$, impossible because $t$ itself is pure outside $X_v$ and no two points of that fiber differ by $v$. Now take $v,u$ interchanged by $a$. Any local element fixing $F_a$ pointwise preserves this pair by uniqueness. After multiplication by $a$ if necessary it fixes both, so preserves the two middle summands $D,E$ of the charts. They are exchanged by $a$ and each $d+ad$ is fixed, forcing the identity on both. The pointwise stabilizer is therefore $\langle a\rangle$, contradicting (3).

## 3. Width sixteen

We verify the three properties, give the ranks and finish the totally singular case. On the natural hyperbolic twelve-space write $P=(b-1)N$ of even dimension $r=2,4,6$, and $Q$ for the natural norm. The difference is self-adjoint, has square zero and gives the nonsingular symmetric form $\gamma((b-1)x,(b-1)y)=((b-1)x,y)$ on $P$. Its diagonal function is $Q|_P$. The space $P$ is totally polar-isotropic. We use either spin parity under changes of hyperbolic basis, as implemented by products of vector operators in [SpinFusion §1](../../HighRank/large/SpinFusion.md). The monomials of the chosen parity are pure, by the pure spinor description of [Charts §4](Charts.md). They pair to one precisely at complementary indices. Their sums at distance two are pure by a plane shear after changing the two relevant insertion or deletion orientations. Equivalently their annihilator generators meet in dimension four. All sums of a set of independent mutually adjacent pure vectors are pure except zero, since at each step the previous sum belongs to the next tangent space by linearity and adjacency is incidence.

### 3.1. Two convenient bases

If $Q|_P=0$, take an alternating basis for $\gamma$. Then $b$ is the product of plane shears on its disjoint pairs by the definition of $\gamma$. One may choose hyperbolic coordinates making each pair of vectors $p_i+p_j,q_i+q_j$ on consecutive positions $i,j$, where the $p$'s are insertions and $q$'s deletions. Indeed both lists span totally singular spaces, so matching bases extends by adjoining hyperbolic duals. Each shear now interchanges two positions on the exterior monomials. The fixed monomials have equal bits on each interchanged pair. There are 16 for $r=2$, eight for $r=4$, and eight or zero for $r=6$ according to even or odd parity. The difference ranks are respectively 8, 12, and 12 or 16. In the last full-rank case a monomial with one letter in each pair is interchanged with its complement.

If $Q|_P\ne0$, the form $\gamma$ has an orthonormal basis. Split off norm-one lines and use that a norm-one line plus an alternating hyperbolic pair has the three orthogonal norm-one vectors obtained by adding the line generator to the three nonzero plane vectors. Thus $b$ is a product of symmetries at the $r$ basis vectors. They can be taken to $p_i+q_i$ on the first $r$ positions. To see this choose a polar dual to the first vector perpendicular to the others, adjusting its norm by another of the norm-one vectors. Split off the resulting hyperbolic plane and repeat. At the last step every norm-one vector in the remaining hyperbolic space has a singular dual. Thus $b$ toggles precisely $r$ bits on monomials. The difference rank is 16 in every case. The difference norm is nonzero exactly when $r=6$, since the differences are spanned by sums at toggled pairs and are totally polar-isotropic. At $r=6$ each pair is complementary. These calculations prove property 3 and the parity assertion.

To check property 2 in the permutation case with rank below 16, pair the remaining untouched positions, so all six positions are grouped in three pairs. Take the eight fixed monomials choosing $00,11$ at each pair, except that for odd parity choose $01,10$ at one untouched pair. The eight positions carry a tensor product of three binary planes. Every product of nonzero vectors is pure. Each factor change of basis is realized on these positions by plane insertions and deletions for an equal-bit pair, or by the mixed linear additions for an unequal-bit pair. Pairing of products is one exactly when all factors differ. The following argument also applies at width twenty-eight. For each pair of first factors there is a nonempty set of last factors satisfying the prescribed functional. Unless there are two solutions differing in every factor, those sets at any two pairs differing in both entries are the same singleton. The nine pairs are connected by these changes by choosing a third value in each coordinate. A common singleton is impossible by fixing another last factor and solving the linear equation in the first factor.

For property 1 return to a basis where, for $Q|_P=0$, the spin action is multiplication by $\prod_{i=1}^{r/2}(1+p_{2i-1}p_{2i})$. Any monomial containing the first pair and meeting every other indicated pair occurs as a difference by starting with the first pair removed. The following triples of index strings are pairwise at distance two.

| $r$ | Parity | Three positions |
|---|---|---|
| 2 | even | $12,1234,1235$ |
| 4 | even | $1234,1235,1236$ |
| 6 | even | $123456,1235,1236$ |
| 6 | odd | $12345,12346,12356$ |

For odd parity at $r=2,4$ toggle position six in all three listed strings. The parity at $r=6$ need not agree between this and the permutation basis.

For $Q|_P\ne0$ use [SpinFusion (4)](../../HighRank/large/SpinFusion.md). The $\gamma$-dual $f$ of the norm functional is singular since otherwise its perpendicular would be nonsingular alternating of odd dimension. With any norm-one $c\in P$ it gives a plane of matrix $\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$ with alternating complement. By the defining pairing this gives

$$
 b=n_f(c)\,s(p_2,p_3)\cdots s(p_{r-2},p_{r-1}),\quad
 n_f(c)x=x+(x,f)c+\big((x,c)+Q(c)(x,f)\big)f ,
$$

where $s$ denotes a plane shear and the list is empty for $r=2$. Choose $f=p_1$, $c=p_6+q_6$, completing the singular coordinates by duals perpendicular to $c$ by first correcting with $c$ and then with the corresponding singular coordinate. The spin lift of $n_f(c)$ is $1+p_1 C_c$, where $C_c$ toggles bit six, by multiplying the symmetries at $c+f,c$. Every monomial containing position one and meeting both pairs $23,45$ occurs as a difference, by starting with one removed and six toggled. Use the even triple $1234,1245,1246$ or odd triple $124,12346,12456$. This proves property 1. The elementary tests are independently replayed in [C7](Replay.md).

### 3.2. Equal singular fixed spaces

Suppose now (3) holds with $F_a$ totally singular. By §3.1 only the nonzero linear norm cases $r=2,4$ remain for $a$. For a totally singular natural subspace $T$ write $V_T$ for the common kernel on the chosen parity of Clifford multiplication by $T$. If $\dim T\le2$, its common natural annihilator is precisely $T$. This follows by using insertion positions for $T$ and testing all monomials containing them. For any position outside $T$ both presence and absence can be prescribed with the required parity, and distinct nonzero toggles on any one monomial have distinct outputs. Moreover an isometry fixing $V_T$ pointwise acts trivially on $T^\perp/T$. For every residual singular line use the same annihilator test for the enlarged space of dimension at most three, then use spanning.

For $a=n_f(c)$, $Q(c)=1$, the fixed space is $V_{\langle f\rangle}$ since $C_c$ is invertible. Thus every $b$ in (3) lies in the kernel on $f^\perp/\langle f\rangle$, consisting of the additions $n_f(d)$ by reading the image of a dual and comparing pairings. The parameters add modulo $f$. A nonzero singular parameter would give spin rank eight, so every such $b$ has norm-one parameter. Choose a three-space in $A/\langle y\rangle$ as above. Its inverse image in $Q_y$ is elementary, so select a complementary three-space of lifts. Every nonidentity member is an allowed $u$ in (2). Their parameters would give a quadratic function on three variables of weight seven. This contradicts even parity of all monomials of degree below three.

For $a=n_f(c)s(p_2,p_3)$ its fixed space contains both $V_{\langle f,p_2\rangle}$ and $V_{\langle f,p_3\rangle}$. Every pointwise stabilizer preserves both natural planes by the annihilator test, hence fixes $f$. On $f^\perp/\langle f\rangle$ it fixes the two residual vectors and acts trivially on each of their perpendicular quotients. On their common perpendicular a difference is thus in both distinct lines, hence zero. By duality the image of the difference is contained in their singular plane, so the remaining action is given by an alternating two-by-two matrix, with only two possibilities. In particular one of $b,ab$ lies in the kernel at $f$, since $a$ has the nonidentity plane shear there. A nonidentity kernel involution of full spin rank has fixed space $V_{\langle f\rangle}$ by the preceding paragraph. Yet $a$ does not fix that space pointwise. Take a monomial containing position one and missing two and three, of the required parity, so its image under the plane shear differs. This contradicts (3) and completes width sixteen.

## 4. Width twenty-eight

For this row we use [CubicFusion §§1–3](../../HighRank/large/CubicFusion.md), recording the needed arguments. The matrix decomposition used here is the positive triangular decomposition for the binary 56-dimensional letters of [E7Closure §1](../../HighRank/large/E7Closure.md). Take a conjugate of $b$ in a cell of maximum length with Weyl label $w_0$. Disjointness and inversion give $w_0^2=1$. If $w_0$ takes a simple root to a positive root other than itself, conjugating by that simple reflection raises length by two by the two positive crossings. Thus the fixed simple set $I$ supports exactly the positive roots remaining positive, since each other simple root has image negative with some negative coefficient outside $I$. Move a triangular factor across by conjugation and write $b=n_{w_0}h$. Conjugacy by $n_{w_0}$ takes $h$ to its inverse. Collecting $h$ with outside letters first, the outside part becomes negative and must vanish by opposite triangular intersection. If the subsystem factor remains, reverse its positives by the longest element of that subsystem, commuting with $n_{w_0}$. Its negative triangular element has nonidentity subsystem Weyl label, adding length to $w_0$, impossible. Thus $b$ is conjugate to a Weyl permutation.

A shortest Weyl conjugate has a descent taken to the negative of itself, by the two negative crossings. Move this root to the highest root $\theta$ and remove its reflection. The remaining Weyl element fixes $\theta$ and is an even signed permutation on six coordinates since every descent of a stabilizer element has zero pairing with $\theta$. Pair its transpositions and its individual sign changes as in CubicFusion §2. Thus the original involution is conjugate to a product on a nonempty subset of seven orthogonal axes, $\theta$ and the sums and differences on three disjoint coordinate pairs. The weights have coefficients $\pm1/2$ on triples of axes. The triples are the first axis with each displayed pair and the four triples choosing one per pair with an odd number of differences. Each has all eight signs. Any two axes lie on one triple and two triples meet in one axis.

Each triple met by the selected axes contributes four to the difference rank. At rank below 28 an untouched triple gives the fixed tensor cube of §3.1, with paired positions the negatives and action of the three independent binary plane groups by the axis letters. This proves property 2. For property 1 conjugate the selected swaps simultaneously to raising letters, possible by the commuting rank-one groups on orthogonal axes. Each met triple has its all-positive coordinate in the image, by starting with just one selected sign negative. At least three triples are met. Their all-positive positions have mutual weight pairing $1/2$, hence are adjacent by [Charts §4](Charts.md), proving property 1. At full rank the selected set contains a triple. Indeed three noncollinear axes miss a triple, and for four or more axes meeting all triples their complement misses a triple by the same count. On the included triple $b$ interchanges opposite positions. Thus $q|_{W_b}\ne0$ and property 3 holds. Section 2 completes this width.

## 5. Width ten

Here we use [TenFusion §§1–3](../../HighRank/large/TenFusion.md) with the following checks. On the extended exterior cube the local involutions are either exterior cubes of $1+B_1$ with $B_1^2=0$, or correlations. In fact the pair stabilizer acts by the linear block matrices from the point action, scaled in the Hermitian case by the inverse determinant of the first block, and possibly transposition. On Hermitian matrices field conjugation is transposition. On the extended cube transposition is complementation followed by interchanging the two triples, a correlation. The distinction is projectively intrinsic by the different images of all three-spaces on one line. The linear representative is uniquely scaled to be unipotent by squaring. It is unitary in the Hermitian case, where $B_1$ is self-adjoint.

After orienting $y,z$ we can arrange a root $u$ of (2) with $b$ linear. If $a'$ is linear place its difference image inside a three-space in its kernel, totally isotropic in the Hermitian case. This gives $a'\in D_v$ at a pure vector $v$. On $X_v$ take the single addition equation for fixed vectors plus the lift sign and possible quotient bit for membership in the linear part at $z$. These last two equations suffice since if multiplication by $y$ changes the second bit it is automatic, and otherwise it descends to a linear functional on the first kernel. If $v$ fails an equation, eliminate its coefficient, leaving at most two equations on rank-one matrices. For a binary simple tensor fix one nonzero factor and solve linearly in the other. For a Hermitian column $d$ the two conditions on $dd^*$ have degree at most two on six binary coordinates, so the number of common zeros is even and includes zero. If only one projection is linear orient to use it. If both are correlations, multiplication by $y$ permits either quotient bit. In the binary case take the symmetric polarity on the natural space. In the Hermitian case descend the conjugate-linear isometry to its fixed binary space by using $d+\sigma d$ and $\omega d+\bar\omega\sigma d$, with $\omega$ a nonidentity unit. Its square is the fixed scalar one, and the descended form is symmetric nonsingular. In either space take a totally isotropic plane containing the vector dual to the diagonal functional, singular by even dimension, with alternating plane quotient of its perpendicular. The three intermediate three-spaces give three fixed pure vectors on a binary line since the exterior products share two factors. At least one kills the lift sign.

For the resulting distinct commuting $a,b$, (2) implies $\operatorname{rank}(a-1)|_{F_b}\le1$. Here is the linear contradiction of TenFusion §2. Put $R=\operatorname{im}B_1$, $K_1=\ker B_1=R\oplus M$, $r=\dim R$, and choose $B_1 f_i=e_i$ a basis of $R$. A correlation commuting with $b$ has a nonsingular symmetric defining form with $K_1^\perp=R$, by squaring and taking the adjoint. At ranks one and two the products in $\bigwedge^3K_1$ map to products containing $R$, giving difference rank at least $\binom{6-r}{3}-\binom{6-2r}{3-r}$, respectively four and two. At rank three, on the products with at most one $f$ modulo the top exterior product of $R$, the fixed part of $b$ is the trace-zero eight-space in $\operatorname{End}(R)$. The correlation acts by a conjugated transpose with symmetric defining matrix by duality of the plane and line. Its fixed space has dimension at most six. Thus $a$ is linear.

At rank one the actions of $a$ on $K_1$ and the quotient by $R$ must be trivial. A nontrivial involution on a five-space moves at least three dimensions on its second or third exterior power by splitting off one interchanged pair, and these powers occur as $b$-fixed products using $K_1$ and products containing $R$. At rank two write its commuting linear matrix in blocks as $(P,X,Y\,;\,0,H,Z\,;\,0,0,P)$ with rows indicated in order. The fixed products $\sum c_{ij}e_i m f_j$ for symmetric $c$ and $m\in M$ give $H=P=1$ on the graded piece. Otherwise a swap on $M$ gives rank three or a nontrivial action on symmetric matrices gives rank at least two. Projecting differences onto the two-$e$ one-$f$ and one-$e$ two-middle pieces forces $X=Z=0$, since symmetric matrices applied to a nonzero column give the full plane. Varying $m$ forces the remaining coefficient $\sum c_{ij}e_i(Yf_j)$ to vanish, hence $Y$ scalar by the diagonal and off-diagonal tests.

At rank three a nonidentity diagonal block on $R$ acts by conjugation on the trace-zero eight-space with rank at least four by commuting with $e_{12}$, impossible. Thus $af_i=f_i+Y_i$ for columns $Y_i\in R$. A nonscalar $Y$ already gives a nonzero trace functional into the top line. On the additional fixed product
$$
 e_1f_2f_3+e_2f_3f_1+e_3f_1f_2+e_1e_2f_3
$$
the one-$f$ differences have coefficients $e_iY_j+e_jY_i$, not all zero unless $Y$ is scalar. This would give rank two. Consequently at every rank $a$ has natural representative $1+\lambda B_1$. The scalar is one by the binary field or Hermitian self-adjointness. Hence $a=b$, impossible.

## 6. Conclusion

We have proved $N_\alpha\cap\mathcal X=\alpha$ at every width. Finish as in [TenFusion §5](../../HighRank/large/TenFusion.md). If a Sylow 2-subgroup $S$ of the intersection of two different component stabilizers is nontrivial, take fixed roots in both components by odd size and put $D=O_2(N_G(S))$. Each fixed root normalizes $D$. A Sylow subgroup containing $D$ and that root has a central root by the Sylow observation in §1. This central root commutes with the chosen one, so belongs to the same component, and $D$ belongs to the stabilizer. Thus $S=D$ by using both components, giving $C_G(S)\le S$ by characteristic two type. Both fixed roots would then be in both stabilizers, impossible. Distinct component stabilizers therefore intersect in odd order. Every involution in one has centralizer contained in it. For involutions from different stabilizers the product has odd order since otherwise the middle involution lies in both centralizers. This makes all involutions of a stabilizer conjugate in $G$ to a root of another component, whereas lifts of rank-two residues in $X_v$ give nonroot involutions. Thus there is just one component.

All ranks and dimensions in this note are those of explicitly given finite matrices. Hyperbolic completion and conjugations are finite choices. The maximum and minimum lengths in §4 are extrema on finite sets. Graph connectivity uses paths bounded by the number of vertices. The argument uses no classification of involution centralizers or of simple groups.

