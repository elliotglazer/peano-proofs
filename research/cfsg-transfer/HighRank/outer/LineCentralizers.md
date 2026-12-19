# The remaining Lie indices for a projective-line centralizer

## 1. The hypotheses and list

Let $r\ge5$ be an odd prime power. Let $J$ be nonabelian simple with a native Lie index of v2 and
$$
                       |J|\le |\mathrm{PSL}_2(r^2)|.
$$
Take an involution $x\in\operatorname{Aut}(J)$, put $F=C_J(x)$, $F_0=F/O(F)$, and suppose that $F_0$ has a normal subgroup
$$
                   \Delta\simeq\mathrm{PSL}_2(r),\qquad
                   C_{F_0}(\Delta)\le\langle x\rangle              \tag{1}
$$
where the last group means the image of $\langle x\rangle$ for inner $x$ and $1$ for outer $x$. Assume also that some four-group $U\le F$ projects into $\Delta$ and
$$
          \text{for each }u\in U^\#\text{ there is }
          g\in C_{\operatorname{Aut}(J)}(U)\text{ with }x^g=xu.   \tag{2}
$$
These are exactly the parts of the single-socle hypotheses in [projective 34 §§2–3](../projective/34-descent.md) used here, in addition to the order bound.

In fact the same conclusion below holds with the centralizer bound in (1) replaced by
$
                              |O_2(F)|\le4 .                     \tag{1a}
$
Retain normality of $\Delta$ in $F_0$ and the stated four-group condition. This allows a displacement of order two when passing from an involution centralizer in a cover to the centralizer induced on its simple quotient.

**Conclusion.** There are just the following candidates. The descriptions of $x$ are up to conjugacy by the automorphisms of the indicated matrix group.

| $r$ | $J$ | $x$ | $F$ |
|---|---|---|---|
| $5$ | $\mathrm{PSL}_2(16)$ | quadratic field | $\mathrm{PSL}_2(4)$ |
| $7$ | $\mathrm{PSL}_3(4)$ | quadratic field | $\mathrm{PSL}_3(2)$ |

In particular **no inner $x$ is possible**. Without (2) the proof gives the additional candidates $\mathrm{PSL}_2(r^2)$ with $x$ quadratic field, $\mathrm{PSp}_4(q)$ for odd $q$ with $r=q^2$ and $x$ the nonsplit self-adjoint projectivity of §5, and $\mathrm{PSU}_4(2)$ at $r=9$ with $x$ the alternating descent of §4. These additional candidates are outer too. The rank-two symplectic and orthogonal witnesses are interpreted as in [Symplectic §5](../balance/Symplectic.md).

We use [LineBounds](LineBounds.md), which needs only the existence of the section and excludes every other rank or exceptional family. It remains to consider $\mathrm{PSL}_n(q)$, $\mathrm{PSU}_n(q)$ and the two characteristics for the type $B_2$ index. The matrix interpretations and automorphisms used below are proved in [Linear §1](../balance/Linear.md), [Unitary §§1–3](../balance/Unitary.md) and [Symplectic §§1,5](../balance/Symplectic.md). In particular the unitary description includes $n=3$ and $(n,q)=(4,2)$, and we allow the exchange of root lengths in the symplectic four-space at two.

The group $\Delta$ occurs as a nonabelian composition factor of $F$. Under the original assumption any normal $2$-subgroup of $F$ has order at most two, and is trivial for outer $x$, by (1). Indeed the image is normal, intersects $\Delta$ trivially, hence centralizes it. We will also use that the nonabelian composition factors of a subgroup between a normal subgroup and a solvable extension of it are exactly those of that normal subgroup.

## 2. Elementary tests for possible factors

For odd $r$ the odd Sylow subgroups of $\mathrm{PSL}_2(r)$ are abelian and the Sylow $2$-subgroup is dihedral, allowing a four at order four. For the odd defining prime use upper translations, and for the other odd primes use a cyclic split or norm-one torus, of size $(r-1)/2$ or $(r+1)/2$. For the two-part choose the torus of even order and its inverting projectivity in the determinant-one group, given by the signed interchange in split coordinates or field conjugation corrected by a norm minus one in quadratic coordinates. The resulting dihedral subgroup has the full two-part by the order formula. In particular its elementary rank is at most two and its center has order two when the Sylow group is nonabelian.

