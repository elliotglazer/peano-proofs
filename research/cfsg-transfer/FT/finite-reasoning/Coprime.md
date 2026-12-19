# Coprime actions and changes of group

We use [FR1–FR3](README.md) and the [Hall and complement lemmas](Hall.md). Groups are finite. An action $A\to\operatorname{Aut}(V)$ is on the left. Write $C_V(A)$ for the subgroup fixed by every $a\in A$. The fixed subgroup of the image of this map is the same subgroup, whether or not the action is faithful. The convention for conjugating a subgroup is $H^x=x^{-1}Hx$.

## CA1. Fixed representatives

Suppose $N\le V$ is solvable and $A$-stable, $\gcd(|A|,|N|)=1$, and $v\in V$ satisfies
$$
                     v^{-1}a(v)\in N\quad(a\in A).
$$
There is an $n\in N$ with $vn\in C_V(A)$. Indeed $z(a)=v^{-1}a(v)$ satisfies $z(ab)=z(a)a(z(b))$. The pairs $(z(a),a)$ therefore form a complement to $N$ in the group of pairs $N\rtimes A$, whose product is $(x,a)(y,b)=(x a(y),ab)$. By HA2 this complement is $n A n^{-1}$ for some $n\in N$. The unique element above $a$ in that complement has first coordinate $n a(n)^{-1}$. Thus $a(vn)=vn$.

Normality of $N$ in $V$ was not needed for this coset assertion. If $N\triangleleft V$ then for $q:V\to V/N$ it gives
$$
             C_{V/N}(A)=q(C_V(A))=q(C_V(A)N),\qquad
             |C_V(A)|=|C_N(A)|\,|C_{V/N}(A)|.
$$
The first reverse inclusion follows by applying $q$ to a fixed point, and the order identity counts fibers. In a stable series with solvable lower terms and coprime action one can multiply the corresponding fixed subgroup orders from the bottom up. FR2 gives representatives for all fixed cosets simultaneously, with no assertion that the selection is a homomorphism. If $A$ is a $p$-group and $N$ is any $p'$-group, an invariant coset has a fixed point directly by counting orbit sizes modulo $p$.

