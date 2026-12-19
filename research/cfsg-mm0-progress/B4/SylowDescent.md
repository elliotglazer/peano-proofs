# A descent for the Sylow placement in Type I

This paper removes item 3 of [TypeISupport](TypeISupport.md) in exchange for a rank condition at one selected prime. It applies with no exceptional maximals and with the paired exceptions described below. The proof uses no character or support conditions.

## 1. Inputs and conclusion

Let $G$ be nonabelian simple of odd order with all proper subgroups solvable. Each maximal subgroup is either Type I as in [TypeI §1](TypeI.md), or an exception of the following form.

* There is a set $\Delta$ of primes, each with a noncyclic global Sylow whose full normalizer is an exceptional maximal. In particular no Type I maximal contains the normalizer of a full Sylow at a prime in $\Delta$.
* Every exceptional maximal $T$ has a nilpotent normal Hall subgroup $H$ and $T/H=U\rtimes B$ with $U$ a nilpotent normal Hall subgroup of that quotient. The primes of $H$ and $B$ lie in $\Delta$, and each Sylow of $B$ has prime order.

The all-Type-I case uses $\Delta=\varnothing$. For the two elementary products of [the ordered pair](../B1/ordered-pair.md), use $\Delta=\{p,q\}$ in that paper's notation, with the two elementary groups as $H$ and their respective outer prime groups as $B$. Their normalizers are the indicated maximal subgroups by maximality and simplicity.

Suppose $l$ is the least prime at which some Type I complement has a noncyclic Sylow subgroup. Consider the following restricted input.

> If a Type I maximal $M=K\rtimes D$ contains the full normalizer of a global Sylow at $l$ and $l\nmid|K|$, then a Sylow subgroup of $D$ at $l$ is abelian of rank at most two.

This follows from the rank and commutativity part of the [source Type I complement assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/SignalizerTypeStatements.lean). No assumption is needed at larger primes.

**Conclusion.** For any $r\le l$ and any global Sylow $R$ at $r$, every Type I maximal $M$ containing $N_G(R)$ has $R\le K_M$. In particular [TypeISupport §3](TypeISupport.md) can use this conclusion at its chosen prime in place of item 3. The theorem there still needs the other stated inputs.

## 2. The action on an external Sylow

Assume the contrary and choose a least counterexample prime $r\le l$. Put $M=K\rtimes D$. Then $r\notin\Delta$ and $r\nmid|K|$. Conjugate $R$ inside $M$ into $D$. The inclusion $N_G(R)\le M$ persists. Here $R$ is abelian of rank at most two, by choice of $l$ if $r<l$ and by the restricted input at equality.

We have $R\le M'$ and thus $R\le D'$ by projection. One can apply [LocalFusion §3](LocalFusion.md), since for abelian $R$ the center of its Thompson subgroup is $R$. Alternatively, if $x,x^g\in R$, both $R^g$ and $R$ are Sylow in $C_G(x^g)$ and conjugating there realizes the fusion by $N_G(R)$. Transfer to the $r$-part of $M/M'$ gives the claim by perfectness and $r\nmid[G:M]$.

Set $J=O_{r'}(D)$ and take bars modulo $J$. Then $\bar R$ is normal in $\bar D$. Indeed the Fitting subgroup of $\bar D$ is its $r$-core, since a normal $r'$-subgroup would lift to a larger one in $D$. This Fitting subgroup lies in $\bar R$ and is centralized by $\bar R$. It is self-centralizing by solvability, giving equality.

Put $E=\bar D/\bar R$, acting faithfully on $\bar R$ by the same self-centralization. This is an $r'$-group. It acts faithfully on $\bar R/r\bar R$ too, by the basis-lift argument of [Normalizer §2](Normalizer.md). Thus all its prime divisors are strictly smaller than $r$, since the odd primes other than $r$ in the orders of $\mathrm{GL}_1(r),\mathrm{GL}_2(r)$ divide $r-1$ or $r+1$. Every Sylow at such a prime in $D$ is cyclic by choice of $l$. The free subgroup $D_0\le D$ of equal exponent therefore contains a full Sylow of $D$ at every prime of $E$. Its image in $E$ has full Sylow orders and is $E$.

Also $C_{\bar R}(E)=1$. To see this directly, take a complement of $\bar R$ in the solvable group $\bar D$ by Hall existence. Then $\bar R\cap\bar D'=[\bar R,E]$, by computing commutators in the semidirect product. This equals $\bar R$ since $R\le D'$. The map $v\mapsto\sum_{e\in E}v^e$ vanishes on the commutators and is multiplication by $|E|$ on fixed points. This proves the claim.

Choose $x\in D_0$ of order $r$. The subgroup $\langle x\rangle$ is normal in $D_0$ by the prime-order subgroup property of odd solvable free complements, [ordered-pair Lemma 3.2](../B1/ordered-pair.md). Its image is nontrivial in $\bar R$. Since $D_0$ maps onto $E$, some element of $D_0$ acts nontrivially on $\langle x\rangle$. Taking a suitable primary part gives $d\in D_0$ of order $s^b$ for a prime $s\mid |E|$, with $[x,d]\ne1$. In particular $s<r$. The prime-order element
$$
                         z=d^{s^{b-1}}
$$
commutes with $x$, since the two prime-order subgroups are normal and of coprime orders in $D_0$. Hence $b\ge2$.

## 3. Descent at the smaller prime

Take a maximal $T$ over $N_G(\langle z\rangle)$. It contains $d,x$, and their commutator is a nonidentity element of $\langle x\rangle$. No normal Sylow at $s$ in $T$ is possible, since it would contain $d$ and hence that commutator.

If $T$ is exceptional, $s\nmid|H|$ by the preceding observation. Also $r\nmid |H||B|$ since $r\notin\Delta$. Thus $x$ maps into $U$, and $d$ injects into $T/H$ with its order $s^b$. The image of $d$ lies in $U$ too. Otherwise $s\mid |B|$ and the $s$-part of $|T/H|$ is $s$ because $U$ is a Hall subgroup there, contradicting $b\ge2$. In the nilpotent $U$ the two images commute, contrary to injectivity on $\langle x\rangle$.

It follows that $T$ is Type I with $s$ external. Its Sylow at $s$ is cyclic since $s<l$. Choose a global Sylow $S$ containing $z$. Then $N_S(\langle z\rangle)$ lies in $T$ and is cyclic. Its subgroup of order $s$ is characteristic, so its own normalizer in $S$ lies in $N_S(\langle z\rangle)$. Normalizer growth forces $S=N_S(\langle z\rangle)$. Hence $S$ is cyclic and
$$
                     N_G(S)\le N_G(\langle z\rangle)\le T.
$$
This gives a smaller counterexample prime $s$, the required contradiction.

## 4. Scope

The only restriction on the rank of an external Sylow was used at $l$ in §2, in the case that a Type I maximal containing its full normalizer was itself external at $l$. In the application [TypeISupport §3](TypeISupport.md), take $N$ over $N_G(R)$ there. Item 5 first excludes the exceptional choice. This paper puts $R$ inside $K_N$ without the separate sigma-prime identity. Once $N$ is selected, the proof of [TypeISupport](TypeISupport.md) needs no further rank bound on external Sylows.

All groups, Sylows, normalizers, powers, quotients, actions on abelian sections, commutator tests and prime selections use subgroups or sections of the original table and the bounded scans of [LocalFusion](LocalFusion.md). The least prime is selected among at most $|G|$ candidates. This is a finite paper argument in the same $I\Sigma_1$ interpretation.
