# Reducing the paired obstruction to Sylows and their largest intersections

**Result.** In [the B1 ordered-pair theorem](../B1/ordered-pair.md), it suffices to test normalizers on precisely the lists $\mathcal D_r$ of [the B1 noncovering theorem](../B1/odd-order.md). The same lists also suffice for the case with no pair. In particular a single upstream goal now concerns these normalizers in a minimal odd simple group. The existence and classification of suitable maximal overgroups of these normalizers remain open.

## 1. Statement

Assume $G$ is a nonabelian simple group of odd order and every proper subgroup is solvable. For each prime $r$ dividing $|G|$, form the list $\mathcal D_r$ consisting of

* every Sylow $r$-subgroup, and
* every intersection of two **distinct** Sylow $r$-subgroups of largest possible order at $r$, provided that order is greater than one.

Call a maximal subgroup *allowed* if it is split Frobenius, or if it is conjugate to one of a specified pair $S,T$ satisfying assumptions 1 and 2 of the ordered-pair theorem. The latter possibility is omitted in the no-pair case. In detail the pair is
$$
 S=P\rtimes(U\rtimes B),\qquad T=Q\rtimes(V\rtimes A).
$$
Here $q<p$ are odd primes, $P,Q$ are elementary abelian of orders $p^q,q^p$, and $A=C_P(B), B=C_Q(A)$ have orders $p,q$. The nontrivial abelian $p'$-group $U$ admits the fixed-point-free action of $B$ and acts nontrivially on $P$, with $U\rtimes B$ irreducible on $P$. The analogous assumptions hold on the other side. A split Frobenius group is $H\rtimes E$ with both factors nontrivial and every nonidentity element of $E$ acting without nonidentity fixed points in $H$.

**Theorem.** Suppose that for every $r$ and every $D\in\mathcal D_r$ some allowed maximal subgroup contains $N_G(D)$. In the paired case every nontrivial elementary abelian subgroup has normalizer inside an allowed maximal subgroup. In fact the same holds for every nontrivial prime-power subgroup. Consequently the above assumptions are contradictory by the ordered-pair theorem in the paired case and by the noncovering theorem otherwise.

The assertion with a pair requires the **same pair of conjugacy classes** throughout. It is enough to specify $S,T$ up to simultaneous conjugation once the mutual positions of $A,B$ in the hypotheses hold. In particular the result does not say that an arbitrary choice of two nonsplit local subgroups produces the required pair.

We write $X^g=g^{-1}Xg$. We use [B1, odd-order §§2–3](../B1/odd-order.md) for the finite split Frobenius facts. A split kernel $H$ is nilpotent and has order prime to $|E|$. Its Sylows are Sylows of $G$ with normalizer the split maximal. All Sylows of $E$ are cyclic. Call a prime *covered* when it divides the order of some split kernel. Conjugacy of Sylows shows that for a covered prime every Sylow lies in such a kernel and has the corresponding maximal as its full normalizer.

## 2. Coprime generation

We use two instances of a single elementary calculation. Suppose an abelian $r$-group $R$ of exponent $b$ acts on a solvable $r'$-group $Y$. Then
$$
   Y=\left\langle C_Y(L):L\le R,\ [R:L]\le b\right\rangle . \tag{1}
$$

For $Y$ elementary abelian, extend its vector space to a splitting field for $X^b-1$. This polynomial is separable. The commuting matrices can be simultaneously diagonalized by diagonalizing successively on invariant eigenspaces. Each common weight has kernel of index at most $b$ since its values are roots of $X^b-1$. The fixed subspaces for the indicated kernels thus span the whole space. Their span already has full dimension over the base field by row reduction on the defining systems and on the combined bases. For general solvable $Y$ take a nontrivial characteristic elementary abelian subgroup $V_0$, obtained by taking elements killed by one prime in the last nontrivial derived subgroup. Use induction on $Y/V_0$ and the elementary calculation on $V_0$. Every $L$-fixed coset lifts to an $L$-fixed element since its size is prime to $r$. This proves (1).