This proves the three versions of [CoprimeSolvableFixedCosetLifting, lines 80–172](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/CoprimeSolvableFixedCosetLifting.lean#L80-L172) with the specified element witness. It also proves the version for an arbitrary acting group in [B1, Core reduction §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/core-reduction.md). The quotient in the HA2 complement argument is allowed to be nonsolvable.

For comparison, let a single automorphism $a$ fix no nonidentity element of $V$. The map $x\mapsto x^{-1}a(x)$ is injective since equality at $x,y$ makes $yx^{-1}$ fixed. It is bijective on $V$ and on every invariant subgroup by finiteness. Thus $v^{-1}a(v)\in N$ forces $v\in N$ for any invariant $N$. This proves descent of fixed-point-freeness to invariant quotients without a coprimality assumption. The nilpotence result for a prime-order automorphism used later in B1 is a separate theorem.

## CA2. Invariant Hall extensions and a fixed conjugator

Let $K\triangleleft X$, $A\le X$, $X=KA$, $\gcd(|K|,|A|)=1$. Normalization is with respect to conjugation by $A$. Suppose $R\le K$ is an invariant $\pi$-subgroup.

If $X$ is solvable, put $\rho=\pi\cup\pi(|A|)$. By HA3, $RA$ is contained in a Hall $\rho$-subgroup $L$ of $X$. The product $RA$ is a subgroup by invariance and its order has support in $\rho$. Then $H=K\cap L$ contains $R$ and is normalized by $A$. Its order has support in $\pi$ since $|K|$ is prime to $|A|$. We have $KL=X$, whence
$$
                           [K:H]=[X:L].
$$
In particular $H$ is Hall in $K$. This gives the relative index and ambient inclusion in [InvariantHallPiSubgroupExtension, lines 43–101](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/InvariantHallPiSubgroupExtension.lean#L43-L101). For external actions of solvable $A$ on solvable $K$, the same proof applies in $K\rtimes A$, solvable by the concatenated derived series. No disjointness condition on $\pi$ and the primes of $A$ is needed.

If only $K$ is solvable and $H_1,H_2\le K$ are invariant Hall $\pi$-subgroups, choose $k\in K$ with $H_1^k=H_2$ by HA3. Both $A^k$ and $A$ are in $M=N_X(H_2)$ and project bijectively to $X/K$. Hence each is a complement in $M$ to $M\cap K=N_K(H_2)$. Apply HA2 in $M$ to choose $n\in N_K(H_2)$ with $(A^k)^n=A$. Now $c=kn$ lies in $K\cap N_X(A)$. Its conjugation on $A$ induces the identity in $X/K$ and the projection is injective on $A$. Consequently
$$
            c\in C_K(A),\qquad c^{-1}H_1c=H_2 .
$$
This is exactly the orientation of [InvariantHallSubgroupsConjugate, lines 77–140](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/InvariantHallSubgroupsConjugate.lean#L77-L140).

**The extension with only $K$ solvable.** The first assertion also holds for arbitrary $A$ acting coprimely on solvable $K$. We give a proof to make the distinction between ambient and kernel solvability immaterial in this application. Induct on $|K|$, with $K=1$ immediate. Choose a characteristic elementary abelian $s$-subgroup $D\ne1$ of $K$ as in HA2. In $K/D$ apply induction to the image of $R$. Denote the preimage of the invariant Hall subgroup obtained by $E$. It contains $R$ and is invariant. If $s\in\pi$, take $H=E$. Otherwise $D$ has order prime to its index in $E$, so by HA2 there is a complement $B$ to $D$ in $E$ containing $R$, after conjugating a complement as necessary.

The complements in $E$ containing $R$ are permuted by $A$. They form one orbit under $C_D(R)$. In fact HA2 gives conjugacy by $D$, and whenever $B^d$ contains $R$, the elements $r^d$ and $r$ for $r\in R$ lie in $B^d$ with the same image in $E/D$, hence are equal. The stabilizer of $B$ in $D$ is $C_D(B)$ by the same injectivity. Since $D$ is abelian, all the complements in this orbit have the same stabilizer. In particular this stabilizer is $A$-invariant. Identify the orbit with the additive group
$$
                         W=C_D(R)/C_D(B),\qquad [d]\longmapsto B^d.
$$
For $a\in A$ write $a(B)=B^{d_a}$. On $W$ the action sends $[d]$ to $[d_a]+[a(d)]$. It is affine and has a fixed point, the average of the images of zero, using the inverse of $|A|$ modulo $|W|$ when $W\ne0$. The corresponding invariant complement is Hall in $K$ and contains $R$. There was one child, at $K/D$, and the entire orbit calculation takes place after that answer by explicit finite operations.

**Sylows with only the actor of prime-power order.** Suppose $A$ is a $p$-group acting on an arbitrary $p'$-group $K$. For an invariant $r$-subgroup $R$ choose a maximal invariant $r$-subgroup $U$ containing it. If $U$ is not Sylow, a Sylow containing it has a strictly larger normalizer of $U$ inside that Sylow. This follows by counting $U$-fixed cosets modulo $r$. Thus $r$ divides $|N_K(U)/U|$. The number of Sylow $r$-subgroups of this quotient divides its order, a $p'$-number. Orbit counting supplies an $A$-invariant one, and its preimage is a larger invariant $r$-subgroup, impossible. For two invariant Sylows the nonempty transporter is an invariant coset of a normalizer, of size prime to $p$, so contains a fixed conjugator. This justifies the orbit-counting version of [B1, Foundations §2](../../B1/foundations.md) including containment of a prescribed subgroup. It avoids assuming a divisibility formula for the number of Sylows containing $R$.

## CA3. Displacement, generation and abelianization

Put $\delta_a(v)=v^{-1}a(v)$ and $D=[V,A]=\langle\delta_a(v):a\in A,\ v\in V\rangle$. It is normal in $V$ and stable under $A$, since
$$
     \delta_a(vw)=\delta_a(v)^w\delta_a(w),\qquad
     b(\delta_a(v))=\delta_{bab^{-1}}(b(v)).
$$
For subgroups acting by conjugation this is the usual mutual commutator subgroup, since replacing $a$ by $a^{-1}$ gives the other conjugation convention.

Let $D$ be solvable and of order prime to $|A|$. CA1 with $N=D$ gives $n\in D$ with $c=vn$ fixed. Thus
$$
             v=c n^{-1}=(v n^{-1}v^{-1})c,\qquad
             V=C_V(A)D=D C_V(A).
$$
Writing $v=cd$ in the first order gives $\delta_a(v)=\delta_a(d)$. Hence
$$
                               [[V,A],A]=[V,A].
$$
This proves the element and set versions of [CoprimeSolvableCommutatorDecomposition, lines 52–118](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/CoprimeSolvableCommutatorDecomposition.lean#L52-L118), and gives the equality needed for [PL3](PrimeLength.md).

When $V$ is abelian and the action coprime, write it additively. Put $e=|A|^{-1}\sum_{a\in A} a$ using the inverse modulo $|V|$, treating the zero group separately. This operator fixes each fixed element and has fixed image by permutation of the sum. It kills all differences $a(v)-v$. Also $v-ev$ is an average of $v-a(v)$, so belongs to $D$. Hence $V=C_V(A)\oplus D$, with the asserted summands $ev,v-ev$ in [FixedDisplacementSplittingCoprime, lines 136–176](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/FixedDisplacementSplittingCoprime.lean#L136-L176). For arbitrary $V$ with coprime action and $[V,A]=V$, the abelianization is generated by its differences since the quotient map is equivariant and surjective. Its fixed subgroup is therefore zero. Every fixed element of $V$ lies in $V'$, as required by [CoprimeDisplacementFixedInDerived, lines 153–187](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/CoprimeDisplacementFixedInDerived.lean#L153-L187). This last argument needs no solvability.

## CA4. Two checks with normalizers

**Quotient by a $p'$-group.** Let $N\triangleleft G$ have order prime to $p$, let $R$ be a $p$-subgroup, and let bars denote images modulo $N$. If $\bar g$ normalizes $\bar R$, then $g$ normalizes its preimage $NR$. Both $gRg^{-1}$ and $R$ are Sylow in $NR$. By conjugacy use a conjugator $m=nr$ inside $NR$, $n\in N,\ r\in R$, with $mRm^{-1}=gRg^{-1}$. It follows that $n^{-1}g$ normalizes $R$ and has image $\bar g$. If $\bar g$ centralizes $\bar R$, this same element centralizes $R$ since the quotient map is injective on $R$. Conversely both properties pass to images. We have proved
$$
    N_{G/N}(\bar R)=\overline{N_G(R)},\qquad
    C_{G/N}(\bar R)=\overline{C_G(R)}.
$$
Taking preimages gives $N N_G(R)$ and $N C_G(R)$ respectively. These are all the transport assertions in [PSubgroupCentralizersLiftQuotient, lines 65–159](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/PSubgroupCentralizersLiftQuotient.lean#L65-L159). Coprimality here concerns $R$ and $N$. The order of $G$ need not be prime to $p$.

**Self-centralizing fixed subgroup.** Let $P$ be a $p$-group and $B\le\operatorname{Aut}(P)$ with $b^n=1$ for all $b\in B$ and $p\nmid n$. If $F=C_P(B)$ satisfies $C_P(F)\le F$, then $F=P$. Indeed take $x\in N_P(F)$. For $b\in B$ and $f\in F$,
$$
                  b(x) f b(x)^{-1}=b(x f x^{-1})=x f x^{-1}.
$$
So $x^{-1}b(x)\in C_P(F)\le F$ and this element is fixed by $b$. Iteration shows its $n$th power is one, whence it is one. Thus $N_P(F)\le F$, forcing $F=P$ by strict normalizer growth for proper subgroups of a $p$-group. For a coprime action of $A$ take $B$ its image and $n=|A|$ when $P\ne1$. For $P=1$ the result is immediate. This covers both formulations of [CoprimeActionSelfCentralizingFixedPGroup, lines 79–162](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/CoprimeActionSelfCentralizingFixedPGroup.lean#L79-L162).

## CA5. Generation by fixed subgroups without extending scalars

Let $A$ be elementary abelian of rank $d\ge2$ at $p$, acting on a $p'$-group $V$. Let $\mathcal H$ be the hyperplanes of $A$, and $h=|\mathcal H|$. Then
$$
     V=\langle C_V(L):L\in\mathcal H\rangle,\qquad
     |V|=|C_V(A)|\,\prod_{L\in\mathcal H}[C_V(L):C_V(A)].
$$

First suppose $V$ abelian. Write $e_J$ for the averaging endomorphism for $J\le A$ from CA3. We have $e_Je_K=e_{JK}$ by counting fibers of the product map. The hyperplanes are kernels of nonzero linear forms on $A$, and each kernel occurs for exactly $p-1$ such forms. Thus $h=(p^d-1)/(p-1)$. Each nonidentity element lies in $t=(p^{d-1}-1)/(p-1)$ hyperplanes by counting nonzero forms vanishing on that element and dividing by $p-1$. We obtain
$$
                        1=\sum_{L\in\mathcal H} e_L-(h-1)e_A .
$$
Indeed multiply by $|A|$ and collect the group elements. Their coefficients are $pt-(h-1)=0$ away from the identity and $ph-(h-1)=p^d$ at the identity. The operator on the left is the identity endomorphism. Since $LK=A$ for distinct hyperplanes, the idempotents $e_A$ and $e_L-e_A$ are pairwise orthogonal. They sum to the identity and their images are in the respective fixed subgroups. The sum of the images is direct by applying each idempotent to a relation. The image of $e_L$ is the direct sum of the images of $e_A$ and $e_L-e_A$. Counting proves both assertions.

For solvable $V$ choose a nontrivial characteristic elementary abelian subgroup $D$ as in HA2 unless $V=1$. The asserted generators contain $D$ by the abelian case and map onto $V/D$ by induction and CA1 for each $L$. The fixed subgroup orders multiply through $D$, again by CA1. Multiplying the two formulas for $D$ and $V/D$ gives the formula for $V$.

For arbitrary $V$, choose for each prime $r\mid |V|$ an $A$-invariant Sylow $r$-subgroup $P$ by CA2. The solvable case applies to $P$, so the asserted generators contain such a Sylow at every prime and generate $V$. For $J=A$ or $J\in\mathcal H$, $C_P(J)$ is Sylow in $C_V(J)$. Indeed a Sylow of $C_V(J)$ is $J$-invariant and lies in a $J$-invariant Sylow of $V$ by CA2. The latter is conjugate to $P$ by $C_V(J)$, giving the claim. Thus the count for $P$ gives the $r$-part of the formula for $V$ at each $r$.

Every hyperplane contains a line, so generation by line centralizers follows too. For $d=2$ the count reads $\prod_L |C_V(L)|=|V|\,|C_V(A)|^p$. This gives the generation step of [B1, Foundations §2](../../B1/foundations.md) and the order identity of [Odd prime signalizer §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddPrimeSignalizer.md). The signalizer completion itself uses additional arguments.

**Arithmetic record.** The groups of pairs used here have at most $|A||V|$ entries when $N\le V$, or $|A||K|$ in the invariant Hall assertion. The action image has at most $|A|$ entries and can also be read by testing permutation tables. Intersections, restrictions of actions, orbits and averages use FR1, including reductions of integer coefficients modulo the abelian group order. A subgroup generated by a displayed list stabilizes after at most the group order many strict enlargements by products and inverses. The characteristic abelian subgroup is obtained using at most that many derived steps and a prime divisor of its last nontrivial term. Every induction on a new quotient above has a child specified before any answer, with the relevant group order decreasing. The post-answer normalizer, complement and averaging arguments use previously proved results. No induction over all finite actions with a free universal quantifier inside the induction predicate is necessary.
