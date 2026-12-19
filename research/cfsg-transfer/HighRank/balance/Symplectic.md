# Symplectic sections, including the two root lengths in rank two

**Theorem C.** Suppose $S=\operatorname{PSp}_{2r}(q)$ is simple with $r\ge2$, and $S\le X\le\operatorname{Aut}(S)$. Then for every four-group $V\le X$,
$$
              \bigcap_{f\in V^\#} O(C_X(f))=1.
$$
The proof includes all four-groups at $r=2$ in characteristic two, even if an automorphism exchanges the two root lengths. The result covers the indexed type $C$, all type $B$ in characteristic two, and type $B_2$ in odd characteristic, as checked in §5.

Use $k=\mathbf F_q$, $p=\operatorname{char} k$, $\dim_k M=2r$, and a nondegenerate alternating form $\omega$. A transvection has representative $x\mapsto x+t v\omega(v,x)$ for $t\ne0$ and $v\ne0$. Its direction is $[v]=kv$. We use the group of such transformations in a fixed direction, including identity, denoted $U_{[v]}$.

## 1. How much of the automorphism group is needed

Choose a symplectic basis in the order $e_1,\ldots,e_r,f_1,\ldots,f_r$ with $\omega(e_i,f_j)=\delta_{ij}$. In these blocks a Sylow $p$-subgroup of the symplectic group consists of
$$
             \begin{pmatrix}A&AB\\0&A^{-\mathsf T}\end{pmatrix},
 \qquad A\ \text{upper unitriangular},\qquad B=B^{\mathsf T}.
$$
It has order $q^{r^2}$, the full $p$-part by counting symplectic bases. At dimension $2j$ the first vector has $q^{2j}-1$ choices and its partner $q^{2j-1}$, and one continues in their perpendicular complement. The group projects faithfully to $S$.

An element centralizing all the symmetric upper blocks has $A=I$. Indeed $A vv^{\mathsf T} A^{\mathsf T}=vv^{\mathsf T}$ for all $v$ implies that $A$ fixes all lines and is scalar. To be central we now need $A B A^{\mathsf T}=B$ for all upper unitriangular $A$. With $A=I+tE_{ij}$, $i<j$, comparison in row $i$ off the diagonal gives $B_{jl}=0$ for $l\ne i$, including $l=j$. The diagonal comparison then gives $2 B_{ij}=0$. Thus the only entries allowed in odd characteristic are $B_{11}$, and in characteristic two one can also have $B_{12}=B_{21}$. These are sufficient by the same comparison.

It follows at once that in odd characteristic all automorphisms preserve the set of transvections. For even $q$ consider the nonidentity elements in the union of all Sylow centres. This set is preserved by all automorphisms. It has the following three classes under $S$, where the rank is the rank after subtracting identity.

* Rank one gives the transvections, a single class of size $q^{2r}-1$. The parameters on any fixed line are conjugate since squaring is bijective.
* In rank two the image of the difference is a totally isotropic plane $R$. The kernel is $R^\perp$ and the difference is specified by a nonsingular symmetric two by two matrix from $M/R^\perp$ to $R$ via the polar pairing. For an alternating matrix there are $q-1$ choices per plane, all conjugate under changes of its basis.
* For a nonalternating matrix the zero set of the diagonal quadratic function is a line, since the field has characteristic two and is perfect. There are $q+1$ choices of this line and $(q-1)^2$ choices for the matrix once it is fixed. In adapted coordinates its two entries $B_{11},B_{12}$ are both nonzero and $B_{22}=0$. Independent scalings make both entries one, so there is again one class.

Here every basis of a totally isotropic plane extends to a symplectic basis by choosing partners successively, so the asserted changes and embeddings are realized. Counting point-plane flags, the ratio of the second class size to the first is
$$
                  \frac{q^{2r-2}-1}{q^2-1}.
$$
Indeed a point is in $(q^{2r-2}-1)/(q-1)$ totally isotropic planes, each with $q+1$ points. The third class is $q^2-1$ times the second. Hence the transvections are preserved for $r\ge3$, and at $r=2$ the subgroup of automorphisms preserving them has index at most two.

Write $A_0$ for that subgroup in every case. The groups $U_{[v]}$ are intrinsic among the transvections. The product of two transvections in distinct directions has rank two after subtracting identity by independence of both the vectors and the functionals. A common fixed subspace of positive dimension rules out any alternative scalar for a projective transvection representative. In the same direction the product is identity or another transvection. Moreover, two different point groups commute precisely for perpendicular lines, by the images of the directions under conjugation. Thus the action of $A_0$ on all lines preserves orthogonality, and hence preserves the projective lines joining pairs of points by taking double perpendiculars.

By the coordinate proof of [Linear, §1](Linear.md#1-the-automorphisms-used-here), the resulting point permutation is semilinear. It is a similitude after its field change. Indeed two nondegenerate forms giving the same perpendiculars have proportional linear functionals for each nonzero first argument, and the proportionality factor is constant by applying this to two independent vectors and their sum. Equivariance of conjugation and the faithful action of $S$ on all points show that we have recovered the automorphism. Conversely every such semilinear similitude acts, and the action is faithful modulo scalars as is seen on points. Thus $A_0$ is the group of projective semilinear similitudes, with cyclic field quotient. We use only the index bound and this description, so there is no need to construct a root-length interchange.

## 2. Two odd-core tests

We shall use the following fact, including small subspaces and subfields,
$$
 O(\operatorname{PSp}_{2j}(Q))=1\quad
        \text{for }j\ge1,\quad(j,Q)\ne(1,2).                   \tag{1}
$$
For $j=1$ this is [Linear (1)](Linear.md#1-the-automorphisms-used-here). In larger dimension the point action is primitive. The point stabilizer has just two orbits apart from its point, the other perpendicular points and the nonperpendicular points, by extending the corresponding pairs of vectors to bases. Neither relation together with equality is transitive. For perpendicularity take a hyperbolic pair and a point perpendicular to both. For nonperpendicularity take two distinct perpendicular points and a vector with nonzero pairings with both. This rules out any nontrivial block system.

Transvection groups generate the symplectic group. For an explicit verification, the upper and lower operations on each pair are transvections. For perpendicular $v,w$ the product of the transvection with vector $v+w$ and the inverses of those for $v,w$, all at parameter $a$, has off-identity part
$a(v\omega(w,-)+w\omega(v,-))$. Taking paired basis directions from different pairs gives all the short elementary operations, which together with the pair operations suffice by [symplectic elimination](../../B5/Generators.md#4-symplectic-groups-in-odd-characteristic). That elimination uses only row operations, plane exchanges and clearing partners, so it works also in characteristic two.

Any nontrivial normal subgroup in the projective group is transitive by primitivity. Modulo it all point transvection groups have the same image, by transitivity and equivariance, so the quotient has order dividing $Q$. This is impossible for a normal subgroup of odd order. For $Q$ odd the projective group contains an involution, given by negating one pair. For $Q$ even its Sylow 2-subgroup has order $Q^{j^2}>Q$. This proves (1). It proves the same assertion before projectivizing since the scalar kernel has order at most two.

Fix $y$ in the intersection of Theorem C. Its odd order gives $y\in A_0$. The four has at least one nonidentity member in $A_0$. At any member $f\in V^\#$, whenever $D\le C_X(f)$ is normalized by $y$,
$$
                        [D,y]\le O(D).                          \tag{2}
$$
In particular a $2$-subgroup $D$ of this kind is centralized by $y$.

**A field involution in $A_0$.** Let $f$ have nonidentity field part $\sigma$ and choose a semilinear representative $J$. Its square is scalar, fixed by $\sigma$. Scaling by a norm preimage gives $J^2=1$. Then $M$ has a basis of fixed vectors, since $v+Jv$ and $a v+a^\sigma Jv$ span $v$ for $a^\sigma\ne a$. In these coordinates the matrix of $\omega$ is proportional to a matrix over the fixed field $k_0$, by comparing each entry to any one nonzero entry and using that $J$ is a semilinear similitude. Take this alternating form over $k_0$ and a symplectic basis for it. A representative of $y$ has matrix part proportional to its $\sigma$-transform by projective commutation with $f$, so after scaling its matrix part is defined over $k_0$. Consequently $y$ normalizes the embedded $\operatorname{PSp}_{2r}(k_0)\le C_S(f)$. By (1) and (2) it centralizes that subgroup. It fixes every transvection there, hence fixes the base-field lines, forcing its matrix part to be scalar by the coordinate points and their pairwise sums. Varying a transvection parameter forces its field part to fix $k_0$ pointwise. Thus its order divides two and $y=1$. In particular the subfield group at $r=2$, $|k_0|=2$ causes no exception.

**A linear involution in characteristic two.** Scale the representative to $J=1+N$ with $N^2=0$, $N\ne0$. Its multiplier has square one and is therefore one. The image $R$ of $N$ is totally isotropic with $\ker N=R^\perp$ by self-adjointness. In adapted symplectic coordinates $R,E,R'$ the isometries inducing identity on the successive flag factors have the form
$$
 \begin{pmatrix}I&A^{\mathsf T}J_E&B\\0&I&A\\0&0&I\end{pmatrix},
 \qquad B+B^{\mathsf T}=A^{\mathsf T}J_E A ,
$$
where $J_E$ is the alternating form matrix on $E$. Every $A$ occurs since the right side is alternating. They centralize $J$, which has only the top right block off identity. Their image is normalized by $y$ since the unique unipotent representative and its flag are preserved. Thus (2) gives centralization of this 2-group. Its transvections in a fixed direction of $R$ with variable parameter first kill the field action. The linear representative is scalar $a$ on $R$ by fixing all directions there, and its multiplier is $a^2$ by centralizing one transvection. Hence the induced action on the dual factor $M/R^\perp$ is also $a$. Comparison of the arbitrary $A$ gives that same scalar on $R^\perp/R$ if present. This is projectively unipotent, proving $y=1$.

These two tests settle every even-characteristic case, including a four not contained in $A_0$.

## 3. The linear test in odd characteristic

In odd characteristic $A_0=\operatorname{Aut}(S)$, so by §2 we may assume $V$ consists of linear projectivities. Fix $f\in V^\#$, and write its representative and multiplier as $J^2=dI$ and $\mu$. Then $\mu^2=d^2$, and the adjoint of $J$ for $\omega$ is $\mu J^{-1}=(\mu/d)J$. Put $\epsilon=\mu/d=\pm1$. We show the following dichotomy.
$$
 \begin{array}{ll}
  \epsilon=1 &\Longrightarrow y=1,\\
  \epsilon=-1 &\Longrightarrow y\text{ is represented by a unit of } k[J].
 \end{array}                                                    \tag{3}
$$

**Split square.** Suppose $d$ is a square in $k$, so that $M=M_+\oplus M_-$ is the sum of the two nonzero eigenspaces. A representative of $y$ preserves each, since it permutes them and has odd order projectively. If $\epsilon=1$ these are orthogonal nondegenerate alternating spaces. The symplectic group on each individually is normalized by $y$, so (1) and (2) force centralization. All transvection directions on a block and their parameters are fixed, since eigenvalue one of a unipotent representative removes scalar ambiguity. Thus the field part is trivial and $y$ is scalar on each block. Their scalar squares are equal because they give the same multiplier. This projectivity has order at most two, proving the first assertion.

If $\epsilon=-1$ the two eigenspaces are totally isotropic dual spaces of dimension $r\ge2$. The subgroup $\operatorname{SL}_r(k)$ acting on the first and by the contragredient action on the second belongs projectively to $C_S(f)$ and is normalized by $y$. Modulo scalars (2) and [Linear (1)](Linear.md#1-the-automorphisms-used-here) force each elementary generator to be fixed. On the first block the unipotent representative is fixed exactly. Thus the field change is trivial by varying parameters and the matrix is scalar on the first block by the matrix units, hence on its dual by the multiplier. Such a matrix belongs to $k[J]^\times$.

**Nonsplit square.** Put $F=k[\alpha]$ with $\alpha^2=d$ acting by $J$. There is a form over $F$ given by
$$
                 h(v,w)=\omega(v,Jw)+\alpha\omega(v,w).
$$
It is nondegenerate by its $\alpha$ coefficient. For $\epsilon=1$ it is alternating and $F$-bilinear. For $\epsilon=-1$ it is Hermitian, linear in its second variable, with conjugation $\bar\alpha=-\alpha$. These identities follow by inserting $J$ separately in the two slots and using $J^*=\epsilon J$.

A representative $Y$ of $y$ normalizes $F$ as a scalar algebra because $YJY^{-1}=bJ$ for some $b\in k^\times$. It is semilinear over $F$, for the extension $\rho$ of its field action with $\rho(\alpha)=b\alpha$. Writing $c$ for its original multiplier gives
$$
                       h(Yv,Yw)=(c/b)\rho(h(v,w)).
$$
In the alternating case $y$ thus normalizes the embedded symplectic group of $h$, contained in the original symplectic group by comparison of the $\alpha$ coefficient. In the Hermitian case it normalizes the embedded special unitary group of $h$, also contained there. In either case the projective image of this subgroup lies in $C_S(f)$.

By (1) in the first case and the unitary odd-core calculation of [Unitary, §4](Unitary.md#4-a-linear-member-of-the-four) in the second, (2) fixes all the transvections of that form up to the respective central scalars. Again these scalars are one on comparing unipotent matrices over $F$. In the alternating case every direction and its full $F$ parameter are fixed. In the Hermitian case the trace-zero parameters have ratios filling $k^\times$, so $\rho$ fixes $k$ pointwise. Its order is odd since scalar powers of $Y$ induce identity on $F$, hence it is identity on $F$. A linear transformation fixing every isotropic line of this Hermitian form is scalar, by using the $q+1$ lines in each pair of orthonormal coordinates. The dimension over $F$ is $r\ge2$, so these arguments cover all cases.

We have obtained an $F$-scalar $z$ in either case. For the alternating form $\omega$ in the case $\epsilon=1$, the multiplier identity is $z^2\in k^\times$, since $h$ is $F$-bilinear and $Y$ then has $b=1$. Hence $y=1$ by oddness. In the other case $z\in F^\times=k[J]^\times$ gives exactly (3).

## 4. Completing the four

If $y\ne1$, (3) says that every member of $V^\#$ has a skew-adjoint representative. Fix $f$ and $J$ as in §3 and a representative $K$ of a second generator. A representative of $y$ is a nonscalar unit of the quadratic algebra $k[J]$, either split or a field. The equation $KJK^{-1}=\pm J$ follows from projective commutation and the square $dI$. The minus sign would induce the nontrivial conjugation of this quadratic algebra, inverting every projective unit by the norm. Since $y$ commutes with the second generator, this is impossible for an odd nonidentity element. Thus $K$ and $J$ commute. Their product is self-adjoint since both are skew-adjoint. It represents the third involution, contradicting (3).

## 5. Matching the indexed classical models

The indexed $C$ group is the stated symplectic group before central projection by [Generators, §4](../../B5/Generators.md#4-symplectic-groups-in-odd-characteristic). For $B$ use the exterior-coordinate identification in [Orthogonal, §§1–2](../../B5/Orthogonal.md#2-the-reduction-from-the-precise-indexed-tables). It gives the indexed simple table as $E/Z(E)$ where $E$ is generated by the elementary isometries on
$$
             Q\left(\sum a_i e_i+b_i e_{-i}+t z\right)
                      =\sum a_i b_i+t^2 .
$$
It also proves that $E$ is perfect and the full isometry group has abelian quotient by $E$.

In characteristic two the radical of the polar form is $kz$, fixed pointwise by every isometry. Passage to the symplectic quotient by this line is faithful. Indeed a kernel element changes any vector by a multiple of $z$, and preservation of $Q$ forces that multiple to be zero. The generators $X_{ij}$ give the short elementary directions and $T_i(tz)$ gives the long transvection direction with parameter $-t^2$ on the quotient, filling that parameter by bijectivity of squaring. Thus the image of $E$ is the full symplectic group, as required.

In odd characteristic with $r=2$ we give the small exterior-square comparison explicitly. Let $M$ be symplectic of dimension four with paired basis $e_1,f_1,e_2,f_2$. On $\bigwedge^2 M$ take the quadratic form specified by $x\wedge x=2Q(x)e_1\wedge f_1\wedge e_2\wedge f_2$. Complementary pairs of basis wedges give three hyperbolic planes, up to signs. The vector
$$
              c=e_1\wedge f_1+e_2\wedge f_2
$$
is fixed by the symplectic group, as is seen by identifying it with the inverse of the alternating form up to sign. Equivalently its contraction from $M^\vee$ to $M$ in this basis is that inverse up to sign. The group preserves $Q$ by determinant one. Since $Q(c)=1$, its perpendicular complement has two hyperbolic planes and the line of $e_1\wedge f_1-e_2\wedge f_2$ of norm $-1$. Rescaling the form and one coordinate in each hyperbolic pair gives the five-space above. The kernel on $c^\perp$ fixes all of $\bigwedge^2 M$, hence every plane of $M$, hence every line by intersections. It is $\{\pm I\}$.

Here the indexed odd $B_2$ parameter has $q\ge5$. The symplectic group is perfect since its transvection groups are commutators by conjugating a pair with diagonal entries $a,a^{-1}$, $a^2\ne1$, and these groups generate. The exterior-square image lies in $E$ by the abelian quotient assertion. Its index in the full orthogonal group is four. To check the orders, the symplectic group has order $q^4(q^2-1)(q^4-1)$ as above. In odd orthogonal dimension $2j+1$ with $j$ hyperbolic pairs and one anisotropic line the number of nonzero singular vectors is $q^{2j}-1$. For the first $j$ coordinates not all zero the other $j$ solve one linear equation after choosing the final coordinate, and when the first $j$ vanish the final coordinate must vanish. Each partner with prescribed nonzero polar pairing and zero norm has $q^{2j-1}$ choices, by taking a perpendicular vector and solving for the multiple of the first vector. The remaining odd space of dimension three is again a hyperbolic pair and a line by the ternary calculation in [Linear, §3](Linear.md#3-the-full-four-in-dimension-at-least-three), and the norm class of the last line is determined by the determinant. Thus the order in dimension five is twice the symplectic order, the last factor two from the line. This proves the index claim. The perfect group $E$ acts trivially on any coset space of size at most four since $S_4$ is solvable. Hence the image is all of $E$. The projective symplectic group has trivial centre, since centralizing every transvection fixes every direction. The indexed simple quotient is therefore $\operatorname{PSp}_4(q)$.

## 6. Application and arithmetic scope

By [Cross (4)](../lifting/Cross.md#5-passing-to-an-active-simple-section), none of these groups occurs on an active section. The index-two argument of §1 only tests the permutation on explicitly described classes. It does not assume that a graph automorphism has an involutory lift. The finite field, coset and group operations use the bounds of [Part I, Chapter 1](../../OddOrder/01-arithmetic.tex), with Sylow and field calculations as in [Chapter 2](../../OddOrder/02-solvable.tex) and [Chapter 3](../../OddOrder/03-characters.tex) at revision d569d99db39c943f120813d6bd173989c65785e9. Auxiliary field extensions have degree at most two. The vectors, pairs, symmetric blocks and transformation groups are lists of field tuples bounded by the matrix size. The rank and field size are bounded by $|S|$ from the given Sylow order. The exterior-square comparison has constant dimension and all candidate bases are finite lists over the given field.
