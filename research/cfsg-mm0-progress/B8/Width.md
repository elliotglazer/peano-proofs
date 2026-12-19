# The prime at width four

**Paper theorem for B8.** In the setting of [v2 §§5–6 and 30](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex), suppose $G$ has characteristic two type, $e(G)\ge4$ and a witness $M,B$ of the [GF(2) alternative](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean). Thus $M$ is a maximal 2-local, $Q=O_2(M)$ has every characteristic abelian subgroup cyclic, and $B\le M$ is elementary abelian of order $3^{e_3}$, where $e_p$ is the largest $p$-rank of any 2-local. Suppose $Q$ is extraspecial of order $2^{1+2w}$.

1. $w\ge4$. At $w=4$, $e_3=e(G)=4$ and **every other odd** $p$ **has** $e_p\le3$.
2. At $w=4$, $Q$ is the central product of four quaternion groups of order 8. The four coordinate subgroups of $B$ rotate the corresponding quaternion axes independently. Put $Z(Q)=\langle z\rangle$. Then $M=C_G(z)$ and $C_M(B)=\langle z\rangle\times B$. Moreover $C_G(B)/B$ has an abelian odd normal subgroup of index two on which the image of $z$ acts by inversion.

The first part rules out the potential action of $7^4$ on twelve generators. It does not rely on a list of simple groups or on the odd-order theorem. The [source lower bound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/GorensteinLyons/SteinbergBKGF2ExtraspecialWidthFour.lean) stops at $w\ge4$ and $e_3\le w$. Here the new constraint at equality is useful before the weak closure and reducibility tests of the [source cases](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean).

## 1. Linear actions and local witnesses

For a finite 2-group $U$ put $\Phi(U)=U^2[U,U]$ and $d(U)=\dim_{\mathbf F_2}U/\Phi(U)$. A tuple generating modulo $\Phi(U)$ generates $U$ since each maximal proper subgroup is normal of index two by the normalizer condition. In particular $d(U)$ is the minimum generator number. The kernel on this quotient in $\operatorname{Aut}(U)$ acts freely on all lifts of a fixed ordered basis. There are a power of two such lifts, so this kernel is a 2-group.

Let $H$ be any 2-local in $G$ and $U=O_2(H)$. Since $C_H(U)\le U$, the kernel of $H$ on $U/\Phi(U)$ is exactly $U$. Indeed it contains $U$ and is a normal 2-group by the preceding fact. An elementary abelian $p$-group $A\le H$ of rank $k$ for odd $p$ therefore acts faithfully on $U/\Phi(U)$. Write $f=\operatorname{ord}_p(2)$. Then
$$
                          kf\le d(U).                                      \tag{1}
$$
To see this, split $X^p-1$ over a finite extension of $\mathbf F_2$. The matrices are simultaneously diagonalizable, by separability and restriction to invariant eigenspaces. Choose a primitive $p$th root and write the eigencharacters additively as linear functionals on $A$ over $\mathbf F_p$. Frobenius doubles each functional, and sends its entire eigenspace bijectively to the doubled eigenspace. Every nonzero orbit has size $f$. Its members span one line in the dual. Faithfulness requires $k$ independent lines. Equality in (1) forces exactly $k$ such orbits on independent lines, each eigenspace of dimension one, with no trivial part.

For the given maximal 2-local $M$, the unique involution $z$ in $Z(Q)$ is central in $M$. This holds also when $Q$ is of symplectic type without the extraspecial assumption because $Z(Q)$ is cyclic. Maximality gives $M=C_G(z)$. A Sylow 2-subgroup $S$ of $M$ has $Z(S)\le C_M(Q)\le Q$, so $z$ is its only central involution. Hence $N_G(S)\le M$ and $S$ is Sylow in $G$ by the normalizer condition.

