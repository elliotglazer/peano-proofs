# T15.R, continued. The even quadratic spaces

## 8. The unipotent flag

Continue [Roots §§1–4](Roots.md). We are left with $S=\Omega(M)=O(M)'$ for an even-dimensional nonsingular quadratic space $(M,Q)$ of dimension $n\ge8$ over $k=\mathbf F_q$, $q=2^f$. Write $B$ for its polar form. The scalar center is trivial. We have $x=1+N$ a linear isometry acting by conjugation on $S$, with $N\ne0$ and $N^2=0$. The square root $y$ is a semilinear isometry and $D\le\operatorname{Aut}(S)$ has unique involution $x$ and is normalized by $C_S(x)$. Only $y$ and $x$ need be represented as semilinear isometries. Faithfulness and the conjugation step for the split eight-space were addressed in [Roots §3](Roots.md).

Set $R=NM$, $r=\dim R$ and $A=\{v\in R:Q(v)=0\}$. We have
$$
 R^\perp=\ker N,\qquad R\le R^\perp,\qquad Q(Nv)=B(v,Nv)
$$
by self-adjointness of $N$ and the isometry equation. Thus $\sqrt Q$ is linear on $R$ and $a=\dim A$ is $r$ or $r-1$. The transformation $y$ preserves this entire flag.

For $a>0$ split $M=A+W+A'$ as vector spaces, with $A'$ totally singular dual to $A$ and $W$ perpendicular to both, identified with $A^\perp/A$. Use the unipotent subgroup $U$ acting trivially on the successive factors of $0<A<A^\perp<M$, allowing $W=0$. It has a central subgroup $T$ of upper-right blocks $A'\to A$ given by alternating matrices. In characteristic two this means symmetric with zero diagonal. Modulo $T$ its additive coordinate is a map $C:A'\to W$. In particular
$$
 U/T\simeq A\otimes W,\qquad u^2\ \text{has block } C^{\mathsf T}J C,
 \tag{8.1}
$$
where $J$ is the polar matrix on $W$.

Indeed an upper unipotent matrix with $(2,3)$ block $C$ must have $(1,2)$ block $C^{\mathsf T}J$ by polar preservation. When $C=0$, preservation of $Q$ is precisely alternation of the $(1,3)$ block. Every $C$ occurs and $U\le S$. To see this use the transformations
$$
 t_e(z)v=v+B(e,v)z+B(z,v)e+Q(z)B(e,v)e
 \qquad(0\ne e\in A,\ z\in A^\perp)
$$
of [OrthogonalGeometry §1](../../HighRank/balance/OrthogonalGeometry.md), belonging to the derived group by [B5 Orthogonal §1](../../B5/Orthogonal.md). Their coordinate modulo $T$ is $e\otimes(z+A)$, and taking $z$ in $A$ supplies the alternating matrices spanning $T$. Their parameters add for fixed $e$ with kernel $ke$. Block multiplication now gives (8.1). On $U/T$ the semilinear action is the tensor action on $A,W$, by the polar pairing. On $T$ it is the exterior-square action on $A$.

## 9. Singular image

Let $A=R$. Then $x\in T$ with invertible alternating block $X$, and $U\le C_S(x)$. We have $D\cap U=\langle x\rangle$. Otherwise take $u\in D\cap U$ squaring to $x$. By (8.1) its $C$ is injective. Choose a nontrivial rank-one transvection $g$ on $A$ preserving $X$ by congruence, for instance one preserving the alternating form with matrix $X^{-1}$. Extend it by identity on $W$ and by inverse transpose on $A'$. It belongs to $S$ by the elementary determinant-one operations of [B5 Orthogonal §1](../../B5/Orthogonal.md) in an adapted hyperbolic frame. It centralizes $x$. The commutator with $u$ now has nonzero rank-one coordinate modulo $T$, from composing $C$ with a rank-one difference on $A'$. Its square is one by alternation in (8.1). This gives a second involution in $D$.

Thus $[U,y]\le\langle x\rangle$. If $W\ne0$, then $y$ acts trivially on $A\otimes W$. Testing nonzero pure tensors and scalar multiples kills the field change and gives inverse scalars on the two factors. Since $y^2=x$ fixes $A$, the scalar there is one. The remaining diagonal block on $A'$ is dual, so $y\in U$, impossible.