Here are the resulting tests on the natural factors.

* For a two-space $\mathrm{PSL}_2(s)$, also $\mathrm{PSU}_2(s)$ by the alternating plane times a trace-zero scalar, equality of the simple groups gives $s=r$ for odd $s$ by the order, or $s=4$, $r=5$ for even $s$ by the elementary rank at two and order. For $s=2,3$ these factors are solvable.
* The simple linear and unitary factors of dimension at least three over an odd parameter $s$ have nonabelian odd Sylow subgroups. For linear groups use the unitriangular three-space. For unitary groups use the radical at a singular line in a nondegenerate three-space. Its transverse parameters have central commutator $h(v,w)-h(w,v)$, taking every trace-zero value, as in [Unitary §1](../balance/Unitary.md). These unipotent subgroups inject under scalar projection.
* Over even $s$, linear and unitary dimensions at least four have elementary rank at least four. Use the additive two-by-two rectangular block for linear groups, and all two-by-two Hermitian shears on two hyperbolic pairs for unitary groups. In dimension three the linear group has an elementary group of order $s^2$ by a row of two off-diagonal coordinates. This leaves just $\mathrm{PSL}_3(2)$ of order $168$, requiring $r=7$. In the unitary three-space the Sylow subgroup from the preceding line radical has order $s^3$ with a central subgroup of order $s$, and is nonabelian. For $s\ge4$ it cannot be dihedral. At $s=2$ the projective special group has order $72$, divisible by no order $r(r^2-1)/2$ with $r\ge5$ odd.
* For $\mathrm{PSp}_4(s)$ with odd $s$ the positive subgroup with symmetric upper block is nonabelian of odd order, since conjugation by a nonidentity upper unitriangular two-by-two block can change that symmetric matrix. For $s\ge4$ even, the additive symmetric matrices give rank at least three at two. At $s=2$ the whole order is $720$, allowing only $r=5,9$ by divisibility. Larger symplectic groups in even characteristic have elementary rank at least three by the same shears.

For clarity the simplicity inputs behind these tests are as follows. The linear calculation is [Linear §1](../balance/Linear.md). The arguments for unitary and symplectic groups at odd parameter are [TypeAFactors §2](TypeAFactors.md). In the even unitary case use the primitive action on singular points. Two distinct points are perpendicular or not, with each relation a single orbit on ordered pairs by completing hyperbolic bases. For a nonperpendicular pair correct a determinant on a residual nonsingular line. For a perpendicular pair use the scaling of a hyperbolic pair through one point, whose determinant $a/\bar a$ fills all unit scalars. In Witt index one only the nonperpendicular relation occurs. Otherwise neither relation with equality is an equivalence, by a hyperbolic pair and a common perpendicular singular point, and two perpendicular points and a common nonperpendicular point. The kernel is scalar since each orthonormal coordinate plane contains at least three singular points. The full solvable line radical of [Unitary §1](../balance/Unitary.md) is normal in the point stabilizer. Its conjugates generate since they contain every displayed generator in [B5 Generators §5.1](../../B5/Generators.md). For perfectness, commutation of transverse parameters gives the central transvections. With two hyperbolic pairs, scale their positive coordinates by $\lambda,\lambda^{-1}$ for a generator of the quadratic field units, using inverse conjugates on the partners. This gives the two nontrivial multipliers $\lambda^2,\lambda^{1-s}$ on the short entries and $\lambda$ on the first parameter of the remaining odd-dimensional direction. Thus those groups are in the derived group as well, even for $s=2$. In dimension three with $s>2$ use the scaling $\lambda,\lambda^{s-1},\bar\lambda^{-1}$ on the three coordinates. Its multiplier $\lambda^{2-s}$ on the first parameter is nontrivial. A nontrivial normal subgroup in the faithful primitive group is transitive. Modulo such a subgroup all the conjugate line radicals have the same image, hence the perfect quotient is trivial. In symplectic groups the corresponding primitive action, scalar kernel and generation by transvections are [Symplectic §§1–2](../balance/Symplectic.md). For $s>2$ the long transvections are commutators by scaling. For $s=2$ in dimension at least six use the three-coordinate and short-to-long commutators of [EvenFactors §2](EvenFactors.md).