We also use $C_X(F(X))\le F(X)=\prod_s O_s(X)$ in a solvable group, with the finite proof in [Normalizer §2](Normalizer.md). If $R$ is an abelian Sylow $r$-subgroup of such a group $X$, then
$$
                  X=O_{r'}(X)N_X(R).                                \tag{2}
$$
Indeed modulo $O_{r'}(X)$ the Fitting subgroup equals the $r$-core since an $r'$-core in the image would lift to an $r'$-group. This Fitting subgroup lies in the image of $R$, so is centralized by that image. Self-centralization gives equality and hence normality of the image of $R$. Sylow conjugacy in the preimage gives (2).

## 3. The initial trivial intersections

In the rest of the proof take the paired case. As in the first part of [B1, ordered-pair §1](../B1/ordered-pair.md), maximality and the normalizer condition give $N_G(P)=S$, $N_G(Q)=T$, and $P,Q$ are Sylow in $G$. Neither maximal is split Frobenius. For example a split kernel for $S$ would contain the noncyclic Sylow $P$ and then $B$ since $B$ centralizes $A\ne1$. Nilpotence would imply $C_P(B)=P$. Thus $p,q$ are uncovered. Any allowed maximal containing $P$ is $S$ since the $p$-part of $|T|$ is $p$ and $P$ is the unique Sylow at $p$ in $S$.

The distinct Sylows at $p$ intersect trivially. Otherwise take a largest nontrivial intersection $D$. Both Sylows normalize $D$ by abelianness and therefore lie in a common allowed maximal by the test. This is impossible by uniqueness. Thus for every $1\ne D\le P$ one has $N_G(D)\le S$.

Every proper subgroup $X$ containing $P$ in fact normalizes $P$. If $O_p(X)\ne1$ use the trivial intersections. Otherwise for each $s\ne p$ apply (1) with $R=P$ to $O_s(X)$. All the indicated $L$ are nonidentity since $[P:L]\le p$ and $|P|>p$. Their centralizers in $O_s(X)$ lie in $N_X(P)$ by trivial intersections and so centralize $P$ by taking commutators in $P\cap O_s(X)=1$. Hence $P$ centralizes $F(X)$, impossible by self-centralization and $O_p(X)=1$.

In particular, with $F=P\times C_U(P)$, a nonidentity $x\in F\cap F^g$ puts $P,P^g$ in the proper subgroup $C_G(x)$. Hence $P=P^g$ and $g\in S$. The reciprocal conclusions hold for $Q,T$ and $K=Q\times C_V(Q)$. This gives all trivial intersections required for [the reciprocal character estimate](../B1/paired-characters.md).

We can now use [ordered-pair §§2–3](../B1/ordered-pair.md). Those sections classify the two actions and describe allowed overgroups of $UB,VA$, using only the initial hypotheses and the trivial intersections just proved. In particular $V$ is a cyclic scalar group of order $v=(q^p-1)/(q-1)$, with each prime divisor exceeding $2p$. The possibilities on the $S$ side are the faithful cyclic scalar model, the case $p=5,q=3$ with $|U|=7\cdot31$ and $|C_U(P)|=7$, and the split model treated next.

For later use, any split Frobenius maximal containing $UB$ has $U$ in its kernel. The same holds for $VA$ and $V$ **even if** $C_U(P)\ne1$. Indeed the abelian image of $V$ in the complement is cyclic, with prime factors different from $p$. The element of order $p$ induced by $A$ centralizes each cyclic Sylow subgroup of this image by [odd-order Lemma 2.3](../B1/odd-order.md). Since $[V,A]=V$, the image is trivial. The trivial-kernel hypothesis in the reciprocal part of ordered-pair Lemma 3.2 is needed for the more precise description of the complement.

## 4. The split model and its rank-two Sylows

Here $q=3$, $p\equiv11\bmod12$ and $U$ is the group of determinant-one diagonal matrices with square entries on three coordinate lines in $P$, permuted cyclically by $B$. Put $a=(p-1)/2$. Fix a prime $r\mid a$ and let $b$ be the $r$-part of $a$. Thus $r\ge5$, $r<p$ and $r\nmid|T|$. Write $R$ for the Sylow $r$-subgroup of $U$. It is a product of two cyclic groups of order $b$.

For each coordinate let $D_i\le R$ be the kernel of that diagonal entry and $Z_i\le D_i$ the subgroup of order $r$. The $D_i$ are cyclic of order $b$, pairwise intersecting trivially. The three $Z_i$ are the singular lines of [ordered-pair §4](../B1/ordered-pair.md). Write $X_i=C_P(Z_i)$, the full $i$th coordinate line of order $p$, which is also $C_P(D_i)$.

### 4.1. Exact size of a largest intersection

In $S$ any two **different** Sylow $r$-subgroups intersect in order at most $b$. Indeed they are conjugate to $R,R^x$ for $x\in P$ since $UB$ normalizes $R$. Their intersection is $C_R(x)$ by projecting to $S/P$. A nonzero coordinate of $x$ puts this centralizer in the corresponding $D_i$.

Choose a global Sylow $r$-subgroup $J$ containing $R$. Each $1\ne x\in X_i$ moves $J$ by conjugation. When $J=R$, a translation normalizing $R$ centralizes it, and $C_P(R)=1$. If $J>R$, the Sylow test gives a split Frobenius maximal over $N_G(J)$ since neither $S$ nor $T$ has a large enough $r$-part. Then $J$ lies in the kernel by noncyclicity. An $x$ normalizing $J$ would belong to that kernel since it centralizes $D_i\ne1$, contradicting $p$ uncovered. In particular $D_i\le J\cap J^x$, so the largest intersection order $d$ of distinct Sylows at $r$ is at least $b$.

Take a pair $J_1,J_2$ attaining $d$ with intersection $L$. Both $N_{J_j}(L)$ properly exceed $L$ by normalizer growth. They cannot lie in a single $r$-subgroup. Extending such a group to a Sylow would make both $J_j$ equal to that Sylow by the definition of $d$. Apply the intersection test to $N_G(L)$. Its allowed maximal cannot be a split Frobenius group. If $r$ is in the kernel, there would be a single Sylow. Otherwise the Sylows in this maximal are cyclic, so $N_{J_1}(L)$ is cyclic. Then $L$ is characteristic in $N_{J_1}(L)$, making that normalizer self-normalizing in $J_1$ and thus equal to $J_1$. This contradicts the noncyclicity of $J_1$. Hence the allowed maximal is a conjugate of $S$. Its two Sylows containing the indicated normalizers must be distinct. Their intersection has size at most $b$ by the first paragraph, proving
$$
                      d=b,\qquad J\cap J^x=D_i\quad(1\ne x\in X_i).   \tag{3}
$$

In particular $R$, of size $b^2>b$, lies in a **unique** global Sylow $J$. If $L\le R$ has order at least $b$, either it lies in this unique Sylow alone and $N_G(L)\le N_G(J)$, or $|L|=b$ and $L$ itself is a largest intersection. In both cases $N_G(L)$ lies in an allowed maximal, and the maximal contains $R$ since $R$ is abelian.

### 4.2. Centralizer of a singular line

Fix $i$, put $C=C_G(Z_i)$ and $X=X_i$. The proper solvable group $C$ contains both $R$ and $X$. Also $X$ is Sylow at $p$ in $C$. Indeed $N_C(X)\le C\cap S$ by §3, and $P\cap C=X$, so normalizer growth proves the assertion. Since $O_r(C)R$ is an $r$-group containing $R$, it lies in $J$. For $1\ne x\in X$, normality in $C$ therefore gives
$$
                       O_r(C)\le J\cap J^x=D_i.                        \tag{4}
$$

For each $s\ne p,r$ put $Y=O_s(C)$. Formula (1) gives generation by $Y_L=C_Y(L)$ for $L\le R$ with $|L|\ge b$. Each $Y_L$ is normalized by $R$ and $R Y_L\le N_G(L)$. In the allowed maximal from §4.1 there are just two possibilities.

* For a conjugate $S^z$, the subgroup $R$ lies in $(PU)^z$. If $s=q$, the commutator $[R,Y_L]$ lies in both $Y_L$ and $(PU)^z$ and is trivial. Otherwise $Y_L$ also lies in $(PU)^z$, so the commutator lies in $P^z\cap Y_L=1$.
* For a split Frobenius maximal the noncyclic $R$ lies in the kernel. Since $Y_L$ centralizes $L\ne1$, it too lies in the kernel. The kernel is nilpotent, so again $[R,Y_L]=1$.

This proves $[R,Y]=1$ for every indicated $s$. If $O_p(C)=1$, (4) would now make $R$ centralize $F(C)$. Self-centralization forces $R\le O_r(C)\le D_i$, impossible by orders. Hence $O_p(C)=X$, and
$$
                       C_G(Z_i)=C\le N_G(X)\le S.                     \tag{5}
$$
This reasoning uses the full cyclic $D_i$ for (3) and the order-$r$ line $Z_i$ for (5). It works when $b>r$ as well as when $b=r$.

### 4.3. The full Sylow and its smaller normalizers

If $g$ carries $Z_i$ to $Z_j$, (5) puts $C_G(Z_j)$ in $S\cap S^g$. In particular this intersection contains $X_j\ne1$. The trivial intersections for $P$ force $g\in S$. If $J>R$ take $g\in N_J(R)\setminus R$. Then $g\notin S$ since $R$ is Sylow in $S$. Its action on the $r+1$ lines of the elementary abelian plane $\Omega_1(R)$ has orbits of length one or $r$. If one of the three singular lines is fixed use $g$ itself. Otherwise two lie in the same orbit of length $r$, so $g^j$ carries one singular line to another for some $1\le j<r$. This puts $g^j$ and therefore $g$ in $S$, impossible. Thus $J=R$.

The Sylow test now yields $N_G(R)=UB$. Indeed it contains $UB$, and if the allowed maximal is a conjugate of $S$ use ordered-pair Lemma 3.1 and its consequence since $R$ is characteristic in $U$ and $C_P(R)=1$. In the split Frobenius case ordered-pair Lemma 3.2 puts $U$ in its kernel $H$ and gives complement order $q$ or $pq$. The other Sylow factors of $H$ centralize $R$, hence lie in $S$ by (5). Thus $U\le H\le S$, so $H=U$ since $p,q$ are uncovered. Complement order $q$ would give $UB<S$, contradicting maximality. Order $pq$ would give a free action of a group of order $p$ on $\Omega_1(R)\setminus\{1\}$, impossible as $p\nmid r^2-1$ by $r\le(p-1)/2$.

For every $L\le R$ of order at least $b$ we now have $N_G(L)\le S$. A split Frobenius maximal containing $R$ would have $R$ as a full kernel Sylow and therefore equal $N_G(R)=UB<S$, impossible. If $R\le S^z$, conjugating $R$ to $R^z$ inside $S^z$ and using $N_G(R)\le S$ gives $S^z=S$. Explicitly, $R^y=R^z$ with $y\in S^z$ gives $yz^{-1}\in S$ and $zyz^{-1}\in S$, so $z\in S$.

For any $1\ne D\le R$ take $C=C_G(D)$. This solvable group contains $R$ as an abelian Sylow. Formula (1) on $O_{r'}(C)$ shows $O_{r'}(C)\le S$ by the preceding paragraph. Then (2) gives $C\le S$. Finally every element normalizing $D$ carries $R$ to a Sylow in $C$, so Sylow conjugacy in $C$ gives $N_G(D)\le C N_G(R)\le S$. This completes the rank-two case.

## 5. The remaining primes

For primes $p,q$ the normalizer conclusion was proved in §3. In the exceptional kernel model the subgroup $C_U(P)$ of order seven is normal in $S$ and its normalizer equals $S$ by maximality. It is Sylow in $G$ by normalizer growth, so this prime is also settled. All these primes and those in §4 have the additional property that each order-prime subgroup has its centralizer in a conjugate of $S$ or $T$.

For all other primes $r$, the Sylow $r$-subgroups in $S$ and $T$ are cyclic. When nontrivial, they act by field scalars with every nonidentity element fixing only zero on the respective translation space. We show by increasing $r$ that every nonidentity $r$-subgroup has normalizer in an allowed maximal. We retain the additional conclusion that each subgroup of order $r$ has centralizer either in a conjugate of $S,T$ or in a split kernel.

**Covered primes.** Distinct Sylows at $r$ intersect trivially. Indeed apply the largest-intersection test as in §4.1. The single-Sylow case is impossible there. In all other cases the Sylows in the allowed maximal are cyclic. As before the maximal intersection would be characteristic in a global Sylow $J$, so $N_G(J)$ lies in the allowed maximal. But $N_G(J)$ is itself a split maximal with $r$ in its kernel by coverage. This contradicts the choice of case. Thus for $1\ne D\le J$ we have $N_G(D)\le N_G(J)$ and $C_G(D)$ lies in the kernel by freeness.

**Uncovered primes with a Sylow normalizer inside $S$ or $T$ up to conjugacy.** Let $J$ be a global Sylow at $r$ and take first $N_G(J)\le S$, conjugating also inside $S$ so $J$ is the Sylow in $U$. Then $J$ is cyclic and $N_G(J)=UB$ since $C_P(J)=1$. If there were a nontrivial largest intersection $D$ with another Sylow, take the first Sylow to be $J$ by conjugacy. Then $D$ is characteristic in $J$, so $UB\le N_G(D)$. The allowed maximal over this normalizer cannot be split Frobenius since $U$ would lie in its kernel by §3, making $r$ covered. It cannot be a conjugate of $T$ by ordered-pair Lemma 3.1. In a conjugate of $S$ the same lemma and its consequence give $N_G(D)=UB$, since $D$ is characteristic in $U$ and $C_P(D)=1$. This contradicts the presence there of both distinct Sylows normalizing $D$, as $J$ is normal and Sylow in $UB$. The argument for $T$ interchanges the two sides. Thus in this case again the Sylows intersect trivially and every nonidentity subgroup of $J$ has normalizer inside $N_G(J)$.

**Remaining possible case.** By the Sylow test $N_G(J)$ lies in a split Frobenius maximal whose kernel has order prime to $r$. Conjugate the complement $E$ to contain $J$. Then $J$ is cyclic and $N_G(J)\le E$ by [odd-order Lemma 2.1](../B1/odd-order.md). The argument of [odd-order Lemma 3.3](../B1/odd-order.md) gives a smaller prime $s$ and an element $x$ of order $s$ in $N_G(J)$ centralizing $J$. In detail the action on $J$ is nontrivial by Burnside transfer and simplicity. Its order is prime to $r$ since $J$ is abelian and Sylow. Any prime divisor $s$ of this image order divides $r-1$. Take **any** element of order $s$ in $N_G(J)$. It centralizes $J$ by odd-order Lemma 2.3.

By induction $C_G(x)$ lies either in a split kernel or in a conjugate of $S$ or $T$. In the first case $J\le C_G(x)$ makes $r$ covered. In the second $J$ lies in that conjugate, so by conjugating the configuration we may place it inside $U$ or $V$ as a Sylow. Then $N_G(J)$ contains $UB$ or $VA$. By §3 the split maximal over $N_G(J)$ must contain $U$ or $V$ in its kernel. This again makes $r$ covered. The contradiction finishes the induction.

Conjugating an arbitrary nontrivial prime-power subgroup into a Sylow now gives the claimed normalizer coverage. This proves the theorem.

## 6. Arithmetic and remaining dependency

The tests use subgroup masks of the original table, at most $2^{|G|}$, and pairs of masks to find a largest intersection. In (1) a splitting field can be obtained by at most $b$ successive adjunctions of degree at most $b$, giving a bound $\ell^{b^b}$ over a base field of size $\ell$. Base-field rank tests and all systems for centralizers use dimensions at most the group order. The induction in §5 tests primes in increasing order up to $|G|$, recording for each subgroup the indicated maximal or kernel in a finite list. These bounded computations permit the existential trace induction of the arithmetic manuscript. The result is a paper argument, with no formal derivation here.

For the upstream step it is enough to produce, for a hypothetical minimal odd simple group, at most one pair satisfying the two structural assumptions and allowed maximal overgroups for the listed normalizers. The proof above supplies no such production. In particular no catalogue hypothesis is invoked on the ambient simple group.