If $W=0$, $r=n/2\ge4$. On $T=\bigwedge^2 A$ the action is trivial modulo $\{0,X\}$. For $q>2$, compare a nonzero simple wedge and its multiples by scalars different from zero and one. Its matrix has rank two and is independent of $X$, so coefficient comparison forces the field change to be trivial and that wedge fixed. Fixing all simple wedges preserves every plane and therefore every line of $A$. The action is scalar, hence identity by squaring. For $q=2$, the linear action of $y$ on $A$ squares to one, so the fixed subspace has dimension at least $r/2$. If $v$ is moved with difference $d$, take a fixed vector $w$ independent of $d$. The difference on $v\wedge w$ is $d\wedge w$, of rank two, impossible. Again $y\in U$.

## 10. Nonsingular image with $a>0$

Now $r=a+1$. Write $kw=R/A$ in $W$, with $Q(w)\ne0$, and put $W_0=w^\perp=R^\perp/A$ in $W$. We have $x\notin T$ since its image after subtracting identity has dimension greater than $a$. Use
$$
 U_0=\langle t_e(z):0\ne e\in A,\ z\in R^\perp\rangle.
$$
This is contained in $C_S(x)$, since $x$ fixes both parameters, and is normalized by $y$. It contains $T$ and maps onto $A\otimes W_0$. As every square in $U_0$ lies in $T$, $D\cap U_0\le\langle x\rangle$. In particular $y$ centralizes $T$. If $x\in U_0$ its coordinate modulo $T$ belongs to $A\otimes kw$, by the definition of $R$.

When $W_0/kw\ne0$, the action of $y$ on $A\otimes(W_0/kw)$ is consequently trivial. Thus it is linear, fixes $A$ pointwise by squaring, and acts trivially on $W_0/kw$. It fixes all of $W_0$ in $W$ since adding a nonzero multiple of $w$ to a vector perpendicular to $w$ changes its norm. If $W_0/kw=0$ then $\dim W=2$ and $a=(n-2)/2\ge3$. Centralization of $T$ now gives the same conclusion. Indeed scalar multiples of a simple wedge fix the field part, intersections of planes give every line in $A$, the scalar on $A$ is one by squaring, and the nonsingular line $kw=W_0$ in $W$ is fixed pointwise by the isometry condition.

Suppose $a\ge2$. Choose $z\in R$ lifting $w$. Then $yz=z+h$ with $h\in A$. For $e\in A^\#$ the displacement of $t_e(z)$ by $y$ or its inverse is $t_e(h)$, up to replacing $h$ by its negative, which is immaterial. It belongs to $D\cap T=1$. Hence $h\in ke$ for every such $e$, giving $h=0$. Thus $y$ fixes $R$ pointwise. On $W$ its difference from identity has image at most $kw$, by taking perpendiculars to the fixed $W_0$. Consequently $(y-1)A^\perp\le R$ and $(y-1)^2 A^\perp=0$. This would put $A^\perp$ in $\ker(x-1)=R^\perp$, a contradiction.

Suppose instead $A=ke$. On $W$ the isometry induced by $y$ fixes $w^\perp$ pointwise, so is identity or the symmetry
$$
 s_w(v)=v+\frac{B(w,v)}{Q(w)}w .
$$
This follows by substituting $v+c B(w,v)w$ in the norm equation. Thus $y=t_e(d)h$ with $d\in W$ and $h$ one of these two operations extended by identity on $A+A'$. Indeed the remaining upper unipotent group is the abelian point group $U$. We need $h=s_w$ and $B(w,d)\ne0$ since $y^2=x\ne1$. In particular $x=t_e(cw)$ for nonzero $c$.

The perpendicular complement of $\langle w,d\rangle$ in $W$ is nonsingular of dimension $n-4\ge4$, so contains a nonzero singular vector $v$. To see existence split off two nonsingular polar planes, choose a vector of norm one in each by scaling, and add. The isometry $g=t_v(w)$ supported on $W$ lies in $S$ and fixes $w$, hence commutes with $x$ and $h$. Its displacement of $y$ gives $t_e(gd-d)$ or its inverse in $D\cap U$. But $gd-d=B(w,d)v$ is nonzero and outside $kw$, contradicting the unique involution condition.

## 11. A symmetry

If $a=0$, $x$ is a symmetry $s_z$ for a nonsingular $z$, by $Q(Nv)=B(v,Nv)$. Scale to $Q(z)=1$. Use the semilinear isometries centralizing $x$, all fixing $z$. Their action on $W=z^\perp/kz$ is by semilinear symplectic maps with kernel $\langle x\rangle$. Indeed a kernel element has trivial field change by testing multiples in $W$, and fixes $z^\perp$ pointwise since each coset modulo $kz$ has a unique representative of any prescribed norm. A polar partner of $z$ can differ only by $c z$ and $c^2+c=0$.