Return to the extraspecial case. The quotient $V=Q/\langle z\rangle$ has a nonsingular quadratic form $q$ given by squares, with polar form given by commutators. We identify $1,z$ with $0,1$ in values of the form. Here nonsingularity means the alternating polar form $(\, ,\, )$ has trivial radical, as follows from the definition of the center. Thus
$$
                        M/Q\hookrightarrow O(V,q).                          \tag{2}
$$
Indeed an automorphism acting trivially on $V$ multiplies each lift by a bit in the center, giving a linear functional. Every functional is given by commutation with some element of $Q$ by nonsingularity. After removing that inner action, the kernel lies in $C_M(Q)\le Q$. Equation (1) for $B$ in $M$ gives $e_3\le w$.

## 2. Bounds for subgroups of small binary orthogonal groups

Let $J$ be a 2-subgroup of an orthogonal group on a nonsingular $2m$-space $V$ over $\mathbf F_2$. For a $J$-invariant subspace $T$ put
$$
 c_J(T)=\dim T/[T,J],\qquad [T,J]=\langle gt-t:g\in J,t\in T\rangle ,
 \qquad h(J)=\max_T c_J(T).
$$
We give the details of the small bounds since a bound on the order of a Sylow subgroup alone loses the equality case.

When $m\ge2$ there is a nonzero singular vector $e$ fixed by $J$. The number of zeros of $q$ is even since the sum of the polynomial $1+q$ on the binary space vanishes modulo two, term by term, in more than two dimensions. The number of nonzero zeros is odd. Use orbit parity. Choose $f$ singular with $(e,f)=1$ by adding $q(f)e$ to an initial dual vector. Write $W=\langle e,f\rangle^\perp$. The stabilizer of $e$ is $W\rtimes O(W)$, with the normal subgroup given by
$$
 n_a(t e+u+s f)=(t+(a,u)+s q(a))e+(u+s a)+s f \qquad(a,u\in W).
                                                                          \tag{3}
$$
In fact $n_a n_b=n_{a+b}$ and each preserves $q$. An isometry fixing $e$ sends $f$ to $f+a+q(a)e$ for some $a$, and the residual isometry fixing $e,f$ preserves $W$. Let $K$ be the image of $J$ in $O(W)$ and $A=\{a:n_a\in J\}$. This is a $K$-invariant subspace. The contribution of $J\cap W$ to $J/\Phi(J)$ is a quotient of $A/[A,K]$. Consequently
$$
                              d(J)\le d(K)+c_K(A).                          \tag{4}
$$

Here are two useful estimates on a binary orthogonal $m'$-space. For nontrivial $K$, $h(K)\le m'-1$. If $d(K)\ge2$, then $h(K)\le m'-2$. Otherwise either $K$ fixes a hyperplane pointwise, or $[V,K]$ has dimension at most one so that its orthogonal complement is fixed pointwise. An isometry fixing a hyperplane pointwise sends one extra vector to itself plus an element of the perpendicular line. The order of this pointwise stabilizer is at most two.

In dimension two $d(J)\le1$ since $|\mathrm{GL}_2(2)|=6$. In dimension four, (4) gives $d(J)\le2$, using $c_K(A)\le1$ for $K\ne1$. In dimension six it gives $d(J)\le4$, since the image in dimension four has generator number $b=0,1,2$ and $h(K)\le4-b$.

**Six-dimensional equality.** If $V$ has dimension six, $d(J)=4$ and $c_J(T)=4$, then there is a singular vector $v$ such that $T=v^\perp$ and $J$ is the full elementary kernel (3) at $v$, of order 16. Its only nonzero fixed vector is $v$.

First, a group fixing a four-space pointwise has order less than 16. If the space is nonsingular, it acts faithfully on a complementary two-space. Otherwise the radical has dimension two. The perpendicular two-space $D$ is then contained in the four-space, which is $D^\perp$. Each such isometry differs from the identity by a map $V/D^\perp\to D$, symmetric under the pairing by polar-form preservation. There are at most $2^3$ such maps. This rules out $\dim T=4$, and also $\dim T=6$ by taking the orthogonal complement of $[V,J]$.

