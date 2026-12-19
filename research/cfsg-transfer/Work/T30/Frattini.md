# A gap of two in the sectional rank

Let $G$ satisfy the assumptions of [P1](Pivots.md). Let $T\in\operatorname{Syl}_2(G)$, $r_2(G)\ge3$, $s=v_2(|G|)$ and $\sigma=s_2(G)$ be the greatest rank of an elementary abelian $2$-section. The aim is to prove in $I\Sigma_1$ that

$$
 |\Phi(T)|\ge4,\qquad
 e_p(G)\operatorname{ord}_p(2)\le\sigma\le s-2
 \quad(p\text{ odd prime}).
\tag{F}
$$

This is a structural restriction on the remaining local cases. The proof uses neither the odd-order theorem nor the classification of any simple sections. The [extension](AbelianIndex.md) treats abelian subgroups of index two without an exponent restriction.

## 1. Compatibility across intersections

Call $1<P\le T$ radical if $O_2(N_G(P))=P$. For every such $P$, characteristic two gives $C_G(P)\le P$, hence $Z(T)\le P$. Write $D=N_G(P)$ and $H=D/P$. Then $O_2(H)=1$ and $H$ acts **faithfully** on $P/\Phi(P)$. In fact the kernel upstairs of the action on $P$ is $C_G(P)\le P$, and the kernel in $\operatorname{Aut}(P)$ of the action on $P/\Phi(P)$ is a $2$-group by [I, Lemma 2.4](../../OddOrder/02-solvable.tex#L185-L209). The kernel in $D$ on this quotient is therefore a normal $2$-group, necessarily $P$ since inner automorphisms of $P$ act trivially there.

**F1.** Suppose a homomorphism $\theta:T\to\mathbf F_2$ is invariant under $N_G(T)$. Give every Sylow subgroup $S$ its conjugate map $\theta_S$. If $\theta\ne0$, there exists a nontrivial proper radical $P<T$ for which $\theta|_P$ has at least three conjugates under $D$. One may take $N_T(P)\in\operatorname{Syl}_2(D)$. Its image $W=N_T(P)/P$ fixes $\theta|_P$ and acts freely on the other restrictions. All restrictions in this orbit come from Sylow subgroups through $P$.

*Proof.* Suppose first that $\theta_S,\theta_U$ agree on $S\cap U$ for all Sylows $S,U$. Then elements of $T$ that are conjugate in $G$ have the same $\theta$-value. The following version of transfer needs only this equality. Choose representatives $a_i$ of the right cosets $Ta_i$ and write $a_i g=b_i(g)a_{i\cdot g}$ with $b_i(g)\in T$. The sum $\sum_i\theta(b_i(g))$ is a homomorphism, by multiplying first by $g$ and then by $h$ and permuting the second set of indices. For $g\in T$ a cycle of length $m$ contributes $\theta(a_i g^m a_i^{-1})=m\theta(g)$ by telescoping and the preceding equality. Thus the sum gives $[G:T]\theta(g)=\theta(g)$, impossible since $G$ is perfect. This repeats the cycle argument of [I, Theorem 2.18](../../OddOrder/02-solvable.tex#L878-L940) without assuming that $T$ controls all fusion.

Choose a pair $S,U$ with disagreement on $P=S\cap U$ maximizing $|P|$. The intersection is nontrivial and proper. For every Sylow $S'$ through $P$, $N_{S'}(P)>P$. Extending this normalizer to a Sylow $R$ of $D$, each ambient Sylow containing $R$ gives the same restriction to $P$ as $S'$ by maximality. Any two such $R$ contain $O_2(D)$, so $O_2(D)>P$ would force all restrictions equal. Consequently $P$ is radical. Every Sylow $R$ of $D$ gives a unique restriction by extending it to an ambient Sylow. The action of $D$ is transitive on the restrictions. For each $R$, an ambient Sylow $T'$ containing $R$ has $N_{T'}(P)=R$ and gives an $R$-fixed restriction. Conjugate such a $T'$ back to $T$.

The orbit has odd length since its stabilizer contains a Sylow. It contains more than one member. Any nontrivial $2$-subgroup of $H$ fixes exactly one restriction, by extending its full preimage to Sylow subgroups of $D$ and using the same maximality. Indeed, if it fixes a restriction, it lies in a Sylow of that stabilizer and this Sylow is a Sylow of $H$ giving the indicated restriction by conjugacy in the stabilizer. This proves F1. $\square$

**F2.** Suppose $1\ne U\le\Omega_1 Z(T)$ is invariant under $N_G(T)$ and under $N_G(P)$ for every proper radical $P<T$. This is impossible.

*Proof.* Take the labels obtained by conjugating $U$. P1 supplies a proper radical intersection $P$ with two different labels through it, conjugating one of the Sylows to $T$. All labels through $P$ are conjugate by $N_G(P)$, contrary to invariance. $\square$

## 2. Two elementary facts about transvections

**F3.** Let a group $H$ with $O_2(H)=1$ act faithfully on a binary space $X$. Suppose a nontrivial Sylow $W$ consists of the identity and transvections with a common center line. Then $|W|=2$. The same holds with a common fixed hyperplane.

*Proof.* Write a transvection as $v\mapsto v+\alpha(v)c$ where $0\ne c\in\ker\alpha$, $\alpha\ne0$. The center line here means the image of the difference from the identity, spanned by $c$. If $H$ preserves the common line, the transformations acting trivially on the line and quotient form a normal elementary abelian group in its stabilizer. This would put $W$ in $O_2(H)$. Thus a conjugate Sylow has a different center $c'$.

For a nonidentity transvection of $W$ with functional $\alpha$ and one of that conjugate with functional $\alpha'$, both $\alpha(c')$ and $\alpha'(c)$ must equal one. Otherwise the two maps stabilize a flag consisting of one of the lines, their common plane and $X$, acting trivially on each successive quotient. They generate a $2$-group by upper unitriangularity, so must have a common center line inside some Sylow, a contradiction. For fixed $c'$, the functionals arising in $W$ including zero form an additive group with every nonzero member taking value one there. Hence $|W|=2$. Apply the result to the dual action for the second assertion. $\square$

**F4.** If instead $|W|=2$ and its involution acts by a transvection, then $H$ contains exactly three involutions. They generate a group acting as $S_3$ on the plane $B$ spanned by their centers and trivially on the common fixed subspace $U$, with $X=B\oplus U$. Both summands are $H$-invariant. The group is generated by these involutions together with $N_H(W)$.

*Proof.* Every involution is Sylow and conjugate to the given one. Two distinct involutions cannot have the same center or the same axis as they would generate a four. The cross-evaluations above equal one for every pair. Conjugating one by a second gives a third, with center vector the sum of theirs and functional the sum of theirs. The functional of a fourth would have to take value one on each of three vectors summing to zero. Thus there are exactly three, and the plane and common fixed subspace are complementary by the two cross-evaluations. The two distinct transpositions on the plane generate $\mathrm{GL}_2(2)$ and conjugate the three involutions transitively. Matching any conjugation of $W$ by this subgroup leaves an element of the normalizer. $\square$

## 3. Excluding a Frattini subgroup of order two

By P2 the Sylow $T$ is nonabelian. Suppose $|\Phi(T)|=2$ and put $\langle z\rangle=\Phi(T)=T'$. For any proper radical $1<P<T$, since $Z(T)\le P$ we have $P\triangleleft T$. If $\Phi(P)\ne1$ then $\Phi(P)=\Phi(T)$, and $T$ acts trivially on $P/\Phi(P)$, impossible by §1. Thus $P$ is elementary. Every nonidentity element of the Sylow $T/P$ of $D/P$ acts faithfully by a transvection on $P$ with common center $z$. F3 gives $[T:P]=2$.

There is such a $P$ by P1. For $x\in T\setminus P$, the map $p\mapsto[p,x]$ has image $\langle z\rangle$ and kernel $Z(T)$, which lies in $P$. Since $x^2\in\langle z\rangle$, replacing it by $xp$ for a suitable $p$ makes it an involution. Take $y\in P$ with $[y,x]=z$. Then $x,y$ generate a dihedral group of order eight, as $xy$ has order four. With a vector-space complement $E$ to $\langle z\rangle$ in $Z(T)$ we have

$$
 T=\langle x,y\rangle\times E,\qquad
 A=Z(T)=\langle z\rangle\times E,\qquad k=\dim A\ge2 .
$$

Indeed $P=A\langle y\rangle$, and $E=1$ would contradict the rank assumption. The only elementary abelian subgroups of index two are $P_1=A\langle x\rangle$, $P_2=A\langle y\rangle$, as the third coset outside $A$ consists of elements of order four. Put $M=N_G(T)$. It preserves both $P_i$, since $T$ does and $M/T$ is odd.

For each radical $P_i$, apply F4 to $H_i=N_G(P_i)/P_i$ acting on $P_i$. Its plane $B_i$ contains $z$, and $B_i\cap A=\langle z\rangle$ since $A$ is the fixed hyperplane of $T/P_i$. The complementary $U_i$ is a hyperplane in $A$. The action of $N_G(P_i)$ is generated by transformations fixing $U_i$ pointwise and the action of $M$, since the preimage of $N_{H_i}(T/P_i)$ is $M$. In particular $M$ preserves each $U_i$.

If the intersection of these $U_i$ is nonzero, it is invariant under $M$ and under every proper radical normalizer, contradicting F2. Therefore $k=2$ and both $P_i$ are radical. The space $T/\Phi(T)$ has dimension three. The images of $B_1,B_2$ span at most two dimensions, so choose a nonzero linear form vanishing on both images. Its pullback $\theta:T\to\mathbf F_2$ is $M$-invariant. In fact $M$ fixes $A/\Phi(T)$ and acts trivially on $T/A$ by preserving the two distinct lines $P_i/A$. Thus its image on $T/\Phi(T)$ is a $2$-group and is also a quotient of the odd group $M/T$. Moreover $\theta|_{P_i}$ is fixed by $N_G(P_i)$, since every displacement of each generating involution of F4 lies in $B_i$. This contradicts F1 and proves $|\Phi(T)|\ge4$.

## 4. Excluding an elementary abelian subgroup of index two

Suppose $E$ is elementary abelian of index two in $T$. For $x\notin E$ we have $Z(T)=C_E(x)$, and $[E,x]\le Z(T)$ since $x^2\in E$ and $E$ has exponent two. Thus $T$ has class two. Two different elementary abelian index-two subgroups in any nonabelian $2$-group generate it and intersect in its center, of index four. Taking generators outside that center from the two subgroups gives two involutions with a single central commutator of order two. The squares and commutators of the whole group lie in the line generated by that commutator. This would give $|\Phi(T)|=2$, already excluded. Hence $E$ is unique.

Use $\theta:T\to T/E\simeq\mathbf F_2$ in F1. At the resulting $P$, the restriction is nonzero, since the zero form has a singleton orbit. All kernels in its orbit are elementary abelian subgroups of index two in $P$. A nonabelian group has at most two such subgroups. Indeed if there are two, the preceding argument gives the central quotient of order four. The product of the two generating involutions has nontrivial square, and multiplying it by any element of the elementary center preserves that square. This excludes the third candidate. The orbit in F1 has at least three members, so $P$ is abelian. As it contains $Z(T)$ and an $x\notin E$, one has $P\cap E=C_E(x)=Z(T)$. Its index-two elementary kernel $Z(T)$ is distinct from another elementary kernel, so $P$ is elementary as the product of two commuting elementary groups.

Now $T'\le Z(T)\le P$, hence $P\triangleleft T$. All nonidentity members of $T/P$ act on $P$ by transvections fixing the common hyperplane $Z(T)$ pointwise. F3 gives $|T:P|=2$, contradicting the uniqueness of $E$.

## 5. Sectional and local ranks

Every elementary abelian $2$-section is a quotient of a $2$-subgroup, by taking a Sylow subgroup of the upper group of the section. Its rank is bounded by the dimension of that $2$-subgroup modulo its Frattini subgroup. Conjugate it into $T$. For $T$ itself this dimension is at most $s-2$ by §3. For an index-two subgroup it is at most $s-2$ by §4, and for all smaller subgroups the order bound suffices. This proves the upper bound in (F).

For the lower bound take a full $2$-local $D$, $Q=O_2(D)$, and an elementary abelian $p$-subgroup $B\le D$ of rank $a$ at an odd prime. The action on $X=Q/\Phi(Q)$ is faithful on $B$, since the kernel in $D$ is a $2$-group by characteristic two and I, Lemma 2.4. In a composition series of $X$ as a binary $B$-module, $B$ acts faithfully on the sum of the factors. Indeed the simultaneous kernel is upper unitriangular, hence a $2$-group.

On each irreducible factor $Y$ the binary algebra generated by the image of $B$ and the identity is a finite field. It is commutative, every nonzero member is invertible since kernel and image are invariant, and the inverse is a power by finiteness. The orbit of a nonzero vector under this field is all of $Y$ by irreducibility, so the field has order $2^{\dim Y}$. A nontrivial image of $B$ has order $p$ since its elements are roots of $x^p-1$ in that field. Hence $\operatorname{ord}_p(2)$ divides $\dim Y$ for every such factor. At least $a$ factors are nontrivial by faithfulness, proving

$$
 a\operatorname{ord}_p(2)\le\dim X\le \sigma.
$$

Choosing an attaining local proves (F). In particular $s\ge5$ on all three branches. A local elementary $3$-rank of four forces $s\ge10$. A local elementary $5$-rank of three forces $s\ge14$.

## 6. Arithmetic and scope

The arguments use [I, Theorem 1.4](../../OddOrder/01-arithmetic.tex#L180-L269), [I, Lemmas 2.1–2.4](../../OddOrder/02-solvable.tex#L58-L209) and the indicated cycle calculation. They are uniform in $n=|G|$. All intersections and maximal pairs come from masks below $2^n$, maps and linear forms from finite lists on the relevant group or vector space. A restriction to subgroups is tested on their common labels. Sylow extension, evaluation of transvections on the chosen vectors and the kernel tests use elements of the specified normalizers. A binary vector space of dimension $m\le n$ is represented by binary words. Its endomorphism algebra has at most $2^{m^2}$ entries. An invariant composition series is obtained by choosing a maximal proper invariant subspace successively, with at most $m$ strict steps, and the finite algebra is formed by adjoining sums and products to closure. The bound on the number of roots follows by division by the linear factor at each distinct root. The multiplicative order can be found among exponents $1$ through $p-1$ by the order formula in the units modulo $p$. These are finite inductions, also for the two rank estimates. No test on a finite range of simple groups is substituted for the universal assertion.