The image of $C_S(x)$ is the full symplectic group $P$ of $W$. For any nonzero direction take its singular lift $e$ and use $t_e(bz)$ for all $b$, giving every transvection parameter by squaring. These generate by [Symplectic §2](../../HighRank/balance/Symplectic.md). The group $P$ is simple. In detail its faithful line action is primitive by the two stabilizer orbits of perpendicular and nonperpendicular other lines. The normal abelian transvection subgroup in a line stabilizer has conjugates generating $P$, so a nontrivial normal subgroup, being transitive, has abelian quotient. Perfection follows as in [EvenFactors §2](../../HighRank/outer/EvenFactors.md), valid here since there are at least three pairs. Three distinct indices express each short elementary direction as a commutator. A transvection into the sum of perpendicular basis directions is a product of the two corresponding long transvections with the same parameter and a short element. All nonidentity transvections are conjugate by basis changes and square scaling. The common image in the abelianization is therefore its own square, proving perfection.

Let $D_0$ be the intersection of $D$ with this semilinear centralizer and let $D_1$ be its image on $W$. It is normalized by $P$. If $D_1\cap P=P$, use an elementary abelian eight of transvections on three independent perpendicular coordinates. Its preimage in $D_0$ has kernel $\langle x\rangle$ and every element outside that kernel squares to $x$ by uniqueness. This is impossible. Lifts of any two independent elements have commutator $x$, by squaring their product. Commuting one lift with the product of two others from a basis then gives $x^2=1$ instead of $x$, by centrality of the commutators. Hence $D_1\cap P=1$. As $P$ is normal in the semilinear symplectic group we have $[D_1,P]=1$. Centralizing all transvections fixes all directions and parameters and gives identity on $W$. Thus $y$ lies in the order-two kernel, impossible.

This completes (R), and hence Theorem R, for all the stated ranges.

## 12. Internal size bounds and use of the catalogue

Use the convention of [I.1, lists and traces](../../OddOrder/01-arithmetic.tex). For a group table of size $N_0$, all subgroups of the original table and its sections can be tested on $2^{N_0}$ masks per table, and conjugations on at most $N_0$ elements. The automorphism group of a section has size at most $N_0^{N_0}$. Its subgroups may again be searched by masks on this larger list. The auxiliary extension in [§2](Roots.md) has size at most $2N_0$. Every use of III.1 is on such a finite table, with no use of a catalogue hypothesis in that theorem.

In an application to B5 the witness of $S_t\le X_t$ may be taken on the preimage in $H_t$ modulo $O(H_t)$, whose upper subgroup is proper since $t$ is noncentral. For the first six Lie indices of [v2, four tags](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590) and [its exact ranges](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4144-L4154), use the input multiplication-preserving list and [B5 Generators §§2,3,5](../../B5/Generators.md), [B5 Orthogonal §§1–2](../../B5/Orthogonal.md) and [Symplectic §5](../../HighRank/balance/Symplectic.md) to identify $H'/Z(H')$ with the stated matrix model. The symplectic model in characteristic two comes from row 2, with the odd-dimensional polar radical removed. Row 3 has odd characteristic only. For row 1 the coefficient field has order $q^2$. Row 4 or 5 gives the derived even-dimensional quadratic group. These identifications are on the quotient and give no assumption about an action of the original $G$ on a natural space.

Here $q\le\max(3,N_0)$ and the varied rank is at most $\max(4,2N_0)$. In the proof on the resulting classical space, dimension is at most $2\max(4,2N_0)+2$, and coefficient field size at most $\max(3,N_0)^2$. Matrix lists of dimension $d$ over a field of size $b$ use at most $b^{d^2}$ entries, spaces can be represented by lists of spanning vectors or masks on $b^d$ vectors, and semilinear maps by a field map and a matrix. Corrections, adapted bases and invariant Sylow groups can all be selected by these finite searches. The dimensions decrease in the basis constructions, with at most $d$ strict steps. All applications of the model calculations use the fixed witness and the finite bounds in the indicated sources. No search for certificates of an unknown group is used. The conclusion for $|Q_t|_2\ge4$ is exclusion, so no output map for $G$ is required in that subcase.