For $\dim T=5$, write $T=v^\perp$ and $[T,J]=\langle u\rangle$. If $u\ne v$, the transformations on $T$ have form $t\mapsto t+\lambda(t)u$. Preservation of the polar form gives $\lambda(t)(s,u)=\lambda(s)(t,u)$ for $s,t\in T$. Since $(\cdot,u)$ is nonzero on $T$, there are only two possible $\lambda$. The kernel on $T$ has size at most two, an impossibility. Thus $u=v$ and $q(v)=0$, since otherwise adding $v$ to a member of $T$ changes its quadratic value. Now $J$ fixes $v$ and acts trivially on $v^\perp/\langle v\rangle$, so lies in the kernel (3), whose order is 16. Its generator number gives equality. Formula (3) shows that its common fixed space is $\langle v\rangle$.

## 3. Two bounds in dimension eight

For $\dim V=8$ we have
$$
                  d(J)\le8,\qquad d(J)+c_J(T)\le12.                        \tag{5}
$$
Use (3) and write $b=d(K)\le4$. For $b=0,1,2,3,4$, the respective bounds on $h(K)$ are $6,5,4,4,4$. This gives the first inequality by (4). In case $d(J)=8$ we must have $b=4$, $c_K(A)=4$. By six-dimensional equality $A=v^\perp$ inside $W$ and $K$ is the full kernel at $v$. Then
$$
 |J|=2^9,\qquad J'=\Phi(J)=\langle n_v\rangle .
$$
Indeed $|\Phi(J)|=2$ and $[A,K]=\langle v\rangle$. This derived subgroup is central. The commutator form on $J/\Phi(J)$ has rank **eight**. The four-space $A/\langle v\rangle$ is totally isotropic for it and pairs perfectly with the quotient $K$. In (3) at $v$ an element of $K$ with parameter $u$ acts on $v^\perp$ by adding $(u,t)v$ to $t$, giving precisely this perfect pairing. No splitting of $J$ was assumed.

For the second bound let $T_0$ be the image of $T\cap e^\perp$ in $W$, let $i=\dim(T\cap\langle e\rangle)$, and $j=\dim T/(T\cap e^\perp)$. Put $\delta=1$ if $(A,T_0)\ne0$ and zero otherwise. When $\delta=1$, (3) puts $e$ in $[T,J]$.

* For $j=1$, the image of $[T,J]$ in $W$ contains $A$, by applying (3) to a vector with $f$ coefficient one. Hence $d(J)+c_J(T)\le b+\dim T_0+i+1-\delta\le12$. Equality would require $b=4$, $\dim T_0=6$, $i=1$ and $\delta=0$, so $A=0$. In that case $c_J(T)\le 2+h(K)\le6$ by projecting $[T\cap e^\perp,J]$ to $[T_0,K]$, contradicting equality.
* For $j=0$ and $\delta=0$, $\dim A+\dim T_0\le6$ by nonsingularity on $W$, giving $d(J)+c_J(T)\le b+7\le11$.
* For $j=0$ and $\delta=1$, we have $i=1$ and $c_J(T)\le c_K(T_0)$. Thus the sum is at most $b+2h(K)$, at most 12. Equality requires either $K=1$ and $A=T_0=W$, or $b=4$ with $c_K(A)=c_K(T_0)=4$. In the second case the unique nonzero fixed vector of $K$ gives $A=T_0=v^\perp$ in $W$, and $d(J)=8$.

This proves (5) and records all the equality data needed below.

## 4. Generator numbers inside the given Sylow subgroup

Every 2-subgroup of $G$ can be conjugated into $S\le M$. For $U\le S$ put $J=UQ/Q$ and let $T$ be the image of $U\cap Q$ in $V=Q/Z(Q)$. The action in (2) gives
$$
                      d(U)\le d(J)+c_J(T)+\epsilon ,                       \tag{6}
