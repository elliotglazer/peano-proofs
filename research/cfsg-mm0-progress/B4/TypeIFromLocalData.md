# Type I from local complement data

This paper combines [TypeISupport](TypeISupport.md), [LocalPackets](LocalPackets.md) and [OddPrimeSignalizer](OddPrimeSignalizer.md). It eliminates the packet and supporting-overgroup assumptions in the earlier theorem. The proofs here are for the finite-table interpretation of $I\Sigma_1$.

## 1. Statement

Let $G$ be a finite nonabelian simple group of odd order with every proper subgroup solvable. Let $\mathcal I$ be a conjugacy-invariant collection of maximal subgroups. For each $M\in\mathcal I$ assume the following.

* $M$ has the Type I data in [TypeI §1](TypeI.md). In particular $M=K\rtimes D$, with $K$ the product of the normal Sylow subgroups, $A\triangleleft D$ abelian containing every $C_D(k)$ for $1\ne k\in K$, and $D_0\le D$ of equal exponent acting freely on $K^\#=K\setminus\{1\}$. Both $K,D$ are nontrivial.
* If $1\ne y\in D$ and $C_K(y)\ne1$, then $M$ is the unique maximal containing $C_G(y)$.

The second assumption is included in the [source Type I complement structure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/SignalizerTypeStatements.lean). One may use its extra abelianness and rank bound when verifying the following placement condition. All complement properties transport to conjugate complements by solvable Hall conjugacy.

**Placement condition.** If some Type I complement has a noncyclic Sylow, let $p$ be the least prime with this property. Let $P$ be any noncyclic Sylow at $p$ in such a $D$. Suppose $x\in P$ has order $p$ and centralizes an element of $K\setminus K'$. For some such choice there is a global Sylow $R\ge P$ and a member $N\in\mathcal I$ containing $N_G(R)$ with $R\le K_N$.

This condition can also be read as the two normalizer requirements of [TypeISupport §1](TypeISupport.md) items 3 and 5 at the prime actually selected in §3 there. It only requires the stated placement if such $P$ occur. The proof below supplies $x$ for every such $P$. For example, when all maximal subgroups are in $\mathcal I$, the source rank bound at $p$ and [SylowDescent](SylowDescent.md) imply the condition. In the paired setting one can supply the placement directly in the [B1 configuration argument](../B1/configuration.md). No normalizer assumption at additional classes of subgroups is needed here.

**Theorem.** Under these assumptions every $M\in\mathcal I$ is split Frobenius, with kernel $K$.

## 2. The split maximal

If every external Sylow is cyclic, the equality of exponents forces $D_0=D$ by comparing Sylow orders. Otherwise choose $p,M,P$ as above. Choose an elementary abelian plane in $P$ by [B1, odd-order Lemma 2.3](../B1/odd-order.md). It acts on $K/K'$. This nontrivial abelianization has an elementary abelian section with nonzero fixed points under an order-$p$ subgroup, by splitting the action into weights. Each weight has a nontrivial kernel. Fixed points lift through the abelianization and through $K'$ because the cosets have size prime to $p$. Thus there exist $x\in P$ of order $p$ and $g\in K\setminus K'$ with $[x,g]=1$. Select a choice with $R,N$ as in the placement condition.

Write $L=K_N$, $N=L\rtimes E$. The normalizer of every Sylow factor of a nontrivial normal nilpotent Hall subgroup of a maximal is precisely that maximal, by simplicity and maximality. The factors are global Sylow subgroups by normalizer growth. Thus $N=N_G(R)$, and $M,N$ are not conjugate since $p$ is a core prime in $N$ and external in $M$. In particular
$$
                             \pi(K)\cap\pi(L)=\varnothing             \tag{1}
$$
by conjugating any putative common Sylow factor.

