# B3.22 · Four-group fixed spaces in odd characteristic

This note supplies two module lemmas for [B3.23](SemidihedralLocalPrimes.md). They use B1 for solvability of odd-order groups. All representations here are of finite groups. Over odd characteristic write $\tau_V(i)$ for the **integer** difference of the dimensions of the positive and negative eigenspaces of an involution $i$. This integer is used even when its reduction in the coefficient field loses information.

**Lemma 1.** Suppose $J$ has an odd normal subgroup $R$ and
\[
      J/R=L,\qquad
      \begin{cases}
      L=\operatorname{PSL}_2(t),\quad t\ge11\text{ odd},\
                    r\text{ an odd prime not dividing }t,\quad\text{or}\\
      L=A_7,\quad r=3.
      \end{cases}
\]
For every four-group $E\le J$, every nonzero $\mathbf F_r J$-module $V$ has $C_V(E)\ne0$.

**Lemma 2.** Suppose $J$ has an odd normal subgroup $R$ with $J/R=\operatorname{PGL}_2(q)$ for odd $q\ge7$. Suppose $r$ is an odd prime not dividing $|J|$. In every faithful representation over $\mathbf F_r$, an involution over the class outside $\operatorname{PSL}_2(q)$ has negative eigenspace of dimension at least two.

We prove the lemmas by elementary actions and a group algebra identity. The distinction between $q$ and $t$ is useful. In B3.23 the group over $q$ is the original involution centralizer quotient. The group over $t$ can arise at a different odd-subgroup normalizer.

## 1. A permutation bound

Every nontrivial transitive action of $L=\operatorname{PSL}_2(t)$, $t\ge11$ odd, admits a regular orbit of any four-group $E$. For $A_7$ this holds with the sole possible exception of the natural action on seven letters.