## 3. Linear and unitary transformations without a form change

Suppose first $J=\mathrm{PSL}_n(q)$. The automorphisms are generated by projective semilinear transformations and inverse transpose, with the latter already included for $n=2$. In the unitary case use projective semilinear isometries on the matrix field of size $q^2$. We treat the cases where a new form arises in §4.

If $x$ is a projectivity it has a representative $A$ with $A^2=dI$. For the unitary group one can take $A$ isometric and $d$ of norm one.

* In even characteristic scale to $A=1+N$, $N^2=0$, $N\ne0$, preserving isometry in the unitary case. For $n=2$ the linear centralizer is soluble by the single Jordan block, so take $n\ge3$. The linear and unitary centralizers have normal $2$-subgroups larger than four. Indeed every projectivity centralizing $x$ centralizes its unique unipotent representative, by comparison of eigenvalues. Put $R=\operatorname{im}N$ and $K=\ker N$. In the linear group the unipotent radical of the flag $R\le K$ is centralized by $A$ because its members are identity on $R$ and on the quotient by $K$. It contains the additive group of all maps from that quotient to $R$, of order $q^{(\dim R)^2}$. For $\dim R=1$ the full radical has order $q^{2n-3}$ by its three off-diagonal blocks. In the unitary case $K=R^\perp$ by self-adjointness. The analogous radical contains all skew-Hermitian shears of order $q^{(\dim R)^2}$ as a group. At $\dim R=1$ use the full line radical of order $q^{2n-3}$, with $n-2$ quadratic-field entries and one extra trace fiber. These subgroups are in the special groups and project faithfully. This contradicts (1a).
* In odd characteristic a split representative has two eigenspaces. Commuting projectivities preserve these up to interchange. For linear groups the nonsolvable factors come from the two special linear groups. In the unitary case the eigenvalues are in the matrix field since every norm-one scalar has a square root there. The two spaces are nondegenerate perpendicular or totally singular duals. In the former case use the two special unitary groups, and in the latter the special linear group in dimension $n/2$ over $q^2$ acting with its inverse adjoint. In the nonsplit linear case use the special linear group of dimension $n/2$ over $q^2$ by the commuting algebra. In each case the displayed special groups occur, since determinant one on the separate blocks, on the paired action or over the quadratic field gives determinant one on the whole space. The remaining factors are solvable by the determinant maps and a possible interchange or quadratic conjugation. This is the calculation of [TypeAFactors §3](TypeAFactors.md), here retaining the small blocks.
* By §2 the only possible odd-parameter factor is the two-space over $q$ or $q^2$. In dimension $n=2$ neither appears at a nonidentity projectivity since the split blocks or the extension dimension are one. In dimensions $n\ge3$ the parameter $r=q$ contradicts the order bound, and $r=q^2$ can only occur at $n=4$, again too small for the host order. Explicitly the linear and unitary orders are
$$
     |J|=q^{n(n-1)/2}\prod_{i=2}^n(q^i-\epsilon^i)/(n,q-\epsilon),
       \qquad \epsilon=1,-1
                                                                    \tag{3}
$$
respectively. For $q\ge3$ they exceed $q^{n^2-1}/(2n)$ since the relative product exceeds $1-\sum_{i\ge2}q^{-i}>1/2$. Thus $2|J|>q^6$ for $n\ge3$ and $2|J|>q^{12}$ for $n=4$. The same formula with the weak lower bound holds at $q=2$, by counting bases or hyperbolic frames as in TypeAFactors §2. In the even unitary count the numbers $a_n,b_n$ of vectors of norm zero and of any specified nonzero norm satisfy $a_n+(q-1)b_n=q^{2n}$ and $a_n-b_n=(-q)^n$ by adjoining one coordinate and using the norm fibers. Counting orthonormal bases gives (3).