We have $C_G(x)\le M$ and $C_G(x)\nleq N$ by the unique-maximal hypothesis. Thus $L$ cannot have trivial intersections outside $N$. The Type I alternatives imply that every prime divisor of $|E|$ is smaller than $p$. In the exponent case $\exp E\mid p-1$. In the other case $R$ is abelian of rank two and the free equal-exponent subgroup acts freely on the $p^2-1$ nonzero elements killed by $p$ in $R$. Its prime divisors exhaust those of $E$ and are odd. By minimality at $p$ all Sylows of $E$ are cyclic, so $N$ is split Frobenius. Consequently
$$
           C_G(b)=J_b\rtimes C_L(b),\qquad
           J_b=O_{\pi(L)'}(C_G(b))\qquad(1\ne b\in L)                \tag{2}
$$
by [LocalPackets §2](LocalPackets.md).

## 3. Containing the full complement

We prove
$$
                 M=K\rtimes(M\cap N),\qquad M\cap N=P C_L(x).          \tag{3}
$$
First $P=M\cap R$ since $P$ is Sylow in $M$. Also $C_R(x)=C_P(x)$ because $C_G(x)\le M$. In particular $P$ is normal in $M\cap N$, since $R$ is normal in $N$.

We claim $M\cap N\le L$. Otherwise choose a prime $s$ of the nontrivial image in $N/L$ and an element $d\in M\cap N$ of order $s$. This element is outside $L$ since $s\nmid|L|$. Thus it acts freely on $P^\#$ by the split Frobenius property. Here $s<p$. It also acts freely on $K^\#$. Indeed if $s\mid |K|$, then $d\in K$ by the normal Hall property. Since it normalizes $P$, we would have $[P,d]\le P\cap K=1$, impossible. Hence $s\nmid|K|$ and every Sylow at $s$ in $M$ is cyclic by minimality of $p$. It is conjugate to a Sylow in $D_0$ by equality of exponents.

Conjugate $D_0$ inside $D$ so that it contains some $x_0\in P$ of order $p$. Thus $C_K(P)=1$. In particular $N_M(P)\le D$. Indeed if $k u$ with $k\in K$, $u\in D$ normalizes $P$, projection to $M/K$ shows that $u$ normalizes $P$. The remaining $k$ centralizes $P$ by taking commutators in $P\cap K$. Hence $d\in D$.

Put $A_p$ equal to the Sylow $p$-subgroup of $A$. It lies in $P$, is normal in $D$, and contains $x$ by $[x,g]=1$. Choose a nonzero characteristic elementary abelian subgroup $V$ of $K$, for instance the elements killed by a chosen prime $t\mid |K|$ in $Z(K_t)$ for its Sylow $K_t$. There is an abelian $p$-group $B$ acting nontrivially on $V$, compatible with the action of $d$, with $d$ acting freely on $B^\#$. If $A_p$ acts nontrivially, take $B=A_p$. Otherwise take $B=P/A_p$. Indeed in the second case any element of $P$ fixing a nonzero vector of $V$ lies in $A_p$, so $B$ acts freely off zero and is nontrivial since $x_0$ acts freely. This forces $B$ cyclic since any elementary abelian plane would have a weight with nontrivial kernel. Fixed points of $d$ on $P/A_p$ lift to $P$ by the action of order $s\ne p$ on each fixed coset. Thus in both cases $d$ acts freely on $B^\#$.

Split the $B$-action on $V$ into simultaneous weights over a splitting field in characteristic $t$. The element $d$ permutes the weight spaces. An orbit of length $s$ gives a nonzero fixed vector by adding the translates of one nonzero vector in a space of that orbit. Scalar extension does not change fixed dimensions, and $d$ acts freely. Thus $d$ preserves each weight, so $[B,d]$ acts trivially on $V$. But $[B,d]=B$ by the bijection $u\mapsto u^{-1}u^d$ on $B$. This contradiction proves $M\cap N\le L$.

Keep $x_0,A_p,V$ as chosen above, independently of the contrary assumption on $M\cap N$. For $d\in D$ the action on $A_p$ is induced by some $n\in N$ by [LocalPackets §1](LocalPackets.md) at $R$. Thus
$$
                   dn^{-1}\in C_G(A_p)\le C_G(x)\le M .
$$
It follows that $n\in M\cap N\le L$. Since $L$ is nilpotent, the automorphisms of $A_p$ induced by $N_L(A_p)$ form a $p$-group, the other Sylow factors centralizing $R$. Hence the image of $D$ on $A_p$ is a $p$-group. The image of its Sylow subgroup $P$ is the full image. Hence
$$
                             D=P C_D(A_p).                           \tag{4}
$$

We have
$$
                    \Omega_1(Z(R))\le A_p\langle x_0\rangle,         \tag{5}
$$
where $\Omega_1(Z(R))$ denotes the subgroup of the center killed by $p$. Indeed $Z(R)\le C_R(x)\le P$. For $u\in\Omega_1(Z(R))$ take a nonzero simultaneous weight space for $\langle u,x_0\rangle$ on $V$. Its weight at $x_0$ has exact order $p$ by freeness. Choose $i$ with $u x_0^i$ acting as the identity on that weight space. This element fixes a nonzero vector before scalar extension as well, hence belongs to $A_p$.

Each prime $t\ne p$ dividing $|D|$ occurs in $D_0$. Take $y\in D_0$ of order $t$. It commutes with $x_0$ since prime-order subgroups of an odd solvable free complement are normal by [B1, ordered-pair Lemma 3.2](../B1/ordered-pair.md). Also $y$ centralizes $A_p$ since the action of $D$ there has $p$-power order. By (5), $y$ centralizes $\Omega_1(Z(R))$. This nontrivial characteristic subgroup of $R$ has normalizer exactly $N$ by maximality. Thus $y\in M\cap N\le L$. Since $p\mid |L|$, we have proved $\pi(D)\subseteq\pi(L)$.

Now $C_D(A_p)\le C_G(x)$, so its projection onto $C_L(x)$ in (2) is injective. By (4) it contains the full $p'$-part of the order of $D$. Conversely both $P$ and $C_L(x)$ lie in $M\cap N$, and $P$ is normal there. Projection to $M/K$ is injective on the whole of $M\cap N\le L$ by (1). Writing $|H|_{p'}$ for the prime-to-$p$ part of a group order gives
$$
       |D|=|P|\, |C_D(A_p)|_{p'}
       \le |P|\, |C_L(x)|_{p'}=|P C_L(x)|
       \le |M\cap N|\le|D|.
$$
The middle equality uses $C_R(x)\le P$. This proves (3). Since $P C_L(x)$ contains $P$ and every Sylow factor of $L$ at primes different from $p$, we have in fact $\pi(D)=\pi(L)$.

## 4. Application of the character argument

Replace $D$ by $M\cap N$. It still contains $x$ and has the required Type I complement data by solvable Hall conjugacy. By [LocalPackets §§1–4](LocalPackets.md), fusion on $K^\#,L^\#$ is controlled by $M,N$ respectively and
$$
            C_G(a)=O_{\pi(M)'}(C_G(a))\rtimes C_M(a)
                                      \qquad (1\ne a\in K).
$$
Together with (2) these give the two packet constructions and their disjointness. Use $\pi(M)$ as the projection set for $M$, and $\pi(L)$ for $N$, in [TypeISupport §2](TypeISupport.md). Both contain the primes of all the respective local centralizers, and their packet kernels have coprime orders to the indicated sets. These are exactly the properties used for the isometry and virtuality there.

For precision, the rest of [TypeISupport](TypeISupport.md) applies as follows.

* Equations (3) here and (1) give its (4), with $x$ of order $p$ and $g\notin K'$ still fixed by $x$. The unique-maximal condition gives $N_G(\langle x\rangle)\le M$. Thus its proof of (5) gives $2e\le p+1$, $e=|E|\ge3$, $h=|L|\ge p^2$ and $|L/L'|\ge p^2$.
* The direct packet separation above replaces its §4. Equations (6)–(10) of that paper apply without change, including the identification $J_{x^j}=C_K(x)$ for $1\le j<p$. This follows here also from $C_G(x)\le M$ and $\pi(D)=\pi(L)$.
* In its §§7–8 the common integer $c$ on the nonidentity cosets of $K'$ satisfies $c\equiv e\pmod p$ by fixed-coset averaging. The order-$p$ action on a packet kernel is available since $p\in\pi(M)$ and $C_G(x)\le M$. Its (14) yields the same contradiction since $|D|\le h$.

This proves the theorem. The additional overgroup requirement (2) of [TypeISupport](TypeISupport.md) was neither assumed at other elements nor needed to deduce (3) at $x$.

## 5. Scope and bounds

The local Type I data, the indicated uniqueness and the placement condition remain inputs. This theorem itself uses no external Sylow rank or abelianness assumption. A separate proof of the placement condition may require one. No assertion producing the Type I or exceptional maximal subgroups of an arbitrary minimal simple odd group is implicit here. All prime, subgroup and conjugator choices are bounded searches in the original table. The weight calculation uses a field splitting $X^{|P|}-1$ over a prime field of size at most $|G|$ as in [TypeI §5](TypeI.md). The simultaneous centralizer and signalizer arguments use the finite bounds in [LocalPackets](LocalPackets.md) and [OddPrimeSignalizer](OddPrimeSignalizer.md). The character calculation has exactly the arithmetic bounds of [TypeISupport §9](TypeISupport.md). This is a proposed paper proof, without a machine derivation.