Both groups have a single class of involutions. In the linear group they are the projective trace-zero matrices of square determinant. Their number is $t(t+\epsilon)/2$, where $\epsilon=1$ for $t\equiv1\bmod4$ and $\epsilon=-1$ otherwise. Indeed their centralizer is the normalizer of the split or nonsplit torus, of order $t-\epsilon$ by the two eigenlines. Conjugacy follows from the trace-zero form and determinant adjustment by the diagonal torus or the quadratic norm. For $A_7$ the involutions are the 105 double transpositions. In a transitive action with proper stabilizer $I$, the fixed fraction of any involution is
\[
                  \frac{\#\{\text{involutions of }I\}}
                       {\#\{\text{involutions of }L\}} .
\]
A fraction below $1/3$ suffices by taking the union for $E^\#$.

In the linear case write $t=s^a$ with $s$ prime. Suppose first that $s\mid|I|$. Choose coordinates so that $I$ contains a nonidentity translation. In the stabilizer of $\infty$ its translation subgroup has order $b>1$ and its multiplier group has order $c$. There are at most $b$ involutions fixing $\infty$ and at most $c$ interchanging $\infty$ with any other specified point, by the pointwise pair stabilizer. If $I$ fixes $\infty$ we are done. Otherwise $b<t$, since full translations at two different points generate the special projective group. The multipliers preserve the additive translation group, so generate a proper subfield. Thus $b\le t/s$ and $c\le\sqrt t-1$. The upper bound $b+tc$ is less than $t(t-1)/6$ for $t\ge31$ by $t-6\sqrt t+3>0$. The smaller nonprime fields in the range are 25 and 27. At 25 the bound is $5+25\cdot4<25\cdot26/6$. At 27 it is $9+27\cdot2<27\cdot26/6$.

If $s\nmid |I|$ and $|I|>1$, count its fixed points on the projective line over the quadratic extension. Each nonidentity element fixes two points. Point stabilizers are cyclic because their multiplier kernels have $s$-power order. For the orbit representatives having stabilizer orders $m_j>1$ we have
\[
              \sum_j(1-1/m_j)=2-2/|I|.
\]
With two such orbits the group is cyclic. With three, sorting the orders gives $(2,2,m)$ or $(2,3,m)$ with $m=3,4,5$ by the displayed equation. No other number of orbits is possible. The involutions number $(|I|/2)\sum_{2\mid m_j}1/m_j$, at most $\max((t+1)/2+1,15)$ since each cyclic stabilizer has order at most $(t+1)/2$. This suffices for $t\ge11$.

For $A_7$, any subgroup without a 3-cycle has at most 21 involutions. For a given transposition in a double transposition, the complementary transpositions that occur must be disjoint, since an overlap of size one gives a 3-cycle on multiplication. There are at most two, and each involution is counted twice. If there is a 3-cycle, take the components of the triples supporting all 3-cycles of the subgroup, including singleton components. The subgroup permutes the components and contains the alternating group on each. For the last assertion adjoin triples successively to a connected union. Two old letters in a new triple suffice by conjugating on old unordered pairs and taking inverses. For one old letter, conjugate to replace it by another old letter and multiply by the inverse of the new cycle, obtaining a triple with two old letters. The other new letter then follows.

A proper subgroup with a component of size six is a point stabilizer. A component of size five or four gives containment in a pair or triple stabilizer with respectively 25 or 21 involutions. A single component of size three also gives a triple stabilizer. Two triple components give a subgroup of order at most 36 preserving their unordered partition and containing elements of order three, hence fewer than 35 involutions. This proves the asserted exception.

## 2. A bound for an odd normal subgroup acting on weights

Here and below extend the coefficient field, if necessary, to contain the roots of unity of orders dividing the prime-to-$r$ part of the group order. For a normal abelian group of order prime to $r$, simultaneous eigenspaces are called weight spaces. A group acting irreducibly permutes the nonzero weight spaces transitively, since the sum over each orbit is invariant.

First consider a putative counterexample to Lemma 1. The subgroup generated by all $J$-conjugates of $E$ maps onto $L$ and is perfect. Its abelianization has odd order by perfectness of $L$, and is generated by involutions. Replace $J$ by that subgroup and $R$ by its intersection with it. Take an irreducible subquotient after extending the field, and divide out the kernel. Fixed spaces for $E$ are exact by averaging, so the new module is still a counterexample. The kernel lies in $R$, since otherwise the image would be solvable and perfect, and the trivial action has fixed vectors. We thus retain a perfect group mapping onto $L$ with odd kernel. It is generated by conjugates of $E$ since the quotient by their normal closure is both perfect and odd. All its involutions are conjugate by lifting conjugacy over the odd kernel.

Any normal $r$-subgroup acts trivially by the existence of nonzero fixed vectors for an $r$-group in characteristic $r$ and irreducibility. For the existence, take a central subgroup of order $r$, use nilpotence of its generator minus one, and induct on the quotient acting on that kernel. Hence every abelian normal subgroup $B$ of $R$ normal in $J$ has order prime to $r$ in this faithful action.

Let $\Omega$ be its weight spaces. There is no regular $E$-orbit, because the sum of the translates of a nonzero vector from one of four distinct spaces gives a nonzero fixed vector. The same holds on the set of $R$-orbits in $\Omega$. By §1 either $R$ is transitive, or $L=A_7$ and those orbits form the natural seven-point action.

In the latter case $E$ moves some point, so has an orbit of size two since a regular orbit is excluded. Let $i$ be the nontrivial element of $E$ fixing the two points. On the sum of the weight spaces over one of those points $i$ acts by $-1$. Otherwise take a nonzero fixed vector and add its translate to the other point. But the point stabilizer maps onto $A_6$ with odd kernel. Its involutions are all conjugate, and it contains a four-group by lifting a four-group of $A_6$ via Sylow conjugacy. They cannot all act by $-1$ on the same nonzero space.

Suppose now that $R$ acts transitively on $\Omega$. Its size is odd, so $E$ has a fixed point there. For each $i\in E^\#$ the fixed fraction is one or at most $1/3$. Here is the verification. Let $Y$ be the stabilizer in $R$ of an $E$-fixed point. By taking fixed representatives in odd cosets, the reciprocal fixed fraction for $i$ is
\[
                         [R:C_R(i)]/[Y:C_Y(i)].
\]
It is an odd integer. On a characteristic series of the solvable odd group $R$ with elementary abelian factors, intersect with $Y$. In both groups the index of the centralizer is the product of the orders of the negative spaces on these factors, by lifting fixed cosets. The negative space for the smaller group embeds in the larger on each factor. This proves integrality. The three fractions are equal by conjugacy. If all are at most $1/3$, their fixed sets, sharing a point, cannot cover $\Omega$, contrary to absence of a regular orbit. Thus $E$ fixes every weight, so all of $J$ does. Transitivity forces a single weight.

We conclude that **every abelian normal subgroup in $R$ acts by scalars** in this reduction of Lemma 1.

For Lemma 2, suppose an outer involution $y$ has negative dimension at most one. Replace $J$ by the subgroup generated by its conjugates, which still maps onto $\operatorname{PGL}_2(q)$. Indeed the normal closure meets the simple group nontrivially by the trivial centralizer of that group, and contains the outer element. Work over the same extended field. By semisimplicity take an irreducible constituent on which the perfect residual acts nontrivially. Divide by its kernel. The kernel maps trivially to the projective group since every nontrivial normal subgroup of that group contains its simple subgroup, and the remaining odd kernel is solvable. The new group is generated by involutions with negative space of dimension one, all over the outer class.

Again let $\Omega$ be the weight spaces of an abelian normal subgroup of $R$ normal in $J$. Any of those generating involutions moving spaces interchanges just two, of dimension one each. This follows by counting the negative dimension on each exchanged pair. If the action is nontrivial, transitivity makes all spaces one-dimensional. Its permutation image is generated by transpositions and is the full symmetric group, since the edge graph is connected. The kernel consists of diagonal matrices, hence is abelian. The symmetric group in question is nonsolvable and has no nontrivial normal subgroup of odd order, by simplicity of the alternating group in degrees at least five. Therefore it is isomorphic to $\operatorname{PGL}_2(q)$. Its degree cannot be five by orders, and degree at least six would have 2-rank at least three, impossible for the projective group with dihedral Sylow 2-subgroup. This proves the same scalar conclusion for Lemma 2.

## 3. From scalar abelian subgroups to a central kernel

In either reduction of §2, suppose $R$ is not central and choose the last term $B$ of its derived series which is noncentral in $J$. Then $B'$ is central and $Z=Z(B)$ acts by scalars by §2. In particular $B$ is nilpotent of class two. Its characteristic Sylow $r$-subgroup is trivial by §2. The commutator of $B$, through the faithful scalar character of $Z$, gives a nondegenerate alternating pairing on $B/Z$.

We record an integer trace bound for an involution $i$. Take a maximal abelian subgroup $A$ of $B$ containing $Z$. The image of $A$ is its own annihilator for the pairing by maximality. Thus $|B/Z|=n^2$ with $n=|B:A|=|A:Z|$. Indeed the pairing identifies the finite abelian group with its dual, and every character of a subgroup extends. One may check extension by adjoining one generator at a time, choosing the required root among the roots of unity of exponent dividing $|B|$.

The $A$-weights occurring in the representation are precisely the $n$ extensions of the central character. Conjugation by $B$ is transitive on those extensions, since each stabilizer is $A$ by the pairing. Give one weight space a basis and transport to all the others by coset representatives. Each has dimension $m$, say. In this basis every element of $B$ acts by a monomial matrix on the $n$ labels tensored with the identity of size $m$. The algebra spanned by $B$ equals the full matrix algebra on the labels tensored with that identity. The weight projections belong to it by averaging, and the translations between weights give every matrix unit up to a scalar. In particular the matrices for representatives of $B/Z$ form a basis by their number $n^2$.

Conjugation by $i$ preserves this algebra and its commuting algebra, the full matrices on the other tensor factor. On the former, its integer trace is $|C_{B/Z}(i)|$. Indeed it permutes the displayed basis up to scalars, and a fixed coset has a fixed representative by odd size. On the latter the absolute integer trace is at most $m^2$. The product of these algebras is their tensor product as vector spaces, equal to the endomorphisms of the module. On endomorphisms conjugation by $i$ has integer trace $\tau_V(i)^2$, computed in an eigenbasis. Thus
\[
        \frac{|\tau_V(i)|^2}{(\dim V)^2}
                  \ \le\ [B/Z:C_{B/Z}(i)]^{-1}.
\tag{1}
\]

In Lemma 1, $C_V(E)=0$ and the three involutions are conjugate, so their common integer trace is $-\dim V/3$ by the four sign spaces. The action of $E$ on $B/Z$ is nontrivial. Otherwise $E$, centralizing $Z$, centralizes $B$ as well by lifting all cosets fixed under each involution, and its conjugates generate $J$. Decompose the abelian odd group $B/Z$ into the four sign groups. The distinct types are orthogonal under the pairing, since an involution of opposite signs would invert the value it fixes. Hence each nontrivial group among them has order at least nine by nondegeneracy. The three types with nonprincipal signs have equal orders by conjugacy of the involutions. Two of these occur in the negative group of each $i$, giving index at least 81 in (1), a contradiction.

In Lemma 2, some generating involution $i$ acts nontrivially on $B/Z$, for the same reason. Its negative group has order at least nine by the pairing. With $d=\dim V$ we have $d-2\le d/3$, whence $d\le3$. Thus $n=3$, $m=1$ and $B/Z$ has order nine with a nondegenerate alternating form. The action on it has image in $\operatorname{SL}_2(3)$, solvable by its projective group $A_4$. The perfect residual therefore centralizes $B/Z$ and $Z$, hence $B$, since the group of such automorphisms is abelian by the maps $b\mapsto b^{-1}b^g\in Z$. It acts by scalars by $m=1$, contrary to the choice of module.

This proves that $R$ is central in both reductions.

## 4. Central extensions and the outer involution

For odd $t\ge11$ a perfect central extension of $\operatorname{PSL}_2(t)$ with odd kernel is trivial over that kernel, meaning the kernel is one. Here is the verification, also used in [sd-layer §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md). Write $t=s^a$. For each odd prime other than $s$, Sylow subgroups of the quotient are cyclic by the tori. Their preimages are abelian since the kernel is central. Transfer to a Sylow subgroup at that prime is the index power on the central prime part and also trivial by perfectness. Thus the kernel is an $s$-group. The preimage of the order-$t$ translation group is now Sylow at $s$. Transfer to its abelianization puts the kernel in its commutator subgroup. Consequently the kernel is generated by the alternating additive pairing of two translation lifts. In particular it has exponent dividing $s$.

A nonzero scalar component of the pairing, mapped into $\mathbf F_s\subseteq\mathbf F_t$, expands in the basis $x^{s^i}y^{s^j}$ for $0\le i,j<a$. This is a basis by the polynomial root bound and dimension over $\mathbf F_t$ for bilinear maps over the prime field. Alternation gives a term with $i<j$. Diagonal conjugation preserves the pairing under multiplication of both arguments by every square. Thus $(t-1)/2$ divides $1+s^{j-i}$, impossible since $1+t/s<(t-1)/2$ for $t\ge11$. For $a=1$ there is no pair $i<j$.

In Lemma 2 apply this argument to the perfect residual, which covers $\operatorname{PSL}_2(q)$. The larger group acts on it by all projective diagonal elements and fixes the central kernel. We may therefore replace $(q-1)/2$ by $q-1$ in the divisibility argument, also giving a trivial kernel for $q=7,9$. We have a copy of the special projective group.

Its translation subgroup acts nontrivially, and the full multipliers by conjugation in $J$ are transitive on its $q-1$ nonprincipal characters. For the conjugation assertion use the injectivity just proved on the perfect residual. The transitivity on characters follows from multiplication on the additive field, since no nonidentity multiplier can fix a nonprincipal additive character. Thus all $q-1$ nonprincipal weights occur.

Choose a generating element $a$ of the field multiplicative group. The projective diagonal matrix $\operatorname{diag}(a^2,1)$ is a product of two outer involutions. Use an antidiagonal matrix of nonsquare determinant, and its inverse times that diagonal matrix. Lift the two involutions to $J$ by Sylow conjugacy over the odd kernel. All outer involutions in $J$ are conjugate since projective outer involutions are the single trace-zero nonsquare class. Thus the product of these lifts differs from the identity operator by a matrix of rank at most two. But on the $q-1$ weight spaces its permutation has two cycles of length $(q-1)/2$. Each cycle contributes rank at least its length minus one, since a fixed vector is determined by its component at one label. This yields rank at least $q-3>2$, proving Lemma 2.

## 5. The alternating case of Lemma 1

Here $R$ is central and has order prime to three by faithfulness and §2. Every four-group of $J$ acts without fixed vectors, since the dimension of its fixed space is determined by the common integer trace of its involutions. Fix a triple of letters, and on the other four use the four-group of double transpositions. Lift this group to $J$ by a Sylow subgroup of its preimage.

Given any of its nonidentity elements, write its projection as $(a\,b)(c\,d)$. For the chosen triple $e,f,g$, lift $(a\,b)(e\,f)$ and $(a\,b)(f\,g)$ to involutions. These commute with the given involution since commuting images preserve its unique involution lift through the central odd kernel. Thus both act by $-1$ on its positive space, by the fixed-space condition on the corresponding four-groups. Their product is the unique order-three lift of the 3-cycle on $e,f,g$. Indeed its cube is central of odd order and inverted by either factor, hence trivial, and the central kernel has order prime to three. This same product, determined by its image, therefore fixes the positive spaces for all three involutions of the lifted four-group. They span the whole module by the sign decomposition. This contradicts faithfulness.

## 6. The linear case of Lemma 1

By §4 we now have $J=L=\operatorname{PSL}_2(t)$ itself. Every four-group again has zero fixed space by the integer traces.

First suppose $t\equiv1\bmod4$. Take the diagonal torus of order $(t-1)/2$ and its involution $i$. Every reflection of its dihedral normalizer acts by $-1$ on $C_V(i)$ since it forms a four-group with $i$. Products of reflections show that the whole torus centralizes $C_V(i)$. But a nonprincipal weight of the translations occurs, and its torus orbit is regular. Choose a nonzero vector $v$ of such a weight. The vector $v+iv$ is nonzero and fixed by $i$, while a generator of the torus moves its support since $(t-1)/2>2$. This is a contradiction.

Suppose $t\equiv3\bmod4$. Induce the given module to $Y=\operatorname{PGL}_2(t)$. An $E\le L$ still acts without fixed vectors since the restriction is the sum of two conjugate modules and all four-groups of $L$ have the fixed-space condition. We give a group algebra identity excluding this. It needs only the ordinary character table in [sd-local §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md), taken there at the parameter $t$ and restricted to the rows trivial on the center of the double cover. That local computation of the table depends only on the matrices. The involution $i\in L$ is nonsplit and belongs to the second torus of the table.

Write $U$ for the translation group. For each nonprincipal additive character $\psi$ of $U$ let $e_\psi$ be its projection, and put $e_E=|E|^{-1}\sum_{g\in E}g$. In every ordinary irreducible of $Y$ with nontrivial action of $U$, each nonprincipal $U$-weight occurs exactly once. Indeed their multiplicities are equal by the full multipliers, and the degree is at most $t+1<2(t-1)$. Moreover
\[
                   \operatorname{rank}(e_E)>\dim V-(t-1)
\tag{2}
\]
on each such ordinary row. To check (2), the possible degrees are $t-1,t,t+1$ with involution traces respectively of absolute value at most two, of absolute value one, and zero. The ranks are at least $(t-7)/4,(t-3)/4,(t+1)/4$ respectively, all strictly larger than $0,1,2$ for $t\ge11$.

Fix a nonprincipal $\psi$ and choose multipliers $g_1,\ldots,g_{t-1}$ taking $\psi$ to the $t-1$ different nonprincipal weights. In the characteristic-zero group algebra form the matrix of entries
\[
            D_{ab}=[a=b]e_\psi-e_\psi g_a^{-1} e_E g_b e_\psi .
\]
Expand the determinant by permutations, multiplying entries in increasing row order. The result is zero in the group algebra. Indeed on an ordinary irreducible with $U$ acting trivially every entry vanishes. Otherwise the entries are supported on the one-dimensional $\psi$-space, where they are scalars. On that line the matrix of scalars is the identity minus the compression of $e_E$ to the direct sum of all nonprincipal weight spaces, in the basis translated from the chosen line by the $g_a$. By (2) the fixed space of $E$ meets that direct sum nontrivially, giving eigenvalue one of the compression. Its determinant difference is zero. The ordinary regular representation is faithful, proving the asserted identity.

The coefficients use only a primitive $s$th root of unity for $t=s^a$, and denominators powers of $4t$. Thus the identity reduces to characteristic $r$ by sending the primitive root to a primitive $s$th root there, since $r$ is odd and different from $s$. One may clear denominators and reduce the polynomial coefficients modulo $1+X+\cdots+X^{s-1}$. In the induced module we have $e_E=0$, so the ordered determinant gives $e_\psi=0$, for every nonprincipal weight. The translation group therefore acts trivially, which contradicts faithfulness on $L$. This proves Lemma 1.

## 7. Arithmetic scope

A coefficient field containing the required prime-to-$r$ roots can be taken of size $r^m$ for $m$ the Euler totient of the prime-to-$r$ part of the group order, by Euler's congruence. We use ordinary irreducibles only in §6, over the finite splitting framework of [v2 §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The determinant computation uses at most $(t-1)!$ terms of length $t-1$. Its reduction is a polynomial identity, avoiding a choice of integral lattice. All chief factors, invariant subspaces, weights and matrix spaces in §§1–5 can be enumerated in bounded finite vector spaces. The tests in [dihedral-modules.mjs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/dihedral-modules.mjs) check the small subgroup bounds and the determinant identity in explicit group algebras.