For a semilinear involution without graph in the linear case, with nontrivial field part, write $q=s^2$. Scale to square one by the norm map. There is a basis of fixed vectors since $v+xv$ and $a v+\bar a x v$ span $v$ for $a\notin\mathbf F_s$, using this representative of $x$. In this basis a commuting projectivity has a matrix over $\mathbf F_s$ up to scalar by normalizing one entry. The fixed group contains $\mathrm{PSL}_n(s)$ and is contained in $\mathrm{PGL}_n(s)$. By §2 for $n\ge3$ only $n=3,s=2,r=7$ remains. At $n=2$ we get $s=4,r=5$ or $s=r$ odd. When $s$ is even the two small fixed groups are exactly those of §1 since the scalar index at $s=4,n=2$ and $s=2,n=3$ is one.

For odd $s=r$ we have $F=\mathrm{PGL}_2(r)$ since every determinant over $\mathbf F_r$ is a square in $\mathbf F_{r^2}$. Its normal subgroup $\Delta$ is the derived group. We show that every semilinear projectivity on the large field centralizing $U$ centralizes $x$. Represent two generating involutions by traceless matrices $B,C$ over $\mathbf F_r$. They anticommute. Otherwise they lie in the same quadratic algebra with a one-dimensional traceless line and give equal projectivities. Also $I,B,C,BC$ form a basis of the matrix algebra by their different signs under conjugation by $B,C$. Any field automorphism acting on their entries can be corrected by a projectivity over $\mathbf F_r$ to centralize the two projective elements. Indeed the ratios of each transformed square scalar to its original value are squares in $\mathbf F_r$, so rescale the two transformed generators accordingly. Then their multiplication table is identical to the original one. The algebra isomorphism is inner, by applying images of the two-by-two matrix units to a vector in the image of the first diagonal idempotent. The remaining projective centralizer of $U$ is $U$ itself by the same four sign lines. All the resulting transformations commute with the quadratic field map $x$. This contradicts (2), and agrees with the local calculation in [projective 33 §2](../projective/33-fours.md).

## 4. Automorphisms giving a form on the fixed space

For a linear host in dimension at least three the remaining automorphism is inverse transpose twisted by a semilinear form. The involution condition gives a symmetric or alternating form over $q$, or at $q=s^2$ a Hermitian form over the quadratic extension of $s$. In fact the matrix is proportional to its transpose or its conjugate transpose, and the latter proportionality is removed by a scalar with prescribed ratio to its conjugate. A projectivity centralizes the automorphism exactly when it preserves the form up to multiplier. This is [Linear §3](../balance/Linear.md). The Hermitian case gives a special unitary factor in dimension $n$ over $s$ and only solvable quotients beyond it. Section 2 excludes it, including $n=3,s=2$ by order.

For a unitary host the only remaining possibility is the field involution on the matrix entries composed with a linear isometry. A representative $T$ is conjugate-linear with $T^2=dI$ where $d=\bar d$ by commutation with $T$ and $d\bar d=1$ by isometry. Thus $d=1$ or $-1$. Scale to square one, choosing a scalar of norm $d^{-1}$. The fixed vectors span by the preceding field argument. On this basis the Hermitian form becomes symmetric over the small field or a trace-zero scalar times an alternating form in odd characteristic. Indeed its conjugate equals $d$ times itself and it is Hermitian. In characteristic two it is symmetric, possibly alternating. A commuting projectivity is represented on this basis over the small field and is a similitude of the descended form. Conversely all its special isometries, in particular the symplectic group when alternating and the determinant-one orthogonal group in odd characteristic, are in the fixed projective group. See [Unitary §5](../balance/Unitary.md).

For both hosts the remaining analysis is on the resulting form over $\mathbf F_q$ of dimension $n$. Its similitude group modulo the ordinary isometries is abelian, and determinant and scalar corrections give only solvable further factors.

**Odd $q$.** For $n\ge5$ we may use (3) against the prime-to-characteristic order bound on the **fixed** isometry group. To justify that bound through similitudes, the desired nonabelian simple composition factor is a section of the ordinary isometry group. Indeed the projective fixed group is contained in the projective similitudes and the isometry quotient is abelian. Thus by [LineBounds (3)](LineBounds.md)
$$
                     r\le2q^{\lfloor n/2\rfloor}+3 .
