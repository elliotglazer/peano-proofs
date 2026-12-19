# Unitary simple sections

**Theorem U.** Let $S=\operatorname{PSU}_n(q)$ be simple with $n\ge3$, so $q\ge3$ if $n=3$. For $S\le X\le\operatorname{Aut}(S)$ and every four-group $V\le X$,
$$
             \Delta_X(V)=\bigcap_{f\in V^\#}O(C_X(f))=1.
$$
This includes outer fours and either characteristic. The proof derives the required description of automorphisms from the point radicals. It does not need a general extension theorem for polar spaces. In particular the proof of that description includes the rank-one case $n=3$ and the small case $n=4,q=2$.

Use $F=\mathbf F_{q^2}$, $k=\mathbf F_q$, $\bar a=a^q$. A Hermitian form $h$ is linear in its second variable. We write $Q(v)=h(v,v)$. The unitary space $M$ has dimension $n$ over $F$. A point below is an isotropic line, written $[v]$ when spanned by $v$. A unitary transvection into it has the form
$$
              u_v(t)x=x+t v h(v,x),\qquad t+\bar t=0.
$$
The group of these transvections, including identity, is $U_{[v]}$. We will work with actual matrices and their projectivities. On a unipotent subgroup passage to projectivities is faithful.

## 1. The point action can be read from the group

Fix isotropic vectors $e,f$ with $h(e,f)=1$, and let $E=\langle e,f\rangle^\perp$, $m=n-2$. Such a pair exists by diagonalization, surjectivity of the norm and the ability to adjust a partner by an element with any prescribed trace. The library of field operations needed in the proof is just
$$
 N(a)=a\bar a,\qquad \operatorname{Tr}(a)=a+\bar a,\qquad
                  F^\times\ \text{cyclic}.
$$
The norm is onto $k^\times$ and the trace onto $k$, the latter by the root bound for $X^q+X$. Every nondegenerate Hermitian space has an orthonormal basis. Indeed if every norm were zero then $Q(v+t w)=0$ for all $t$ would force every pairing zero by trace surjectivity. Split off a nonsingular vector, normalize by a norm and continue.

All points not perpendicular to $f$ have the unique coordinates
$$
          p(v,c)=[e+v+c f],\qquad
          v\in E,\quad c+\bar c=-Q(v).
$$
The following matrices fix $f$,
$$
 r(v,c)e=e+v+c f,\qquad
 r(v,c)z=z-h(v,z)f\quad(z\in E),\qquad
 r(v,c)f=f .
$$
These have determinant one, preserve $h$, and satisfy
$$
 r(v,c)r(w,d)=r(v+w,c+d-h(v,w)).                              \tag{1}
$$
They form a group $R_f$ of order $q^{2m+1}$ acting regularly in the displayed coordinates. Its centre is $U_{[f]}$ since on the quotient $E$ the commutator is the nondegenerate alternating $k$-bilinear form
$$
                 B(v,w)=h(w,v)-h(v,w)
$$
with values in the trace-zero line. Nondegeneracy follows by varying $h(v,w)$ over $F$ for nonzero $v$. The group $R_f$ is normal in the point stabilizer $S_{[f]}$. Explicitly the stabilizer has this normal subgroup of elements inducing identity on the three factors of the flag $0<F f<f^\perp<M$ before projection, as the form equations give exactly (1). Every stabilizer element is the product of such a matrix and a block diagonal matrix, since the image of $[e]$ can be returned to $[e]$ by $R_f$.

The group induced on $R_f/U_{[f]}=E$ by a diagonal block matrix
$$
             (e,z,f)\longmapsto(a e,Dz,\bar a^{-1} f)
$$
is given by $z\mapsto a^{-1}Dz$ with $D$ unitary. The kernel among such matrices consists of scalars, since $D=aI$ implies $a\bar a=1$ when $m\ge1$. Thus the action of $S_{[f]}/R_f$ is faithful. This group has trivial normal $p$-subgroup for $p=\operatorname{char}F$. A $p$-group of linear transformations has a common nonzero fixed vector by orbit counting, and the fixed subspace for a normal one is invariant. For $m\ge2$ the subgroup $\operatorname{SU}(E)$ acts irreducibly. Indeed the isotropic vectors span $E$ by using coordinates in pairs with arbitrary norm $-1$ ratios. Any invariant subspace containing a nonzero vector must contain an isotropic vector by applying a transvection into a line not perpendicular to it. All isotropic lines are conjugate under $\operatorname{SU}(E)$ by matching hyperbolic bases and adjusting determinant. The adjustment can be made within the line stabilizer by a norm-one scalar on a perpendicular coordinate, or in dimension two by scaling a hyperbolic pair with entries $a,\bar a^{-1}$, whose determinants fill the norm-one subgroup. For $m=1$ the linear action is by scalars. We have proved
$$
                      R_f=O_p(S_{[f]}).                          \tag{2}
$$

The point count is prime to $p$. In addition to the $q^{2m+1}$ points above there are $[f]$ and $q^2$ points for each isotropic line of $E$, obtained by choosing the $f$ coordinate. Hence a Sylow $p$-subgroup of $S_{[f]}$ is Sylow in $S$, and contains $R_f$. Its centre centralizes $R_f$ and therefore lies in $R_f$ by the faithful action just proved. It is exactly $U_{[f]}$, since the stabilizer acts on that group by multiplication by base-field scalars, of order prime to $p$. Point transitivity follows by the same basis argument as for $E$. Distinct points give distinct transvection groups by their images after subtracting identity on the unique unipotent representatives. Thus the centres of Sylow $p$-subgroups are precisely these point groups.

Every automorphism $\alpha$ now gives an equivariant point permutation $\phi$, taking $U_{[v]}$ to $U_{\phi([v])}$. The point action of $S$ is faithful. A linear map fixing all points scales $e,f$ equally by using $[e+t f]$ with nonzero trace-zero $t$, then is scalar by the coordinates $p(v,c)$ and the preservation of $E$. Also $[v]$ and $[w]$ are perpendicular precisely when their transvection groups commute. For a nonzero pairing the transvections move the other centre to a different line, preventing commutation even projectively.

## 2. Normalization on a hyperbolic pair

Use an isometry to arrange that $\phi$ fixes $[e],[f]$, by matching a nonperpendicular pair. Fix a nonzero trace-zero $\tau$. Write the actions on $u_e(\tau x)$ and $u_f(-\tau^{-1}x)$ as additive bijections $A(x),D(x)$ of their $k$ parameters. The word
$$
     w_x=u_e(\tau x) u_f(-\tau^{-1}x^{-1}) u_e(\tau x)
      \qquad (x\in k^\times)
$$
exchanges the two points. On their plane the matrix is
$\left(\begin{smallmatrix}0&\tau x\\-(\tau x)^{-1}&0\end{smallmatrix}\right)$,
and on $E$ it is identity. Requiring the image to exchange the points gives $D(x^{-1})=A(x)^{-1}$ by two by two multiplication. Conjugation by $w_xw_1^{-1}$ on the first root group has multiplier $x^2$. Hence
$$
              A(x^2 z)=\frac{A(x)^2}{A(1)^2}A(z).
$$
Since every element is a square in even characteristic, and a difference of squares in odd characteristic, this gives $A(z)=A(1)\rho(z)$ with $\rho$ a field automorphism of $k$. The second function is $D(z)=A(1)^{-1}\rho(z)$.

Take an orthonormal basis in $E$, so that the entire form in these coordinates is defined over $k$. Extend $\rho$ by a Frobenius power to $F$ and correct by the diagonal isometry with entries $a,I,\bar a^{-1}$. It scales the first root parameter by $N(a)$ and the second by its inverse. The ratio between the Frobenius image of $\tau$ and $\tau$ is in $k^\times$, so this realizes the required parameter actions exactly. Remove this semilinear action. From now on $\alpha$ fixes both point groups pointwise, hence fixes $w=w_1$.

## 3. Recovering the coordinates, including the small fields

By (2), $\alpha$ preserves $R_f$. Its action there is
$$
          r(v,c)\longmapsto r(Tv,C(v,c)).
$$
Here $T$ is additive and bijective, preserves $B$ by (1), and is $k$-linear because $B(T(av),Tw)=a B(Tv,Tw)$ for $a\in k$ and $B$ is nondegenerate. The same rule acts on $p(v,c)$ by equivariance, and
$$
          C(v,c+t)=C(v,c)+t\qquad (t+\bar t=0).                \tag{3}
$$

We claim $N(C(v,c))=N(c)$. Indeed transvections into $z=e+v+c f$ have unchanged parameters relative to the corresponding image vector by conjugating $U_{[e]}$ by $r(v,c)$. For $c\ne0$, in the plane of $e,z$ the word
$$
                  u_z(a)u_e(b)u_z(a)
$$
exchanges their points precisely when $abN(c)=-1$, by multiplication with $h(e,z)=c$. Here $a$ is any fixed nonzero trace-zero parameter and $b$ is then also trace-zero. The relation is preserved. For $c=0$ the points are perpendicular, giving the same assertion. Applying the norm equality to (3) and any nonzero trace-zero $t$ gives $C(v,c)-\overline{C(v,c)}=c-\bar c$. Combining difference and norm, including in characteristic two, yields
$$
                       C(v,c)=c\quad\hbox{or}\quad -\bar c.      \tag{4}
$$

When $c\ne0$, the element $w$ sends $p(v,c)$ to
$p(v/(\tau c),-1/(\tau^2 c))$. Commuting the permutation through this action gives
$$
             T\left(\frac{v}{\tau c}\right)
                         =\frac{Tv}{\tau C(v,c)}.               \tag{5}
$$
For any $v$ with $Q(v)\ne0$, we have $c+\bar c\ne0$ and $1/(\tau c)\notin k$. The two alternatives in (4) are distinct. Thus (5) and $k$-linearity say that $T$ acts on $Fv$ either linearly over $F$ or with conjugation over $F$, respectively. In the first case
$T(av)=a Tv$ for all $a\in F$, in the second $T(av)=\bar a Tv$. The alternative holds for every trace coordinate on that line, since for each nonzero multiple of $v$ the scalar law on this line already determines the alternative in (5).

Use an orthonormal basis of $E$. Its image consists of pairwise orthogonal vectors, since $B(T(av),Tw)=0$ for all $a\in F$ if $h(v,w)=0$, and the first argument runs over all multiples of $Tv$ on a nonsingular basis line. The norm of each image is $1$ or $-1$, respectively, by (4) and the trace equation. There cannot be a pair of lines with different scalar laws. Otherwise take $v$ in the first, $z$ in the second, with $Q(v)=1$, $Q(z)=-1$ by norm scaling. Choose $c+\bar c=-1$. In (1),
$$
      r(v,c)r(z,-c)=r(v+z,0).
$$
The right side has image with last parameter zero by the norm equality. The left side has image with last parameter $c+\bar c=-1$ by orthogonality of the translates, a contradiction. This also works in characteristic two, including $q=2$.

It follows from additivity that $T$ is linear and isometric throughout $E$, or conjugate-linear with $h(Tv,Tz)=-\overline{h(v,z)}$. By (5) and the norm equality at $c=0$ the corresponding rule in (4) holds everywhere for $v\ne0$. For $v=0$, $c$ is trace-zero and both rules agree. The transformation on the coordinates is therefore induced in the first case by the isometry fixing $e,f$ and acting by $T$ on $E$. In the second it is induced by the conjugate-linear similitude sending $e\mapsto e$, $f\mapsto-f$ and acting by $T$ on $E$. This multiplies the conjugated form by $-1$ and can be scaled to a semilinear isometry by a norm preimage.

These maps act as required on $R_f$ by (1) or direct substitution, and fix $w$, using $\bar\tau=-\tau$ in the second case. After removing this map the point permutation is identity on all $p(v,c)$ and commutes with $R_f,w$. Any remaining point other than $[f]$ has a representative $z+b f$ with $0\ne z\in E$. A suitable $r(v,c)$ makes the $f$ coefficient nonzero, and $w$ then takes it to the coordinate set. This proves identity on every point. Equivariance and the faithful point action give identity on $S$.

For completeness a semilinear isometry fixing all points is projectively identity. In the coordinates with $[e],[f]$ fixed it has diagonal blocks on the two lines and $E$. The open coordinates force its map on $E$ to be multiplication by the same scalar as on $e$, killing the field action since $m\ge1$, and a nonzero trace-zero coordinate gives the same scalar on $f$. Thus the resulting automorphism description is faithful. We have proved
$$
        \operatorname{Aut}(S)=
        \operatorname{PGU}_n(q)\rtimes\operatorname{Gal}(F/\mathbf F_p).
                                                                  \tag{6}
$$
Here $\operatorname{PGU}$ denotes the projective image of the full isometry group. In these coordinates conjugate transpose inverse belongs to the indicated semilinear group. There is no further graph factor to add.

## 4. A linear member of the four

The cyclic quotient in (6) ensures that $V$ contains a nonidentity linear member $f_0$. Choose $y\in\Delta_X(V)$. It has odd order and centralizes $V$. For each $D\le C_X(f_0)$ normalized by $y$ we use
$$
                        [D,y]\le O(D).                         \tag{7}
$$
Take an isometric representative $J$ of $f_0$, so $J^2$ is a scalar of norm one.

**Even characteristic.** The norm-one group has odd order. Scale so $J=1+N$ with $N^2=0$, $N\ne0$. As $J=J^{-1}$ is unitary, $N$ is self-adjoint. Put $R=\operatorname{im}N$, so $R$ is totally isotropic and $\ker N=R^\perp$. Use coordinates $R,E_0,R'$ with $R'$ a totally isotropic dual and an orthonormal basis of $E_0$. To obtain these coordinates pair off one vector of $R$ at a time, using trace surjectivity to make a chosen dual vector isotropic and clearing its pairings with the remaining vectors of $R$ by basis changes inside $R$.

The upper block unitriangular isometries for this flag lie in $\operatorname{SU}$ and centralize $J$, whose only off-diagonal block is from $R'$ to $R$. They consist of
$$
 \begin{pmatrix}
  I&-A^*&B\\0&I&A\\0&0&I
 \end{pmatrix},\qquad B+B^*=-A^*A ,
$$
with $*$ denoting conjugate transpose. Every $A$ occurs by trace surjectivity on the diagonal and a free triangular choice off it. The 2-group displayed is normalized by $y$, since conjugation preserves the unique unipotent representative of $f_0$ and hence its flag. By (7) it is centralized by $y$. In particular $y$ fixes every transvection into every line of $R$. Applying this to one line and varying the parameter through the trace-zero line shows that the field part fixes $k$ pointwise, by taking ratios. Its order is therefore at most two, so it is trivial.

A linear unitary representative of $y$ acts as a scalar $a$ on $R$, since it fixes all lines there, and $a\bar a=1$ since it fixes the transvections themselves. It acts by $\bar a^{-1}=a$ on $M/R^\perp$. Testing the arbitrary $A$ block forces the same scalar on $R^\perp/R$ when this factor is present. Hence $y$ is projectively unipotent, and its odd order makes it trivial.

**Odd characteristic.** Write $J^2=dI$, $d\bar d=1$. The norm-one group consists of squares in $F^\times$. Take $a^2=d$. The two eigenspaces $M_+,M_-$ for $a,-a$ are nonzero. If $a\bar a=1$ they are perpendicular and nondegenerate. Otherwise $a\bar a=-1$ and they are totally isotropic dual spaces of equal dimension. The representative of $y$ permutes the eigenspaces by projective commutation with $f_0$, and preserves them individually by odd order.

For nondegenerate blocks apply (7) to each embedded $\operatorname{SU}(M_\pm)$ of dimension at least two. These groups are normalized by $y$. We recall why their odd cores act by scalars for odd $q$. In dimension two the group is $\operatorname{SL}_2(q)$ by taking a hyperbolic basis whose pairing is a nonzero trace-zero scalar, as in [Linear, §3](Linear.md#3-the-full-four-in-dimension-at-least-three). In higher dimension a nonscalar unitary matrix $Z$ moves some isotropic vector $v$ to a vector not perpendicular to $v$. In an orthonormal basis, failure would give
$$
              Z_{ii}-Z_{jj}+t Z_{ij}-t^{-1}Z_{ji}=0
                   \quad(t\bar t=-1)
$$
on each pair of coordinates. The $q+1$ roots force all off-diagonal entries zero and the diagonal constant. For $Z$ in a normal odd subgroup, the commutator with a nontrivial transvection into such a $v$ would be a nonidentity member of that odd subgroup in the special unitary group of $\langle v,Zv\rangle$. This contradicts its trivial odd core by [Linear (1)](Linear.md#1-the-automorphisms-used-here).

Consequently (7) fixes the transvections in each nondegenerate block exactly, since a scalar multiplier on a unipotent matrix is determined by its eigenvalue. At least one block has dimension at least two. Varying the trace-zero parameter there again fixes the base field and kills the field part of $y$ by oddness. The linear map on each such block is scalar. Indeed it fixes all isotropic lines, and in an orthonormal basis each pair of coordinates spans a plane containing $q+1$ of those lines, hence acted on by one scalar. The dimension-one case needs no test.

For totally isotropic dual blocks of dimension $r=n/2\ge2$, take $\operatorname{SL}_r(F)$ on the first block with conjugate contragredient on the other. Its image lies in $C_S(f_0)$ and is normalized by $y$. By (7) and [Linear (1)](Linear.md#1-the-automorphisms-used-here) its elementary generators are unchanged up to central scalars. On the first block the unipotent eigenvalue makes the scalar one. Comparison of all matrix units and their parameters gives trivial field action and a scalar on that block. The dual action is then also scalar.

We have proved that in odd characteristic $y$ is a linear projectivity with one scalar on each eigenspace of every linear $f_0\in V^\#$. If $V$ is linear and the scalars for $f_0$ differ, a second generator $g$ cannot exchange these blocks, since that would invert the nonidentity odd projectivity $y$. Thus the representatives of $f_0,g$ commute. Each is diagonalizable over $F$. Pick a common eigenline in each block. Either $g$ or $f_0g$ has the same eigenvalue on these two lines. Applying the just-proved conclusion to that involution forces equal scalars there, a contradiction.

## 5. A nontrivial field projection in odd characteristic

It remains to admit a second generator $g$ whose field action is $x\mapsto\bar x$. By §4 the element $y$ is already linear. A conjugate-linear representative $G$ of $g$ can be taken with
$$
 h(Gv,Gw)=\overline{h(v,w)},\qquad G^2=d I,\qquad d\in k,\quad d^2=1 .
$$
Indeed the scalar $d$ is fixed by conjugation since $G$ commutes with its square, and has norm one. Choose $\lambda$ with $N(\lambda)=d$ and put $G_0=\lambda G$. Then $G_0^2=1$. As in [Linear, §2](Linear.md#2-three-tests-at-individual-involutions), the vectors $v+G_0v$ and $a v+\bar a G_0v$ for $a\ne\bar a$ span $v$ over $F$. There is a basis of fixed vectors and their $k$-span is the full fixed space $M_0$.

The Gram matrix in this basis is over $k$ and symmetric if $d=1$. If $d=-1$ its entries are trace-zero and it is a nonzero trace-zero scalar times a nondegenerate alternating matrix over $k$. The corresponding special orthogonal or symplectic group on $M_0$ embeds projectively in $C_S(g)$ after passing to its scalar quotient. Since $y$ commutes with $g$ projectively, the entries of a representative matrix are proportional to their conjugates. Normalizing one nonzero entry gives a matrix over $k$, a similitude of this symmetric or alternating form. It has odd order projectively, also over $k$. The multiplier modulo squares and, in the symmetric case, the determinant sign have order at most two. Hence $y$ lies in the projective special orthogonal or projective symplectic group just described. Its odd core is trivial by the reflection and transvection arguments of [Linear, §3](Linear.md#3-the-full-four-in-dimension-at-least-three). Intersecting $O(C_X(g))$ with that group gives $y=1$ and completes the proof.

## 6. Application and arithmetic scope

Equation (4) of [Cross](../lifting/Cross.md#5-passing-to-an-active-simple-section) puts every purported active image in an intersection of the form of Theorem U. Thus this simple quotient is impossible on any active component.

The group models and elementary operations are those of [Generators, §§2 and 5](../../B5/Generators.md#5-unitary-groups). Field, Sylow and table operations use [Part I, Chapters 1](../../OddOrder/01-arithmetic.tex), [2](../../OddOrder/02-solvable.tex) and [3](../../OddOrder/03-characters.tex) at revision d569d99db39c943f120813d6bd173989c65785e9. Field size and dimension are bounded by $|S|$ from the point radical of order $q^{2n-3}$. All field choices use lists of size at most $q^2$. Points, transformations and linear or sesquilinear systems use the given vector space and its matrix tables, automorphisms at most $|S|^{|S|}$ permutations, and the centralizer arguments use only subgroup masks and finite products. Extraction of the field change in §2 uses the multiplicative generator and its Frobenius conjugates as in [Linear, §6](Linear.md#6-scope-and-bounds). The coordinate argument works without passing to an algebraic closure or a family of arbitrarily long flags.
