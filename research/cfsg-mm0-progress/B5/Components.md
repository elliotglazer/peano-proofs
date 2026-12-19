# B5 · Lifting components and selecting a maximal one

This note gives a finite-table reduction for the component branch in §30 of the [paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). Its results are paper proofs with the explicit inputs below. They do not assert a completed proof of B5 or a machine-checked derivation.

The input is a finite nonabelian simple $G$ of 2-rank at least three with $K_C(G)$, and some involution $t$ such that
$$
H_t/O(H_t),\qquad H_t=C_G(t),\qquad O(X)=O_{2'}(X)
$$
has a component. The desired output $C(G)$ is a certificate of indexed exhaustiveness. A component is a subnormal perfect subgroup $L$ for which $S_L=L/Z(L)$ is nonabelian simple. An involution always has order exactly two. The argument uses only the involution centralizers among the 2-locals.

## Result and assumptions

For each $H=H_t$, each component $\bar K$ of $H/O(H)$ has its **canonical lift** $K$, the terminal derived subgroup of the full preimage of $\bar K$. Consider the following assumptions.

* **Odd-order input.** The odd cores in question are solvable and the simple quotients of the components have even order. Both follow from B1. Given the exclusion of simple odd-order groups, a smallest nonsolvable odd-order subgroup section would have to be simple, since solvability is inherited by extensions. This minimum is among sections of the fixed table.
* **Rank input.** The simple quotients $S_L$ of even order have rank at least two. This is the assertion of the [B3 rank-one exclusion](../B3/RankOne.md).
* **Lifting input.** Each $K$ as above centralizes $I=K\cap O(H)$. Section 2 gives an equivalent obstruction in terms of a module over an odd field. This remains an open input in general.
* **Automorphism input.** For each component $L$ of each $H_t$, $|\operatorname{Out}(S_L)|<|S_L|$. It suffices to check that each such $S_L$ is two-generated. In this step there is no need for a proof that the whole outer automorphism group is solvable. Section 3 gives a further restriction on where the input can be needed.

Under these assumptions at least one of the following configurations exists.

1. A component $K$ of $C_G(z)$ with $z$ an involution in $K$ and Sylow 2-subgroups of $K$ generalized quaternion of order at least eight.
2. A quasisimple $J$ of 2-rank at least two with even centralizer such that **every** involution $u\in C_G(J)$ has $J$ as a component of $C_G(u)$. Call this property universality. Either $J$ is standard in the sense of the [source definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Foundations/FullStandardCore.lean), or it lies in a family of at least two pairwise commuting conjugates satisfying the restrictions of §5.

Moreover if in case 2 the rank of $C_G(J)$ is strictly smaller than the rank of $J$, then the standard case must hold. For a standard $J\cong A_m$, $m\ge12$, with $C_G(J)\cong A_4$, [the accompanying recognition argument](Alternating.md) finishes B5.

## 1. Component calculations

Every proper normal subgroup of a quasisimple $L$ is central. Indeed if its image in $S_L$ is full, multiplying it by the center gives $L$ and taking commutators puts $L$ back into the subgroup. Every nontrivial perfect subnormal subgroup of $L$ equals $L$, by the last proper normal step. A nontrivial image of $L$ is quasisimple with the same simple quotient, since its kernel is central and the center of the image projects trivially to the simple quotient.

If $J$ is a component of $X$ and $N$ is normal in $X$, either $J\le N$ or $[J,N]=1$. In the latter case to be proved, $J\not\le N$. If $J$ is normal, $[J,N]\le J\cap N\le Z(J)$, and conjugation by any element of $N$ gives a central correction homomorphism out of the perfect $J$, hence the identity correction. Otherwise choose a proper normal $M$ of $X$ containing $J$. Induction on a subnormal chain gives $[J,N\cap M]=1$. For $g\in N$, both $J$ and $J^g$ centralize $N\cap M$. Thus $j^{-1}j^g$ lies in $Z(N\cap M)$, and again the correction homomorphism is trivial. Two distinct components commute. If one is normal apply what was just proved. Otherwise pass to a proper normal subgroup containing the first when it contains the second too, and use the same dichotomy when it does not. Restricting any subnormal chain to an intermediate subgroup containing its bottom is legitimate by intersection.

Write $E(X)$ for the product of all components. They commute pairwise, and a factor intersects the product of the others in its center or a subgroup thereof. In particular
$$
E(X)/Z(E(X))=\prod_L S_L
$$
with one simple factor for each component. To see this, a product is central exactly when each coordinate centralizes its own factor. Components are permuted by all automorphisms.

## 2. The obstruction to lifting

Put $O=O(H)$, $\pi:H\to H/O$, $U=\pi^{-1}(\bar K)$ and $K=U^{(\infty)}$, using at most $|U|$ derived steps. This $K$ is perfect, subnormal and maps onto $\bar K$. Moreover every subnormal $J$ in $H$ with image $\bar K$ contains $K$. Indeed $U=JO$. Intersect a subnormal chain of $J$ with $U$. The quotient at each step is an image of a subgroup of $O$, since every group $B$ in the chain equals $J(B\cap O)$. Hence each step is solvable, and a perfect subgroup starting inside $U$ lies in all the steps. This proves uniqueness of the minimal subnormal lift in [IsTwoPComponent](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentTypeDefs.lean).

We have $I=O(K)$. Indeed $I$ is normal of odd order in $K$. In the other direction the characteristic odd core of $K$ is subnormal in $H$ and hence lies in $O$, by the successive core argument of §5 of the paper. Then $K$ is a component if and only if $[K,I]=1$. For the forward implication $I$ is proper normal and hence central. For the converse if $I$ is central, the preimage of $Z(\bar K)$ is central as well, since a commutator in $I$ defines a homomorphism to $I$ when the other entry is fixed in that preimage. Perfectness kills the homomorphism. In particular the exact simple quotient is $S_{\bar K}$.

Here is a finite **equivalent failure test**. Take a chief series for $I$ relative to $K$, meaning a maximal chain of $K$-normal subgroups between $1$ and $I$. The factors are elementary abelian of odd prime order exponent. In fact each is a minimal normal section inside a solvable group, its derived subgroup is proper characteristic, and then its prime torsion is characteristic. Failure of the lifting input at $\bar K$ is equivalent to a nontrivial action of $K$ on one of these factors. If $K$ acts trivially on all factors, it centralizes them successively from the bottom. When $K$ already centralizes $B$ and acts trivially on $A/B$, the commutators $[a,k]\in B$ for fixed $a\in A$ give a homomorphism from $K$ to a central group. This proves the induction.

For the **highest** nontrivial action, let its factor be $V=A/B$ and let the image be $D\le\operatorname{GL}(V)$. Then:

* $[I,K]\le A$ by the same induction in $I/A$. Thus the image of $I$ in $D$ is central because $A$ acts trivially on $V$.
* $D$ is nontrivial and perfect. Modulo the image of $I$ it is a nontrivial image of $\bar K$, since a perfect group cannot be nontrivial abelian. The central extension argument above makes $D$ quasisimple with $S_D\cong S_{\bar K}$.
* The algebra $F$ generated by the center of $D$ over the prime field in $\operatorname{End}(V)$ is a finite field. It is commutative and each nonzero element has trivial kernel by irreducibility of $V$ as a $K$-module, hence has its inverse among its powers. Write $|F|=q=p^f$ and $\dim_F V=e$. Then $D\le\operatorname{SL}_e(q)$ by perfectness, and the central kernel of the projection to $\operatorname{PSL}_e(q)$ is exactly $Z(D)$. Thus $e\ge2$ and $S_{\bar K}$ embeds in $\operatorname{PSL}_e(q)$. No splitting-field theorem for modules is needed.
* Any elementary abelian 2-subgroup of $D$ has rank at most $e-1$. Diagonalize successively using the two projections $(1\pm a)/2$ in odd characteristic. The signs have product one by the determinant condition. Also $q^e=|V|$ divides $|O|$, and $|\bar K|q^e$ divides $|H|$.

These restrictions can eliminate a candidate by order or by a faithful projective degree bound. Existence of a module abstractly meeting the size tests is only necessary. The sufficient obstruction is its actual occurrence with nontrivial action in the indicated chief series.

The same calculation holds for a 2-local $H=N_G(P)$ under the odd-core hypothesis. In this case $K$ centralizes $P$. In $H/O$ the component $\bar K$ centralizes the normal 2-subgroup $\pi(P)$ by §1, so $[K,P]\le O\cap P=1$. The order restriction strengthens to
$$
|\bar K|\,q^e\,|P|/|\bar K\cap\pi(P)|\quad\text{dividing }|H|
$$
by counting the product in the quotient. We use only $P=\langle t\rangle$ below.

## 3. How a component moves between two centralizers

For a component $J$ of an involution centralizer write
$$
\mu(J)=(|S_J|,|J|)
$$
with lexicographic order. Consider a maximal such $\mu$. The lifting input and the initial component-type witness guarantee a nonempty list. We prove the following transfer between centralizers.

Suppose $J$ of maximal $\mu$ is a component of $H_a$ and $b$ is another involution commuting with $a$ and centralizing $J$. Then either $J$ is a component of $H_b$, or two distinct components $K,K^a$ of $H_b$ satisfy
$$
J=\{kk^a:k\in K\},\qquad
K\xrightarrow{\ k\mapsto kk^a\ }J\ \text{is an isomorphism},\qquad
|K\cap K^a|\text{ is odd}.
$$
Moreover every member of $C_G(b)\cap C_G(J)$ permutes this unordered pair. The two components are exactly those of $H_b$ that fail to centralize $J$.

### 3.1. First pass to the odd-core quotient

Put $H=H_b$, $O=O(H)$, $X=H/O$ and use bars for images in $X$. The group $J$ is a component of $C_H(a)$ by restriction. The map $C_H(a)\to C_X(\bar a)$ is onto, as conjugation by $a$ permutes the odd fiber of each fixed point. Thus $\bar J$ is a component of $C_X(\bar a)$ with simple quotient $S_J$ and order at most $|J|$. The kernel on $J$ is central by §1 and even order of its simple quotient. Put $Q=O_2(X)$ and $E=E(X)$.

First $\bar J$ centralizes $Q$. It centralizes $C_Q(\bar a)$ by §1. Here is the elementary automorphism argument needed to pass to $Q$. Let $v$ act on a finite 2-group $P$ with $v^2=1$, and $u$ be an odd-order automorphism commuting with $v$ and fixing $C_P(v)$ pointwise. Suppose $u$ acts nontrivially, and choose a smallest invariant subgroup $R$ for both actions where this occurs. Let $B=R^2[R,R]$, a proper subgroup by the existence of an index-two subgroup, so $u$ fixes $B$ pointwise. If $xB$ is fixed by $v$, write $x^v=xc$ with $c\in B$. Then $d=x^{-1}x^u$ centralizes $B$ since $u$ fixes both $B$ and its conjugates inside $R$ pointwise. Hence $d^v=c^{-1}dc=d$, so $d^u=d$ and iteration through the odd order of $u$ gives $d=1$. On the elementary abelian quotient $R/B$ this proves $u$ fixes $\ker(v-1)$. Since $(v-1)^2=0$ there and $u$ commutes with $v$, $(u-1)$ takes the quotient into this kernel. Thus $(u-1)^2=0$, forcing $u=1$ on the quotient by its odd order. Now every $x^{-1}x^u$ lies in $B$ and iteration again forces it to be 1. This contradiction proves the assertion. Apply this argument to all odd-order elements of $\bar J$. These generate $\bar J$, since the quotient by the subgroup they generate is a 2-group (take odd parts of elements) and is perfect.

We claim $\bar J\le E$. Otherwise $\bar J$ centralizes $C_E(\bar a)$ by §1. It must then normalize each component $M$ of $X$. Indeed if $\bar a$ interchanges $M$ and $M^{\bar a}$, a noncentral $x\in M$ gives $xx^{\bar a}$ with precisely those two noncentral coordinates. This support is preserved by $\bar J$, hence pointwise on the pair by perfectness. If $\bar a$ normalizes $M$, choose $x\in M$ noncentral fixed modulo $Z(M)$ by $\bar a$. The even size of $S_M$ ensures a nonidentity fixed coset by parity. Write $x^{\bar a}=xc$, $c\in Z(M)$. Here $Z(M)\le Q$ since it is characteristic in a subnormal group and $X$ has trivial odd core. If $j\in\bar J$ moved $M$, the element $x(x^j)^{-1}$ would be fixed by $\bar a$, as $c^j=c$. Its noncentral support would be the pair $M,M^j$, which again cannot be moved by $\bar J$. This contradicts the choice of $j$.

For each $M$, the lifting input supplies an actual component $K$ of $H$ with $S_K\cong S_M$. Maximality gives $|S_M|\le |S_J|$. Any nontrivial homomorphic image of $\bar J$ has order at least $|S_J|$. Thus if $|\operatorname{Out}(S_M)|<|S_J|$, the action on $S_M$ is inner. This is the only automorphism bound needed in this argument. Each automorphism of $M$ inducing the identity on $S_M$ is itself the identity by the central correction homomorphism. Consequently each element of $\bar J$ acts on all factors by conjugation with a single product in $E$. This product also centralizes $Q$ by §1.

For completeness $C_X(QE)\le QE$. Put $D=C_X(QE)$ and $Z=Z(QE)$. If $D>Z$, choose a nontrivial subnormal subgroup of $D/Z$ of least order, necessarily simple. Its preimage $U$ is subnormal in $X$, and $Z$ is a central 2-subgroup of $D$ since $Q$ and $E$ commute and the odd core of $X$ is trivial. If $U/Z$ has prime order, $U$ is abelian, giving either a 2-subgroup inside $Q$ or a nonidentity subnormal odd subgroup as in §5 of the paper. Both contradict the choice of $U$. If $U/Z$ is nonabelian simple, $U=U'Z$, $U'$ is perfect and $Z(U')=U'\cap Z$. Hence $U'$ is a component inside $D\cap E\le Z$, impossible. It follows that $\bar J\le QE$ by the inner actions just established, so $\bar J\le E$ by perfectness. This proves the claim.

**Why two generators suffice.** If $S$ is nonabelian simple with a generating pair, an automorphism is determined by the images of that pair, both nonidentity. Hence $|\operatorname{Aut}(S)|\le (|S|-1)^2$ and $|\operatorname{Out}(S)|<|S|$. For alternating simple groups there is a direct pair. For odd degree $s\ge5$, take $(1\,2\,\ldots\,s)$ and $(1\,2\,3)$. Their conjugates include all consecutive three-cycles. These generate by adjoining each new letter to the previous alternating group, using transitivity and the order bound from orbit-stabilizer. For even degree take $(2\,3\,\ldots\,s)$ and $(1\,2\,3)$. The cycles $(1\,i\,i+1)$ arise and the same induction works. For any given finite table, generating pairs can be found or excluded by bounded enumeration. Uniform two-generation of every family in the catalogue is not being assumed silently.

### 3.2. Returning to the exact subgroup

The product of the canonical lifts lies in $E(H)$ by the lifting input and maps onto $E$. Therefore $J\le E(H)O$. The quotient by $E(H)$ here is solvable, so $J\le E(H)$ by perfectness. Now decompose $E(H)$ into central products $D_i$ over the orbits of $a$ on its components. Each $C_{D_i}(a)$ is normal in $C_{E(H)}(a)$, and its product over $i$ contains the derived subgroup of the latter. Indeed when an element is fixed, each coordinate in the orbit decomposition is fixed up to a central factor. The commutator of two such elements is a product of the commutators of corresponding coordinates, each fixed exactly. Thus the perfect component $J$ lies in one $C_{D_i}(a)$ by §1, as otherwise it would commute with their product containing itself.

For a single fixed factor $K$ we have $J\le K$. If proper then $J Z(K)<K$, since $K$ is perfect. Hence $|S_J|\le |J:J\cap Z(K)|<|S_K|$, impossible. For an interchanged pair $K,K^a$, the fixed elements project onto the diagonal modulo the center. They are products of elements $kk^a$ with fixed central elements, so their derived subgroup is precisely the perfect image $\Delta$ of $k\mapsto kk^a$. This image is quasisimple, hence the nontrivial perfect subnormal $J$ contained in it equals $\Delta$. Maximality of $\mu$ forces $|K|=|J|$, giving the claimed isomorphism. If the intersection of the two factors had even order, $a$ would fix an involution there by parity on the involutions of the abelian intersection. This contradicts injectivity of the diagonal map. The description by noncentralizing components follows from the two full simple projections and §1. This completes the transfer argument.

## 4. Selection and propagation

Choose an involution $a$ and component $J$ of $H_a$ maximizing $\mu$. Among all pairs with this maximum choose one with a largest elementary abelian 2-subgroup $A\le C_G(J)$ containing $a$. Write $d=r_2(A)$, $s=r_2(J)$ and $C=C_G(J)$. A nonidentity element $v$ of $C$ killed by 2 is called good when $J$ is a component of $H_v$.

### 4.1. The quaternion exit

Suppose $s=1$. By the rank input $S_J$ has rank at least two. An odd center would give an isomorphism of a Sylow 2-subgroup with its image, which is Sylow in $S_J$. Thus $Z(J)$ has an involution $z$. The Sylow calculation in §1 of the [rank-one proof](../B3/RankOne.md) uses just uniqueness of the involution in a 2-group, together with the cyclic Sylow transfer argument to exclude a perfect group with cyclic Sylow. It gives generalized quaternion Sylow 2-subgroups in $J$. In particular $z$ is a square in $J$.

If $z$ is good we are done. Otherwise §3 gives $K,K^a$ in $H_z$ with $J$ their diagonal. Let $u\in K$ correspond to $z$ under that isomorphism. This is a central involution of $K$, $z=u u^a$, and $u^a$ is a square in $K^a$. Apply §3 again, this time to $K$ at $z$ and $u$. A diagonal alternative would require $z$ to interchange its two supporting factors in $H_u$. But $u$ is central in $H_u$ and $u^a$ is a square in $K^a\le H_u\cap C_G(K)$, a group preserving the supporting pair. Neither can induce this interchange, so $K$ is a component of $H_u$. This is the required quaternion component with $u\in K$. If $u=z$ the conclusion already holds.

### 4.2. The initial elementary abelian group

Assume $s\ge2$. Every nonidentity $b\in A$ is good. Otherwise by §3 at $a,b$ the group $A$ acts on the pair $K,K^a$, with kernel $A_0$ of index two. Every element of $A_0$ centralizes $K$ and $K^a$. In fact it fixes the diagonal pointwise, and projection onto each simple coordinate makes its action there trivial, hence trivial on the perfect factor itself. Also $A_0\cap K^a=1$ since its elements are fixed by $a$ and the two factors have odd intersection. Thus $A_0$ times a maximal elementary abelian subgroup of $K^a$ has rank $d-1+s>d$ in $C_G(K)$ and contains $b$. Here $b\in A_0$ because it is central in $H_b$. The pair $(b,K)$ has maximal $\mu$, giving a contradiction.

When $d\le s$, goodness propagates to any involution $b\in C$ commuting with a good involution $a'$. In the diagonal alternative with respect to $a',b$, the involution $b$ does not lie in $K^{a'}$ since it is fixed by $a'$ and the intersection is odd. It centralizes $K$ and $K^{a'}$, so adjoining $b$ to an elementary abelian subgroup of rank $s$ of $K^{a'}$ contradicts maximality of $d$. In a Sylow 2-subgroup of $C$ containing $a$, a central involution therefore becomes good, and then so do all its involutions. Sylow conjugacy in $C$ proves universality.

### 4.3. The large-rank case and isolated involutions

Suppose $d>s$, so $d\ge3$. Every involution $b\in C$ centralizing a four whose three nonidentity elements are good is itself good. Otherwise §3 applied at one of them and $b$ gives a pair of supporting factors, intrinsic to $J$ inside $H_b$. Each of the three good involutions must interchange that same pair, impossible because the product of two interchanges acts trivially.

Take $P$ Sylow in $C$ with $A\le P$. A 2-group of rank at least three has a normal four $U$. For clarity, choose an abelian normal subgroup $B$ of maximal order. It is self-centralizing since a larger centralizer would have a nontrivial central subgroup modulo $B$ in the 2-group $P/B$, allowing a larger normal abelian subgroup. If $B$ is noncyclic its elements killed by 2 contain an invariant plane, by finding a fixed line first there and then in the quotient by that line. If $B$ is cyclic of order $2^h$, an eight maps into $\operatorname{Aut}(B)$ with image of size at least four and exponent two. Thus $h\ge3$ and some involution $v$ induces $1+2^{h-1}$ on a generator $c$, by solving $r^2=1\bmod 2^h$. The quotient $P/B$ is abelian, so $v^g=vc^j$ and $2^h\mid(2+2^{h-1})j$ for $g\in P$. It follows $2^{h-1}\mid j$ and $\langle v,c^{2^{h-1}}\rangle$ is a normal four.

Put $T=C_P(U)$. It has index at most two, so $A\cap T$ contains a good four. The preceding propagation rule makes all involutions of $U$ good and then all of $T$ good. Choose a central involution $z$ of $P$ in $U$. If $v\in P-T$ is an involution, $R=C_T(v)$ contains $z$ and has order at least four. Indeed $T>U$ since $T$ contains a four of $A$ and, if this were $U$ and $T=U$, then $A\le T$ by commutativity, impossible. Conjugation by $v$ fixes a nonidentity coset $xU$ in $T/U$ by parity. In $x^v=xc$ the factor $c\in U$ is fixed by $v$ since $U$ has exponent two, so $c=1$ or $z$. Adjusting $x$ by a member of $U$ gives a fixed representative outside $U$.

If $R$ has another involution, it and $z$ give a good four centralized by $v$. Otherwise $z$ is a square in $R$. A diagonal alternative at $z,v$ would require $z$ to swap the two supporting factors in $H_v$, while $R\le H_v\cap C_G(J)$ preserves the pair. A square cannot swap it. Thus every involution of $P$ is good. Once again conjugacy in $C$ gives universality, with no need to assume that every involution is on an eight in its given Sylow subgroup.

## 5. Standardness and the exact residual case

For a universal $J$ of rank at least two the selection ensures $r_2(C)=d$, since any nontrivial elementary abelian subgroup of $C$ contains a good involution and was eligible for the maximum. If no conjugate of $J$ commutes with $J$, then whenever $C\cap C^g$ has even order take an involution in it. The two groups $J,J^g$ are components of its centralizer. They must coincide by §1. Since $N_G(J)\le N_G(C)$ and $|C|$ is even, this gives $N_G(C)=N_G(J)$ and odd intersections outside it. These are exactly the other conditions for standardness. In particular if $d<s$, a commuting conjugate could not fit inside $C$.

If two different conjugates commute, join all the conjugates by the relation of equality or commutation. This is an equivalence relation. Indeed if two both commute with a third, they are components of the centralizer of any involution in that third group. They coincide or commute. A class $\mathcal B$ of size at least two consists of pairwise commuting quasisimple groups. Its product $D$ is normal in its setwise stabilizer $N$. Every component of $D$ is one of these factors, by §1 since any other would centralize the product. Conversely the factors are components by normality in $D$. Thus $N=N_G(D)$ and $N<G$, since simplicity excludes a normal nontrivial product of two or more commuting components. An involution centralizing one factor of $\mathcal B$ cannot centralize a factor of another class, by the same component comparison. This gives a unique class attached to such an involution, and its full centralizer stabilizes that class.

The remaining exclusion of these configurations is the commuting-conjugate problem. The [source block argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/BlockAschbacherTheorem5.lean) invokes a theorem with additional transporter hypotheses. The preceding uniqueness assertion by itself does not supply that theorem.

## 6. Resource bounds and comparison

All derived chains, subnormal chains with repetitions removed, and subgroup series above have at most the order of the ambient group in strict changes. The component list is drawn from at most $2^n$ masks for $n=|G|$. The quotient tables, elementary abelian bases, conjugation actions and their images are all explicitly bounded. Endomorphisms of a chief factor have at most $n^n$ tables, so the algebra in §2 can be closed under the field operations by at most that many strict adjunctions. To enumerate automorphisms and inner cosets use at most $n^n$ candidate maps. Even the brute force tests of generation, rank and solvability are primitive recursive. For a least-subgroup proof one can test all masks inside a fixed table. An induction involving smaller groups can test all tables up to the order bound, with at most $\sum_{i\le n} i^{i^2}$ multiplication tables. Thus only induction on finite calculations and their existential traces is needed. The argument does not induct on a catalogue assertion. When a simple quotient of $H_t$ or of a subgroup of its quotient is used, pull the subgroup and kernel back to $H_t<G$ before taking $K_C(G)$, as in §6 of the paper.

The [source component assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentType.lean) calls [local B](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CTB_KProper_component_local_B.lean) and [initial selection](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/CTInitialFrontierTauCeti.lean). The transfer calculation here is aimed at the particular uses of [the source pump-up lemma](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/KProperLocalBPumpUp.lean). It uses only a maximal $\mu$, making the size estimate for outer automorphisms sufficient. The second coordinate is full order, yielding an injective diagonal. The [large-rank propagation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/RankThreeUniversalComponent.lean) here uses the fixed-coset square argument, also useful in [B4](../B4/OddCores.md). The [standard](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CT_standard_recognition_assembly.lean) and [quaternion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CT_quaternion_component_recognition_frontier.lean) recognition frontiers are further mathematical problems. The one family proved in the accompanying note leaves the others open.