$$
But $2|J|>q^{n^2-1}/n>(2q^{\lfloor n/2\rfloor}+3)^6$. For example after division by $q^{6\lfloor n/2\rfloor}$ the lower bound on the middle term at $n=5,q=3$ is $3^{12}/5$, and it increases thereafter. The final factor is at most $(2+3/9)^6$.

In dimension three the orthogonal factor is $\mathrm{PSL}_2(q)$ when nonsolvable by [Linear §3](../balance/Linear.md), so $r=q$ is too small. In dimension four an alternating form gives $\mathrm{PSp}_4(q)$, excluded by §2. For an orthogonal form the only possible simple factors are $\mathrm{PSL}_2(q)$ and $\mathrm{PSL}_2(q^2)$. Here are the two elementary models for this last claim.

* In plus type on the determinant space of two-by-two matrices, the left and inverse right special groups act with kernel the common scalar signs, because an element fixing every matrix fixes the identity and commutes with every matrix. The image has order $q^2(q^2-1)^2/2$.
* In minus type use the Hermitian two-by-two matrices with determinant over the small field. This is a hyperbolic plane and a negative quadratic norm plane. The group $\mathrm{SL}_2(q^2)$ acts by $R\mapsto gR\bar g^{\mathsf T}$ with kernel $\{\pm I\}$. The Hermitian matrices span all matrices over the larger field, and fixing the identity then forces commutation with the entire matrix algebra. The image has order $q^2(q^4-1)/2$.

By the counts in LineBounds §2, each image has index four in the full isometry group. Each lies in the special group since its generators are unipotent of odd order. In the plus case at $q=3$ it is solvable. In all cases the image has index two in the special isometries and is therefore normal there. This suffices since the full special group occurs in the fixed subgroup up to scalar projection. Both possible $r$ are too small by §3.

**Even $q$.** For a nonalternating symmetric bilinear form $B$ use its distinguished vector $v$ with
$$
                      B(w,w)=B(v,w)^2 .
$$
This follows by the inverse square map and nondegeneracy. Its norm is one in odd dimension and zero in even dimension. For instance split off orthogonal norm-one vectors until the residual form is alternating. The sum of those vectors is $v$, and their count has the parity of $n$. Every isometry fixes $v$. Even a similitude is isometric up to a scalar, since squaring is bijective.

For even $n\ge4$, put
$
                     \omega(a,b)=B(a,b)+B(a,v)B(b,v).
$
It is alternating and nondegenerate, since $\omega(a,v)=B(a,v)$ and a radical member would then annihilate $B$. The isometry group of $B$ is precisely the stabilizer of $v$ in this symplectic group. It contains the normal subgroup acting trivially on $v^\perp/\langle v\rangle$ of order $q^{n-1}$. To see the order choose $w$ with $\omega(v,w)=1$ and write $Y=\langle v,w\rangle^\perp$. The transformations fixing $v$ are
$
     w\mapsto w+b+\gamma v,\qquad
     u\mapsto u+\omega(u,b)v\quad(u\in Y)
$
in this kernel, with arbitrary $b\in Y$ and $\gamma\in\mathbf F_q$. They have determinant one and project injectively, giving a normal two-subgroup of $F$ larger than four, contrary to (1a).

For odd $n$ the group on $v^\perp$ is symplectic of dimension $n-1$, with its full action present. An alternating form from the start gives dimension $n$.

Consequently only a symplectic plane or the four-space over two needs checking by §2. The plane requires $n=3,q=4,r=5$, yet the two host orders $20160,62400$ both exceed $|\mathrm{PSL}_2(25)|=7800$. For the four-space over two we have $n=4,5$ and $r=5,9$. At $n=5$ even the lower bound $2^{24}/10$ exceeds $|\mathrm{PSL}_2(81)|$. The linear pair $n=4,q=2$ is omitted by v2. For $\mathrm{PSU}_4(2)$ the host order is $25920$, leaving only $r=9$.

In that case the descended form is alternating, and $F=\mathrm{Sp}_4(2)$ has order $720$. Since $\Delta$ has order $360$, the odd core is trivial. The test for alternating descent of a semilinear isometry $T$ is
$$
                         h(v,Tv)=0\quad\text{for every }v ,
