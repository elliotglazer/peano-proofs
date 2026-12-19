# No signed-list socle opposite a constrained escape

Assume [Constrained](Constrained.md), at **any** selected prime $p$ including three. Write $W=M/O_{p'}(M)$, $F=\operatorname{soc}(W)$, $V=O_2(X)O_{p'}(M)/O_{p'}(M)$, $T\in\operatorname{Syl}_p(X)$ as there and $B_0=(M\cap X)/O_{p'}(X)$.

**Theorem.** The simple group $F$ has no v2 index of tag three.

## 1. Central extensions

By [Sections §5](Sections.md) there is a perfect central extension of $F$ of 3-rank at most three. This is the actual extension in $M/O_2(M)$. Alternatively at $p=3$ we have $r_3(F)\le r_3(W)=3$ directly. Use the following results on the [literal signed indices](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L505), all in the input direction under $K_C(G)$ since $M<G$.

* At indices $19,20,24,25$ the words in [DiagramActors](../../HighRank/large/DiagramActors.md) give four independent threes with commuting lifts in all central extensions. The sign tests ensure both independence and commutation of lifts.
* At $13,15,16,17,18,21,23$ the elementary rank of every central extension is at least four at three by [SporadicLifts §§1–3](../../HighRank/large/SporadicLifts.md). The exterior-square equations there force commutation at six indices. At 16 the equations give a hyperplane with commuting lifts adjustable to have cube one, sufficient with a central third root if the kernel has order divisible by three.
* At $10,22$ use [StrongSporadic §3](../../HighRank/large/StrongSporadic.md) on the double-cover centralizers, independently of its surrounding argument for primitive factors. The actual image at 10 supplies a $2.A_8$ centralizer, hence the elementary $Q$ of order 81 in [Double, Chapter 4](../../Double/04-eight.tex#L24-L35). On it the central commutator pairing for any lift vanishes on the plane fixed by the central involution, since the involution interchanging its two generators inverts their commutator. It vanishes between the two eigenspaces of the central involution as well. This puts the plane in the radical, and the normalizer orbits of lengths 20 and 60 force the radical to be all of $Q$. Its abelian inverse image gives the required rank by cubing. The $2.A_{11}$ centralizer at 22 supplies the perfect central extension of a simple group with the degree-eight centralizer by [Double, Chapter 12](../../Double/12-eleven.tex#L17-L43). Its full inverse image in a central extension remains central over that simple group. Indeed a lift of an old central element commutes into the new central kernel, giving a homomorphism from the perfect intermediate group, hence trivial. The same rank test applies.

These arguments exclude all the named indices. At $p=3$ index 14 is excluded as well by the actual elementary group of order 81 checked in [SporadicRank §2](../../B6/SporadicRank.md), without needing a central lift there.

## 2. Orders and automorphisms

In every remaining row $\operatorname{Out}(F)$ has 2-power order. Here are the full tests. The first numerical column is $v_3(|F|)$. The second gives **all** prime powers $\ell^{v_\ell(|F|)}$ at primes $\ell\ge5$ whose exponent is at least two.

| Indices | $v_3$ | Prime powers | Order and automorphism proof |
|---|---:|---|---|
| 0, 2, 3 | 2 | none | [SmallImages §§1–3](../../HighRank/balance/SmallImages.md) |
| 1, 4 | 3 | none | same |
| 5 | 1 | none | same |
| 6 | 3 | $5^2$ | same |
| 7 | 5 | none | [StrongSporadic §4](../../HighRank/large/StrongSporadic.md) |
| 8 | 3 | $11^3$ | [J4Outer](J4Outer.md), [T29 R1](../T29/Ranks.md) |
| 9 | 2 | $5^3$ | [SmallImages §§1–3](../../HighRank/balance/SmallImages.md) |
| 11 | 3 | $5^2,7^3$ | [TwoOuter](TwoOuter.md), [Held §2](../../B6/Held.md) |
| 12 | 3 | $5^3$ | [TwoOuter](TwoOuter.md), [BinaryActors §1](../../B6/BinaryActors.md) |
| 14 | 4 | $7^3$ | [StrongSporadic §5](../../HighRank/large/StrongSporadic.md) |

The SmallImages bounds count possible images of an involution generating triple after the first pair has been fixed. At 7 and 14 the possible images of the second generator when an element of order 19 or 31 has been fixed give an automorphism centralizer of order 19 or 31. The cyclic Sylow normalizer then gives outer order at most two by Sylow conjugacy. At 8, 11 and 12 the new tests concern odd-order automorphisms normalizing a Sylow 2-subgroup. All these bounds are on the groups isomorphic to the given simple tables by their supplied transition derivations. None presumes a bound on the abstract presentation before that isomorphism.

Now $T\le F$ by the oddness of $p$. But $|T|\ge p^4$ by [Escape (8)](Escape.md), so the only surviving case from the table is $p=3$ and index 7.

## 3. The index-seven obstruction at three

The data of [StrongSporadic §4](../../HighRank/large/StrongSporadic.md) give $r_2(F)=4$ and a single class of involutions of length 26163, hence centralizer order $50232960/26163=1920$ with 3-part three. Also $|\operatorname{Out}(F)|\le2$.

The 2-group $V\ne1$ is normalized by $T$. If $V\cap F\ne1$, then $T$ acts on the nonidentity elements of the elementary center of $V\cap F$, a set of size between one and fifteen. Each stabilizer has order at most three by the involution centralizer bound. Thus each orbit has length at least 27, impossible.

It follows that $|V|=2$, $W=F V$ and $N_W(V)=C_F(V)\times V$. This normalizer maps onto $B_0$ with kernel containing $V$ of odd index over $V$, by [Constrained §1](Constrained.md). Hence $C_F(V)$ maps onto $B_0$ with **odd** kernel.

In [Escape (8)](Escape.md) the image $B_0/U$ in $\operatorname{GL}_2(3)$ contains $-I$, where $U=O_3(Y)$ and $Y=X/O_{3'}(X)$. Take an involution $i$ over $-I$ in $B_0$, possible since $U$ has odd order. We claim
$$
                        9\mid |C_{B_0}(i)|.
$$
Indeed $-I$ centralizes the order-three upper unipotent group in $B_0/U$, and its fixed cosets lift to fixed elements by the action of $i$ on cosets of odd size. Also $i$ centralizes the order-three center of $\Omega_1(U)$ because the action on the commutator of its two generators is by determinant. Thus the kernel in this centralizer has order divisible by three as well. Lift $i$ to an involution of $C_F(V)$ through its odd kernel. Again the fixed coset argument gives a centralizer mapping onto $C_{B_0}(i)$. This contradicts the involution centralizer order in $F$, proving the theorem.

All new operations here are on the displayed finite integers, coset and subgroup lists and the witness transfers of [Fixed F2](../../HighRank/transfer/Fixed.md), with the finite arithmetic tests in the linked proofs. In §3 the coset lifts use exactly the oddness obtained from the maximal escaping 2-core condition. No rank assertion about a quotient by a normal 3-group is used.
