# Odd quotient of a strongly 3-embedded subgroup

The following theorem uses the Odd Order volume and elementary finite-group arguments. It applies both to the ambient strong alternative and to the *smaller* simple group in [Maximal, (3)](Maximal.md). It needs no catalogue or characteristic-two assumption.

**Theorem.** Let $G$ be a finite perfect group of 3-rank at most three. Suppose $H<G$ is strongly 3-embedded and
$$
                     D=H/O_{3'}(H)\text{ has odd order}.              \tag{1}
$$
In particular (1) holds if $H$ has a normal Sylow 2-subgroup. Then $r_3(G)=3$, and, writing $P$ for a Sylow 3-subgroup identified with its image in $D$, precisely one of these shapes occurs.

* $P\cong(C_{3^a})^3$ for some $a\ge1$, $D=P\rtimes C_{13}$, and $C_{13}$ is irreducible on $\Omega_1(P)$. The action on $P\setminus\{1\}$ is fixed-point-free.
* $P$ is extraspecial of order $3^5$ and exponent three, $D=P\rtimes C_5$, and $C_5$ centralizes $Z(P)$ and acts irreducibly on $P/Z(P)$.

All conjugations between subgroups of $P$ in $G$ are induced on $P$ by $D$. In the second case the elements of $Z(P)$ have no other conjugate in $P$.

We give the proof, including the restrictions on 3-group automorphisms and on the exponent of the center. The theorem leaves both shapes to be excluded in the B7 hypotheses.

## 1. The odd solvable action

Let $K=O_{3'}(H)$. A Sylow 3-subgroup $P$ of $H$ is Sylow in $G$ by strong embedding and the normalizer condition. The map $P\to D$ is an isomorphism onto a Sylow of $D$.

There is no nontrivial homomorphism $\lambda:H\to C_3$. Use transfer to $C_3$ with the factor $\lambda$ on $H$. For any nonidentity $x\in P$, the coset $H$ is the only fixed coset of $\langle x\rangle$ on $H\backslash G$. In fact every other orbit is free since the stabilizer of any other point is a subgroup of $H\cap H^g$ for $g\notin H$. The cycle factors there evaluate to $\lambda(1)$, and the $H$ factor to $\lambda(x)$. Perfection therefore makes $\lambda$ trivial on $P$, so trivial on $H$. Hence $D$ also has no quotient of order three.

By Odd Order, $D$ is solvable. It has trivial $3'$-core. Thus $R=O_3(D)$ is nontrivial and $C_D(R)\le R$, by the self-centralization of the Fitting subgroup in [I, Chapter 2](../../OddOrder/02-solvable.tex). Since $D$ has no quotient of order three, $D>R$. Take a prime $r\ne3$ dividing $|D|$ and $\alpha\in D$ of order $r$. Then $r$ is odd and $\alpha$ acts nontrivially on $R$.

## 2. A minimal subgroup moved by $\alpha$

Choose a least-order $\alpha$-invariant subgroup $U\le R$ moved nontrivially. Then $\alpha$ centralizes $\Phi(U)$ pointwise. Its action on $U/\Phi(U)$ is nontrivial by the Frattini automorphism test [I, Chapter 2](../../OddOrder/02-solvable.tex). That action is irreducible. Indeed a nontrivial irreducible summand lifts to an $\alpha$-invariant subgroup on which $\alpha$ acts nontrivially, so the summand is the whole space. Existence follows by splitting the separable polynomial $X^r-1$ into irreducible factors over $\mathbf F_3$ and decomposing the cyclic action.

It follows that $[U,\alpha]=U$, since the image of this subgroup modulo $\Phi(U)$ is all of $U/\Phi(U)$. As $\alpha$ centralizes $\Phi(U)$ pointwise, $u$ and $u^\alpha$ act the same way on $\Phi(U)$, whence $[U,\alpha]\le C_U(\Phi(U))$. Thus $\Phi(U)\le Z(U)$. Each $u^3$ is central, so all commutators have exponent dividing three by the class-two commutator identity. The cube map is therefore a homomorphism to $\Phi(U)$ by the class-two product formula. Its image is centralized by $\alpha$, so $[U,\alpha]=U$ forces it to be trivial. Hence $U$ has exponent three. If $U$ is nonabelian, then $Z(U)=\Phi(U)=U'$ by irreducibility on $U/\Phi(U)$.

Put $d=\dim_{\mathbf F_3}U/\Phi(U)$. Then $d\ge3$ since $r$ is an odd prime other than three and neither $3-1$ nor $3^2-1$ has such a divisor. More precisely $d$ is the order of $3$ modulo $r$, by the orbit of any nonidentity $r$th root under cubing.

If $U$ is abelian, $d\le3$ by rank, so $d=3$ and $r=13$. If it is nonabelian, write $c=\dim Z(U)$. Then $1\le c\le2$ by adjoining one element outside the center. The commutator is an $\alpha$-invariant alternating map on the $d$-space with values in the central $c$-space fixed pointwise. Some scalar projection is nonzero, hence nondegenerate by irreducibility. Thus $d$ is even and at least four. If $c=2$, a given nonzero vector has commuting space of codimension at most two, so it commutes with an independent vector. Their lifts and the center give rank four, impossible. Therefore $c=1$. A nondegenerate alternating form on the $d$-space has a totally isotropic subspace of dimension $d/2$, by splitting off paired vectors. The rank bound gives $1+d/2\le3$, so $d=4$ and $r=5$.

In particular the only two possibilities for a minimal moved subgroup already have 3-rank exactly three. This excludes $r_3(G)\le2$. It remains to determine $D$ at rank three.

## 3. The element of order thirteen

Here $U$ is elementary abelian of rank three. Let $Z=\Omega_1(Z(R))$. Since $UZ$ is elementary abelian and the rank is at most three, $1\ne Z\le U$. Irreducibility gives $Z=U$. In particular every element of order three of $R$ is central, since it commutes with $Z$.

We detail why $R$ must be abelian. By [Intersections, §3](../../B7/Intersections.md) a 3-group all of whose elements of order three are central has the same property after quotient by its subgroup of elements killed by three. Also the cube map embeds the next such subgroup of the quotient into the first. These embeddings commute with automorphisms. Consequently in the characteristic series
$$
  R_0=1,\qquad R_{i+1}/R_i=\Omega_1(R/R_i)
$$
every nontrivial factor is isomorphic as $\langle\alpha\rangle$-module to $U$. In fact $R_1=U$, and each next nontrivial factor embeds in the preceding irreducible one. Every $\alpha$-stable elementary abelian section of $R$ is therefore a direct sum of copies of $U$, by intersecting and projecting this series and splitting the resulting cyclic action of order thirteen.

If $R$ were nonabelian, its commutator would induce a nonzero equivariant bilinear map
$$
 R/\Phi(R)\times R/\Phi(R)\longrightarrow
                  R'/\bigl([R',R](R')^3\bigr).
$$
The target is nonzero by the strict descent of the lower central series of a nonabelian finite 3-group and the nontrivial elementary quotient of a nontrivial abelian 3-group. Modulo $[R',R]$ commutators multiply bilinearly on the abelianization, and factoring by cubes kills cubes in both inputs. These are elementary abelian sections as above. Choose a primitive thirteenth root $\zeta$ occurring as one eigenvalue on $U$ over $\mathbf F_{27}$. The exponents on each copy are $1,3,9$ modulo thirteen. Sums of two exponents, allowing repetition, are $2,4,10,6,12,5$ modulo thirteen. None occurs on the target. Thus the bilinear map vanishes on every pair of eigenvectors, a contradiction.

It follows that $R\cong(C_{3^a})^3$. Indeed the successive nonzero layers killed by three all have dimension three. One may also see the direct product by lifting a basis of the top layer to three elements of order $3^a$, whose $3^{a-1}$st powers are independent by the successive cube embeddings. They generate a subgroup of order $3^{3a}=|R|$.

The action of $D$ on $Z$ has kernel exactly $R$. The kernel on $Z$ acts on $R$ through a 3-group by [Intersections, §3](../../B7/Intersections.md), and $C_D(R)\le R$, so this kernel is a normal 3-subgroup. Conversely $R$ centralizes $Z$. Thus $D/R$ is an odd subgroup of $\mathrm{GL}_3(3)$ whose order is divisible by thirteen and divides $3^3\cdot13$. It has no normal nontrivial 3-subgroup by the definition of $R$. Solvability gives a normal subgroup of order thirteen, by taking a minimal normal subgroup. The quotient by that subgroup is a 3-group, hence trivial since $D$ has no quotient of order three. This proves $D=R\rtimes\langle\alpha\rangle$ and $P=R$. A nonidentity power of $\alpha$ fixing a nonidentity element would fix one of order three, which is impossible by irreducibility.

## 4. The element of order five

Here $U$ is extraspecial of exponent three with center of order three, and $U/Z(U)$ is an irreducible four-space for $\alpha$. Let $C=C_R(U)$. An order-three element in $C$ outside $Z(U)$ would enlarge a plane modulo $Z(U)$ of commuting elements of $U$ to rank four in $R$. Thus $\Omega_1(C)=Z(U)$ and $C$ is cyclic by [Graph, §3](../../B7/Graph.md).

Set $F=U C$. Since $C$ commutes with $U$ and $U$ has exponent three, the elements of $F$ killed by three are exactly $U$. In particular $U$ is characteristic in $F$. We claim $F=R$. Otherwise $N_R(F)>F$. The image of $N_R(F)$ on $U/Z(U)$ is a 3-group normalized by $\alpha$, so it has a nonzero fixed space which is $\alpha$-invariant. By irreducibility the entire image is trivial. Each automorphism of $U$ acting trivially on $U/Z(U)$ is inner. Indeed it fixes $Z(U)=U'$ pointwise and its central differences are a linear functional on $U/Z(U)$ with values in $Z(U)$. Every such functional comes from the nondegenerate commutator pairing. Therefore $N_R(F)\le U C_R(U)=F$, the claimed contradiction.

Thus $R=U C$, $C=Z(R)$ and $U$ is characteristic in $R$. The kernel on $U/Z(U)$ of the action of $D$ is precisely $R$. It contains $R$ by the structure obtained. Each kernel element acts on $U$ by an inner automorphism. It acts on the cyclic group $C$ through a 3-group since $D$ has odd order and $|\operatorname{Aut}(C_{3^b})|=2\cdot3^{b-1}$. The common kernel on both groups is $C_D(R)\le R$. Thus the kernel on $U/Z(U)$ is a normal 3-subgroup, proving equality. Also $D$ centralizes $Z(U)$ since this group has order three. We obtain
$$
                         D/R\le\operatorname{Sp}_4(3).
$$
Counting symplectic bases gives $|\operatorname{Sp}_4(3)|=(3^4-1)3^3(3^2-1)3$, by choosing a nonzero vector, a partner pairing to one, then such a pair in their orthogonal complement. Its odd part is $3^4\cdot5$. The same minimal-normal argument as in §3 gives $D/R$ of order five, so $D=R\rtimes\langle\alpha\rangle$. The element $\alpha$ centralizes the cyclic $C$ by the order of its automorphism group. Hence $D/U$ is the direct product of $R/U$ and a group of order five. The absence of a quotient of order three forces $R=U$. This completes the determination of $D$.

## 5. Fusion

A conjugation carrying any nontrivial subgroup of $P$ into $P$ already belongs to $H$, by strong embedding. Projecting to $D$ gives the indicated action. Conversely a lift to $H$ of any element of $D$ carries $P$ into $PK$. Multiplication by a suitable member of $K$ makes the lift normalize $P$, by Sylow conjugacy in $PK=KP$. Since $P\to D$ is injective, the lift induces the exact action claimed. In the extraspecial case $D$ centralizes $Z(P)$, proving the assertion on conjugates.

This last assertion concerns elements of order **three**. The isolated involution theorem of [III, Chapter 1](../../RankTwo/01-isolation.tex) does not apply to them. No odd-prime analogue of that theorem is assumed here.