$$
where $h$ is the Hermitian form. This follows on the fixed basis and is preserved under all semilinear isometric conjugations or scalar changes of $T$. If $xu$ is conjugate to $x$ for $u\in U^\#$, restriction to the fixed basis of $x$ therefore gives $\omega(w,uw)=0$ on the symplectic four-space over two, where $\omega$ is the descended form.

There are only fifteen nonidentity involutions satisfying this identity. Indeed writing $u=1+N$, the form $\omega(w,Nz)$ is alternating, hence has even rank. Thus $N$ has rank two and its image is a maximal totally isotropic plane, also its kernel. Each such plane admits one nonzero alternating form on the quotient, determining $N$. There are $15\cdot6/(3\cdot2)=15$ planes by counting independent perpendicular vectors. But the identity is invariant under symplectic conjugation, and any involution in $\Delta$ has $45$ conjugates there. For the latter count diagonalize the traceless involution representative over $\mathbf F_9$. Its projective centralizer in $\mathrm{PSL}_2(9)$ consists of the split torus of order four and its interchanging coset. Thus (2) cannot hold.

## 5. The symplectic four-space

Here $J=\mathrm{PSp}_4(q)$, $q\ge4$, including the type $B_2$ index via [Symplectic §5](../balance/Symplectic.md).

First consider a possible exchange of the two equal-size classes in the Sylow centers in even characteristic. It interchanges the transvections and the alternating rank-two involutions by [Symplectic §1](../balance/Symplectic.md). Group the members of each class by equality of centralizers. For the transvections these groups of parameters correspond to points. A centralizer fixes a vector on the given line and contains all transvections in perpendicular directions, so that line is recovered as the common fixed line. For alternating rank-two involutions the parameter groups correspond to totally isotropic planes. In adapted coordinates the off-identity part maps the quotient onto the plane by an invertible alternating two-by-two coefficient. Commutation within the plane stabilizer is precisely preservation of this coefficient, thus determinant one on the plane independently of the nonzero scalar coefficient. The centralizer contains all transvections on that plane, whose common fixed space is the plane. Consequently the exchange induces a bijection of the points with the totally isotropic planes, equivariant for the subgroup centralized by $x$.

No element of order three can belong to this fixed subgroup. Indeed let $y$ have order three. Its semisimple action fixes different numbers of points and totally isotropic planes, as follows.

* For $q\equiv1\bmod3$ and fixed space of dimension two, the eigenspace dimensions are $2,1,1$, the two nontrivial eigenlines pairing nondegenerately. The point count is $q+3$ and the plane count is $2(q+1)$ by adjoining one of these eigenlines to a line in the fixed plane. With fixed space zero the two dual eigenspaces have dimension two. The counts are $2(q+1)$ and $q+3$ since an invariant isotropic plane is an entire eigenspace or a line and its annihilator.
* For $q\equiv-1\bmod3$ and fixed space of dimension two, the fixed plane and its irreducible complement are nondegenerate, and the only invariant two-spaces. The counts are $q+1$ and zero. With fixed space zero there are no fixed points, but there is an invariant totally isotropic plane. Indeed $v\mapsto\omega(v,yv)$ is quadratic with polar form $\omega$ because $y+y^{-1}=I$ in this characteristic. A nonsingular four-space has a nonzero singular vector by the two-plane calculation of [EvenFactors §2](EvenFactors.md). For such $v$ the span of $v,yv$ is the desired plane.

All contradict the bijection. This excludes exchange since three divides $|\Delta|$. No conjugacy theorem for the exceptional symplectic automorphism has been used.

For the remaining cases $x$ is projectively semilinear by Symplectic §1. If it has field part of order two over $q=s^2$, scale and take a basis of fixed vectors as in §3. The alternating matrix in those coordinates is proportional to one over the subfield, since the semilinear map is a similitude. The fixed projectivities contain $\mathrm{PSp}_4(s)$ and differ only by similitudes, by the same entry normalization. Section 2 leaves $s=2$ and $r=5,9$. But the ambient order $4^4(4^2-1)(4^4-1)=979200$ exceeds both upper bounds. In even characteristic a linear representative scales to $1+N$ as in §3, with totally isotropic image $R$ and kernel $R^\perp$ for $N$. The additive symmetric upper-block shears from the quotient by $R^\perp$ to $R$ are a normal $2$-subgroup of $F$ of order $q^{d(d+1)/2}$ where $d=\dim R\ge1$. For $d=1$ the full symplectic line radical of order $q^3$ calculated in §4 is normal too. It acts identically on the image and on the quotient by the kernel of $N$, hence centralizes $1+N$. This contradicts (1a).