$$
where $\epsilon=0$ if $U\cap Q$ is nonabelian, and otherwise $\epsilon\le1$. Indeed the image in $U/\Phi(U)$ of $U\cap Q$ contributes through the coinvariants of $T$, with at most one extra central bit. When $U\cap Q$ is nonabelian that central bit is a commutator. When it is abelian, $T$ is totally isotropic for the polar form and $\dim T\le w$.

If $w\le3$, the estimates through dimension six give $d(U)\le10$ in all cases. Choose an odd $p$ with $e_p\ge4$ and use (1) for the core of the corresponding 2-local. For $p\ne3$, $f\ge3$ and $d(U)\ge12$, impossible. For $p=3$, $e_3\le w$ is impossible. Hence $w\ge4$.

Suppose $w=4$. If $U\cap Q$ is nonabelian, (5) gives $d(U)\le12$. At equality either $K=1$, $A=T_0=W$, so $|U|\le 2^{6+7+1}=2^{14}$, or $d(J)=8$, $\dim T=6$ and $|U|\le2^{9+6+1}=2^{16}$.

If $U\cap Q$ is abelian, $c_J(T)\le4$. For $c_J(T)\le3$ equation (6) gives $d(U)\le12$, and equality requires $d(J)=8$ so $|U|\le2^{9+4+1}=2^{14}$. Such a $U$ is nonabelian by its quotient $J$. For $c_J(T)=4$, $J$ fixes the whole maximal totally isotropic four-space $T$ pointwise. Choose a basis $e_i$ of $T$ and polar dual lifts $f_i$. As in §2, a pointwise stabilizer element adds $\sum_i s_{ij}e_i$ to $f_j$, with symmetric $4\times4$ coefficient matrix. Preservation of $q$ requires
$$
                         s_{jj}=\sum_i s_{ij}q(e_i).
$$
If $q$ vanishes on $T$, there are at most $2^6$ such elements. Otherwise choose $q(e_1)=1$ and $q(e_i)=0$ for $i>1$, possible because the restriction is linear. There are at most $2^7$ elements. Thus $|U|\le2^{12}$, and equality of $d(U)$ with 12 would require $q|_T\ne0$ and $U$ elementary abelian. A lift of $e_1$ has order four, impossible.

In summary, $d(U)\le12$. If $d(U)=12$, then $U$ is nonabelian, $|U|\le2^{16}$, and either $|U|\le2^{14}$ or $U$ surjects onto the group $J$ of §3 having commutator form of rank eight.

## 5. Eliminating the last prime

