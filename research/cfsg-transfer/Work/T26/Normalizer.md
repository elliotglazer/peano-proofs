# A restriction on both prioritized primes

Use [the project hypotheses](PROJECT.md) and set $K=O_{p'}(H)$, $D=H/K$. Write $U=T\cap K$, $S=TK/K$ for $T\in\operatorname{Syl}_2(H)$. A plane means an elementary group of rank two at the given prime. In this note use the [U3 assertion](../../HighRank/large/UniqueThree.md) and the local proof in [PlaneNormalizer §2](../../HighRank/large/PlaneNormalizer.md) as internal inputs. The precise boundary is recorded below.

**Proposition N.** At **either** prioritized prime,

$$
r_p(N_H(T))=r_p(N_D(S))\le1.
$$

In particular $D$ is even. If $N_G(T)\le H$, then $T$ is Sylow in $G$, there is a maximal 2-local $F\ne H$ over $T$, and each such $F$ has $r_p(F)\le1$ and $r_3(F)\le3$. The same rank bounds hold in every escaping 2-local over $T$.

**Proof.** A Sylow $p$-group of $H$ is Sylow in $G$ by normalizer growth and strong embedding. Moving a plane into this Sylow subgroup and applying the containment condition proves that every maximal 2-local with $p$-rank at least two is $G$-conjugate to $H$. Thus $r_p(G)=r_p(H)=e_p(G)$ here. No equality of global and local ranks at other primes is used.

Suppose $N_G(T)\le H$. Normalizer growth makes $T$ Sylow in $G$. If $T\le H^g$, conjugating inside $H^g$ makes $T^g$ equal to $T$. More explicitly, $gh\in N_G(T)\le H$ for some $h\in H^g$, whence $H^g=H^{gh}=H$. Every distinct maximal 2-local $F$ over $T$ therefore has $r_p(F)\le1$. This implies $r_3(F)\le1$ at $p=3$. For $p\ge5$ use only the given $e_3(G)\le3$.

If $H$ is unique over $T$, U3 gives a subgroup $J$ with $r_3(J)\ge4$ inside an escaping **maximal** 2-local with Sylow group $S_*<T$. For this last point use [Unique §2](../../HighRank/quasithin/Unique.md) at the choice of the greatest confining witness. U3 makes no prior restriction on $r_3(G)$. For $p\ge5$ this is impossible by the rank bound on the containing local. For $p=3$ the containing maximal local is conjugate to $H$, so its 2-part cannot be strictly smaller than $|T|$. This proves existence of $F$. Enlarging arbitrary escaping 2-locals over $T$ to maximal ones proves the rest of the second assertion.

If a $p$-plane $E$ normalizes $T$ in $H$, containment at $N_G(T)$ first gives $N_G(T)\le H$. Choose $F$ as just proved. Repeat PlaneNormalizer §2 on a minimal subgroup $X\le F$ containing $T$ and escaping $H$. Its uses of the rank bound on three are confined to $X$, which has $r_3(X)\le3$ by the preceding paragraph. To detail this localization, $1<O_2(F)\le R=O_2(X)<T$ and $C_X(R)\le R$ by characteristic two in $F$. No nontrivial characteristic subgroup of $T$ is normal in $X$, since its normalizer contains $E$ and hence lies in $H$. The primitive module calculation there now uses ranks of the odd Sylow groups of $X/R$ by lifting to $X$, and the simple factors are sections of the proper $F$. Its assembly takes the solvable signed-plane proof before testing the larger odd group and the remaining calculations through (4) of U3, **without** imposing (2) of U3 on a larger Sylow group. Its odd-automorphism argument is on $T$ itself. It gives a nontrivial 2-subgroup normalized by $X$ and $E$, contrary to containment. Thus no such plane $E$ exists, including in the prioritized case $p=3$.

Finally $N_H(T)\to N_D(S)$ is onto. Adjust a lift inside $KT$ by Sylow conjugacy there. The kernel is a $p'$-group, so Sylow $p$-subgroups map isomorphically and the elementary ranks agree. Odd $D$ would have $S=1$ and $r_p(N_D(S))=r_p(H)\ge4$, impossible. $\square$

The use of strong embedding in this proof is limited to Sylow containment. Replacing it by explicit Sylow containment preserves the argument. In particular the proof does not require T25's statements about other maximal locals at other primes.

## A common escape input

Whenever $N_G(T)\le H$, take the $F$ from N and $T\le X\le F$ minimal outside $H$. Put

$$
M=X\cap H,\qquad R=O_2(X),\qquad C=\operatorname{core}_X(M).
$$

Then $M$ is the unique maximal proper subgroup of $X$ over $T$. We have $1<R<T$, $C_X(R)\le R$, $C\cap T=R$, and $C/R$ odd. Indeed $O_2(F)\le R$ as above and $R=T$ would give $X\le N_G(T)$. Sylow conjugacy in $C$ gives $X=C N_X(T\cap C)$, and the normalizer contains $T$, so it equals $X$ by uniqueness. Thus $C\cap T\le R$, with reverse inclusion by normality.

A binary $X/R$-module with action image larger than a 2-group has kernel in $C/R$. Otherwise its kernel lifted to $X$ is normal outside $M$, so together with $T$ it generates $X$, a contradiction. Every simple binary $X$-module factors through $X/R$ by fixed vectors of the normal 2-group. A nontrivial simple binary module necessarily has action image larger than a 2-group by the same fixed-vector argument.

We have also $U\ne1$, $C_G(U)\le U$, $N_G(U)\le H$ and $\Omega_1 Z(U)\le\Omega_1 Z(O_2(H))$. Indeed $Q=O_2(H)>1$ lies in $U$. The Frattini argument $H=K N_H(U)$ and $p'\!$-kernel give $r_p(N_H(U))=r_p(H)$, so containment applies to $N_G(U)$. Any element centralizing $U$ then centralizes $Q$ inside $H$, hence lies in $Q$. This proves all assertions.

## Source boundary

The proposition uses the earlier working proofs at the baseline revision as inputs. An unconditional application in the full assembly needs their proof dependencies checked. In particular this note extends their range in the ambient prime-three case. It does not replace their local classification arguments. The same applies to [the module interface](Module.md). No source classification or recognition theorem about an arbitrary unknown section is used.