In odd characteristic write $A^2=aI$ and let $\mu$ be the similitude multiplier. The sign
$$
                              \eta=\mu/a=\pm1
$$
is independent of the scalar chosen and invariant under every automorphism conjugation, as all automorphisms are projectively semilinear similitudes in this case. The adjoint of $A$ is $\eta A$. Use [Symplectic §3](../balance/Symplectic.md) for the following decompositions. In each case projective commutation permits an extra index at most two since a representative conjugates $A$ to $\pm A$.

* For split $a$ and $\eta=1$ the fixed blocks are nondegenerate symplectic planes. For split $a$ and $\eta=-1$ they are dual totally isotropic planes. The corresponding groups are products of plane symplectic groups, or a general linear group on one plane with its forced action on the other. Their nonabelian simple factors can only be $\mathrm{PSL}_2(q)$.
* For nonsplit $a$ write $E=\mathbf F_q[\alpha]$ with $\alpha^2=a$ acting as $A$. Exact commuting isometries are the isometries over $E$ of
$$
                  h(v,w)=\omega(v,Aw)+\alpha\omega(v,w)
$$
which is Hermitian for $\eta=-1$ and alternating bilinear for $\eta=1$. Indeed preservation of this form implies preservation of $\omega$ by its $\alpha$ coefficient, and conversely for $E$-linear maps. Thus at negative sign the only candidate is again $\mathrm{PSL}_2(q)$.

The order $q^4(q^2-1)(q^4-1)/2$ of $J$ exceeds $|\mathrm{PSL}_2(q^2)|$, excluding $r=q$ in all these cases. In the remaining nonsplit positive case $\mu=a$ is nonsquare, so $x$ is outer. The fixed group contains $\mathrm{PSL}_2(q^2)$ with index at most two, from the alternating plane over $E$ with scalar signs removed. Therefore $O(F)=1$, $\Delta=\mathrm{PSL}_2(q^2)$, and $r=q^2$. For $u\in U^\#$ a determinant-one plane representative $B$ has $B^2=-I$, since it is nonscalar and gives an involution in this projective group. It commutes with $A$ exactly and has multiplier one on the original space. Thus $AB$ has square $-aI$ and multiplier $a$, changing the invariant sign. This contradicts (2).

## 6. The surviving actions

The two small identifications are [Part III, Chapter 15](../../RankTwo/15-indices.tex): $\mathrm{PSL}_2(4)\simeq A_5\simeq\mathrm{PSL}_2(5)$ and $\mathrm{PSL}_3(2)\simeq\mathrm{PSL}_2(7)$. The host orders are $4080$ and $20160$ respectively, below $7800$ and $58800$. Both cases satisfy even (2) in the abstract formulation here.

For $J=\mathrm{PSL}_2(16)$ take the field map with fixed field $\mathbf F_4$. Use the upper translations with parameters in $\mathbf F_4$ for $U$. An upper translation by $a\in\mathbf F_{16}$ shifts $x$ to $x$ times the translation of parameter $a+a^4$, and commutes with $U$. The trace is onto. In $\mathrm{PSL}_3(4)$ use the four $I+b E_{12}+c E_{13}$ over $\mathbf F_2$. Such matrices over $\mathbf F_4$ centralize the four, and their two traces independently give the two parameters of the required shift. Thus removing these cases needs information beyond (1)–(2).

For the arithmetic interpretation the Lie model field sizes, ranks and matrices are bounded as in v2. The additional matrices here use at most a quadratic extension of the working field, or a subfield obtained by a fixed power. Point and plane tests range over vectors and independent pairs, and the order comparisons are integer products. All claims concern the actual indexed groups or their explicit matrix identifications. The proof makes no assumption on non-Lie presentation tags.