Suppose a 2-local $H$ contains an elementary abelian $p$-group $E$ of rank at least four for $p\ne2,3$. Conjugate $U=O_2(H)$ into $S$ along with its action. By (1) and §4 we have $d(U)=12$, rank exactly four and $f=3$, hence $p=7$. Write
$$
 P=U/\Phi(U),\qquad L=U'/([U',U](U')^2).
$$
This $L$ is a nonzero elementary abelian 2-group. Indeed $U'\ne1$, so $U'/\Phi(U')$ is nonzero and its dual has a nonzero $U$-fixed functional by parity. That functional factors through $L$. We have $\dim L\le4$ by the order bound on $U$ and $U'\le\Phi(U)$. The commutator map induces a surjective $E$-equivariant linear map
$$
                           \Lambda^2 P\longrightarrow L.                   \tag{7}
$$
Bilinearity follows since commutators are central of exponent at most two in the quotient by the denominator defining $L$, and hence squares there are central.

Over $\mathbf F_8$, the weights of $P$ are four independent triples $\{\lambda_i,2\lambda_i,4\lambda_i\}$ by equality in (1), meaning that the four $\lambda_i$ form a basis. In $\Lambda^2 P$ the sums of two different weights are nonzero and all distinct. Within one triple the coefficients are $3,5,6$ on its basis vector. Across two triples the two supports and coefficients determine the pair. Hence all orbits have size three, and $L$ has dimension three by (7). The case $|U|\le2^{14}$ is excluded as it would give $\dim L\le2$.

In the other case, the three weights of $L$ involve at most two of the four indices. All weight lines in the remaining triples are in the radical of the alternating map to $L$ after scalar extension, since no sum involving them can be a surviving weight. Thus any scalar-valued form obtained from (7) has rank at most six. But $U\to J$ from §4 induces a surjection $P\to J/\Phi(J)$, and the map $U'\to J'$ factors through $L$, since $J'$ is central of order two. Composing (7) with this functional yields the pullback of the rank-eight form of §3. Its rank is eight by surjectivity and unchanged by scalar extension. This contradiction proves $e_p\le3$ for $p\ne2,3$. Now $e(G)\ge4$ and $e_3\le4$ prove $e(G)=e_3=4$.

## 6. Quaternion coordinates

Equality in (1) for $B$ on $V$ gives four irreducible planes over $\mathbf F_2$. For example the conjugate pairs of weight spaces over $\mathbf F_4$ descend by taking fixed vectors of coordinate Frobenius. For an eigenvector $v$ and its conjugate $\bar v$, the two vectors $v+\bar v$ and $\omega v+\bar\omega\bar v$ are fixed and independent for $\omega\in\mathbf F_4-\mathbf F_2$. The planes are pairwise orthogonal because the invariant polar form pairs only opposite weights. Each plane is nonsingular. All three of its nonzero vectors have equal quadratic value by the rotation of order three, necessarily one by nonsingularity. Thus each inverse image in $Q$ is quaternion of order eight, and the four commute pairwise and generate $Q$ with their common center identified. The kernel on each plane acts trivially on its entire inverse image by oddness and the kernel argument of §1.

In $O(V)$ the centralizer of $B$ is $B$. A commuting operator respects every weight space and hence each plane, and on a plane the centralizer of a 3-cycle in $\mathrm{GL}_2(2)$ is the group of three rotations. All four independent rotations occur. By (2), $C_M(B)$ therefore lies in $QB$. The common fixed space in $Q/Z(Q)$ is zero, giving $C_M(B)=\langle z\rangle\times B$.

Put $D=C_G(B)$. Since $C_D(z)=\langle z\rangle\times B$, the subgroup $\langle z\rangle$ is Sylow in $D$ by the normalizer condition. The sign of the regular action of $D$ is negative on $z$ by oddness of $|D|/2$. Its kernel $R$ is odd of index two, containing $B$. Conjugation by $z$ on $R/B$ has no nonidentity fixed point, since a fixed coset of odd size has a fixed representative in $R$, hence in $B$. An involutory automorphism $\alpha$ of a finite group with no nontrivial fixed points inverts every element. Indeed $x\mapsto x^{-1}\alpha(x)$ is injective by cancellation and therefore onto, and $\alpha$ inverts each such value. Inversion being an automorphism implies commutativity. This proves the second assertion.

## 7. Induction strength

All arguments are for finite tables. A vector space of dimension $m$ over $q$ uses at most $q^m$ labels, its subspaces can be compared on finite masks, and actions are finite arrays. For the splitting field in §1 take an irreducible divisor of $1+X+\cdots+X^{p-1}$ by minimizing positive degree among monic nonconstant divisors, testing coefficient lists through degree $p-1$. Euclidean division proves that the quotient is a field of at most $2^{p-1}$ elements. The residue of $X$ has order $p$, so its powers give all necessary roots. For $p=7$ the irreducible cubic $X^3+X+1$ suffices. Invariant eigenspaces are found by row reduction with a bounded pivot search. The generator and fixed-space arguments use group orders, masks, dimension, orders of maps of finite sets and lists of commutators. The action tests on the original tables use at most the input order for $k,p$ and the dimension of any initial 2-section. Even a scan of all matrices and subspaces uses a fixed composition of primitive recursive bounds. All rank and generation inductions admit the trace convention of §2 of the manuscript. The argument is a proposed paper proof in $I\Sigma_1$, with no MM0 derivation or recognition of the ambient simple group.
