# Pairwise elementary intersections when the Frattini subgroup is fixed

Assume the hypotheses of [Cyclic](Cyclic.md) and the remaining elementary case of [Lifts](Lifts.md):
$$
 K=O_{3'}(H),\qquad H/K=P\rtimes\Sigma,\qquad
             \Sigma\cong C_2^s,\quad s=2\text{ or }3 .
$$
The group $P$ is Sylow at three and has elementary rank three. The action of $\Sigma$ is faithful and $[P,\Sigma]=P$ by the absence of a trivial top sign. Use the lifts $U,P,T_1,T,A,Z$ of [Bridge, §1](Bridge.md). Throughout this note assume
$$
                         [A,P]=[\Phi(U),P]=1.                        \tag{1}
$$
These assumptions apply to a specified Sylow subgroup $U$ of $K$ and a chosen lift of $P$ normalizing it. No normality of $U$ in $H$ is imposed.

For $T$ the escaping subgroup $X$ of [Primitive, §4](Primitive.md) exists since the normalizer of every nonidentity subgroup of $A$ lies in $H$, by local containment. Write
$$
          R=O_2(X),\qquad M=X\cap H,\qquad
          E=\langle Z^X\rangle\le\Omega_1 Z(R).
$$
Here $Z=\Omega_1 Z(T)=C_A(T)$ by $C_G(U)\le U$ as in Bridge. In particular [Gap](Gap.md) applies.

**Theorem.** Under (1) the first assertion of Gap, the natural action, is impossible. Thus every elementary subgroup of $T/R$ has displacement on $E$ at least $5/4$ of its rank. This holds in every such escaping $X$.

The case of three labels in the proof has a separate argument in [ThreeLabels](ThreeLabels.md).

## 1. An elementary intersection and a lower bound for its index

For any $g\notin H$,
$$
                         U\cap U^g\text{ is elementary abelian}.      \tag{2}
$$
Indeed $\Phi(U)\cap\Phi(U^g)=1$. A nonidentity member of this intersection is centralized by $P$ and $P^g$, and its cyclic subgroup has normalizer in $H\cap H^g$ by local containment. That contradicts strong embedding. The squares of elements of the intersection of Sylow groups therefore vanish.

We claim that every elementary abelian subgroup of $U$ has index **at least sixteen**. Let $B$ be any elementary triple in $P$, put
$$
                        F=[U,B],\qquad C=C_U(B).
$$
We have $U=FC$, $F=[F,B]$ by coprime action. Since $B$ fixes $\Phi(U)$, the group $F$ centralizes $\Phi(U)$ by comparing conjugations by members of $U$ and their $B$-translates. Thus $[F,C]\le\Phi(U)$ is centralized by $F$, and for fixed $c\in C$ the map $f\mapsto[f,c]$ on $F$ is a homomorphism constant on $B$-orbits. It vanishes by $F=[F,B]$. Therefore
$$
                  [F,C]=1,\qquad Z(F)\le Z(U),\qquad
                    F'=\Phi(F)=Z(F),\qquad F'\text{ elementary}.    \tag{3}
$$
For the last assertions, $P$ fixes $Z(U)$ since it fixes the involutions of this abelian group. Thus $Z(F)$ is $B$-fixed, and $F/F'$ has no fixed points by abelian coprime decomposition. This gives $Z(F)\le F'$, and the reverse inclusion follows by $F'\le\Phi(U)$. The same reasoning puts all squares of $F$ in $F'$. The class-two commutator identity gives exponent two for the commutators.

The space $V=F/Z(F)$ is a faithful binary $B$-module without fixed vectors. Indeed a member of $B$ centralizing the space fixes $F$ by the Frattini test and then fixes $U$, impossible by self-centralization. Squaring gives a quadratic map on $V$ with values in $Z(F)$ and polar form the commutator. The polar form has zero radical by construction. Decompose $V$ into binary summands for the distinct opposite pairs of nonzero ternary weights of $B$, keeping repeated copies in the same summand. Different summands are orthogonal by extending scalars to $\mathbf F_4$ and using the $B$-invariance and the trivial action on the target.

In each summand choose a vector of nonzero square. Otherwise its whole polar form would vanish and the summand would lie in the radical. Its orbit spans a binary plane since the cyclic group of order three has minimal polynomial $X^2+X+1$ there on its nonfixed part. The three nonzero vectors of that plane have equal nonzero square, so lifts of two independent vectors generate a quaternion group of order eight. The same argument applies with any chosen nonzero square in any summand.

Choose three independent weights, possible by faithfulness, and take such a quaternion group for each. Together they generate a central product $F_*$ with quotient of dimension six over the span of the three central involutions $z_1,z_2,z_3$. In this quotient the square of a vector is the sum of the $z_i$ for the nonzero plane components, writing the central group additively. A totally singular subspace has dimension at most two. Indeed no nonzero vector can have support one. If support three is allowed, $z_1+z_2+z_3=0$ precludes any support of size two, so projection on a single plane is injective. Otherwise any nonzero singular vector has support two. If all use one fixed pair of planes, projection on either is injective. If at least two pairs occur then all $z_i$ agree. A hypothetical singular three-space would meet each coordinate kernel in a line or more, hence would contain a nonzero vector on each of the three pairs. In fact every coordinate kernel then has dimension one. To see this, if two independent vectors omit coordinate 1, a vector using coordinates 1 and 2 must agree in coordinate 2 with each of them, since otherwise their sum has support three. The two independent vectors would sum to one of support one, impossible. The same applies at any coordinate. Thus at most three nonzero vectors occur on the three pairs, too few for a three-space. This proves the dimension bound, and consequently
$$
               |F_*:F_*\cap J|\ge16
                   \quad\text{for any elementary }J\le U .           \tag{4}
$$
In particular (4) bounds also $|U:J|$. This argument allows dependence among the three commutator values.

## 2. The natural reduction

Suppose assertion 1 of Gap holds. Thus $X/R=\operatorname{SL}_2(q)$, $q=2^n$ with $n$ odd, $E$ is natural, $|Z|=q$ and $M=N_X(T)$ is prime to three. We have
$$
                            T=RU,\qquad E\le U.                      \tag{5}
$$
Indeed $M$ preserves $U=T\cap K$ and acts transitively on the nonzero translations. If $U\le R$ then $E$ centralizes $U$, putting $E\le A$, impossible since $N_G(E)\le H$ by (1) and local containment. This proves the first assertion. For $q>2$ the torus of $M/R$ acts transitively on nonzero members of $E/Z$ but acts trivially on the image of $E$ in $H/KP=\Sigma$. Thus this image is zero and $E\le U$ (the kernel on $T$ is $U$).

At $q=2$ suppose $E$ leaves $U$. Then $E\cap U=Z$ and $[U,E]\le Z\le Z(U)$. Write an element outside $U$ in $E$ as $u t$ with $u\in U,t\in T_1$. On $U/Z(U)$ the element $t$ therefore induces an inner automorphism. But $t$ normalizes $P$, whose action there is faithful by (1), since $P$ fixes the centre pointwise and an odd-order element trivial on both group factors is trivial. An inner automorphism normalizing this odd group centralizes it since the inner group is a normal 2-group. This contradicts faithfulness of $\Sigma$ on $P$. Thus (5) holds.

In all cases $[E,U]=Z$, $C_U(E)=R\cap U$ by the natural action. Each $v\in E\setminus Z$ is centralized in $H$ by a $3'$-group only, by strong embedding since a member of $X\setminus M$ takes it into $Z^\#$. These checks allow use of the natural action without knowing a priori that $A=Z$.

For the $q+1$ projective lines transport $(T,U,H,Z)$ by $X$ to $(T_i,U_i,H_i,Z_i)$. The labels are well defined since $M$ preserves these objects. Distinct labels give distinct copies of $H$ by $N_G(H)=H$. Write
$$
                 R_i=R\cap U_i,\qquad J=\bigcap_i R_i .
$$
There are surjective maps $\pi_i:R\to\Sigma$ with kernel $R_i$, obtained by transport from $T\to H/KP$ using (5). They are well defined because $M$ acts trivially on $\Sigma$. In particular their joint map $\pi$ has kernel $J$, and is equivariant for the permutation action of $X/R$ on the labels. For different labels $T_i\cap T_j=R$, whence $U_i\cap U_j=R_i\cap R_j$ is elementary by (2). If $q=2$ then
$$
                      |U_i:U_i\cap U_j|\le2^{s+1}
$$
by $|U_i:R_i|=2$. Thus (4) forces $s=3$, and [ThreeLabels](ThreeLabels.md) gives the contradiction. We treat $q\ge8$ next.

## 3. Using the augmentation summand at nine or more labels

We claim each $R_i$ elementary. The image of $\pi$ is a submodule of the space of $\Sigma$-valued functions on the labels. This last module is a sum of $s$ copies of the binary permutation module, each a direct sum of constants and simple augmentation by [Hyperplane, §3](Hyperplane.md). The augmentation is absolutely simple by the same argument over an extension field. More explicitly its translation-fixed line generates it, so its commuting endomorphisms are binary scalars. Thus the image of $\pi$ is the direct sum of constants with values in some subspace $C_0\le\Sigma$ and all functions of sum zero with values in some subspace $B_0\le\Sigma$. Indeed a simple submodule projecting nontrivially to the augmentation of one coordinate maps to all the others by scalars under that identification. The coefficient vectors span $B_0$. This argument uses only the direct sum of simple submodules in the permutation module.

Let $L$ be the preimage of the augmentation component. It is generated by $J$ and lifts of functions with two equal nonzero entries and all others zero. Any two of these generators, including members of $J$, lie in the same two distinct kernels $R_i,R_j$ since their joint support has size at most four. Hence $L$ is elementary abelian. Consider the larger preimage $L_1$ allowing constant component in $C_0\cap B_0$. It contains every $R_i$, since vanishing at one label forces the constant value into $B_0$.

For $x\in L_1$ and any two prescribed distinct labels, the values of $\pi(x)$ there can be cancelled by an augmentation function, using a third position to make sum zero. To show $x$ centralizes a generator of $L$ as above, choose the two labels outside its support and make this correction by multiplying $x$ by a member of $L$. Their commutation now holds by (2), and the correction commutes with the generator as well. Thus $L_1$ centralizes $L$. The same correction into a pair of kernels shows every $x\in L_1$ has square one. This proves the claim.

## 4. The elementary kernel is impossible

Return to $U$ and $R_0=R\cap U=C_U(E)$ for its own label. If $E^p\le R_0$ for every $p\in P$, then $R_0$ centralizes every $E^p$ by elementarity, so $R_0=C_U(E^p)=R_0^p$ for all $p$. Now $T$ acts trivially on $U/R_0$, which maps into the elementary group $T/R$. As $T_1$ normalizes $P$ and $[P,T_1]=P$, the whole of $P$ acts trivially as well. Thus $[U,P]\le R_0$ is abelian, contradicting (3)–(4).

Otherwise take $B_1=E^p$ not centralizing $E$. The reciprocal natural actions give
$$
         B_1\cap R_0=Z,\qquad U=E B_1 C_U(E B_1).
$$
Indeed $P$ fixes $Z$, each nontrivial action of $U$ on $B_1$ has precisely this fixed line, and $B_1/Z$ supplies all translations on $E$, with the roles reversible. The final centralizer is exactly $Z(U)$, since it lies in the elementary $R_0$ and centralizes $B_1$ and $U=R_0B_1$. In particular $Z(U)$ is elementary. On $U/Z(U)$, the images of $E,B_1$ are complementary $n$-spaces. Its square map to $Z$ vanishes on both and is nonzero on the sum of any two nonzero members from different spaces. This is the natural commutator rule, since every nonzero translation has fixed line exactly $Z$.

But $T$ preserves the first space, acts trivially there and acts trivially on the quotient by it, since $R_0=E Z(U)$ and $T/R$ is abelian. It must also fix the second space pointwise. Indeed adding a nonzero first coordinate to a nonzero member of the second would change a zero square to a nonzero square. Thus $T$ centralizes $U/Z(U)$. As before $[P,T_1]=P$ makes $P$ centralize that quotient, impossible. This proves the theorem for $q\ge8$.
