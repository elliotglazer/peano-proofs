# The catalogue at orders prime to three

**Claim.** A finite nonabelian simple group $S$ with a v2 catalogue witness and with $3\nmid |S|$ is isomorphic to the Suzuki model of [II, Chapter 2](../../Embedding/02-models.tex) with $q=2^f$, $f\ge3$ odd. We do not assume classification of any ambient group.

The tag-1 row contains a 3-cycle. We check the other two tags below.

## 1. Classical rows

Use the coordinate chains in [CatalogueParity, §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/CatalogueParity.md). For each pair with the positive and negative elementary matrices in $H'$ the subgroup they generate contains the image of
$$
                         \begin{pmatrix}0&-1\\1&-1\end{pmatrix}.
$$
This matrix has order three even in characteristic three, and fails to commute with $1+E_{12}$ in every characteristic. The two-by-two block is detected on the given coordinates as in the cited argument. It follows that the matrix gives a nontrivial element of order three in $H'/Z(H')$. Here $H$ is the matrix subgroup prior to taking the derived group and central quotient.

A chain of at least two adjacent edges permits the identity $[x_{ij}(t),x_{jk}(1)]=x_{ik}(t)$ with three distinct coordinates, after producing all elementary directions along intervals. This puts the pair in $H'$. On a single edge over a field of order greater than three use $\operatorname{diag}(s,s^{-1})$ with $s^2\ne1$ in the block. Commuting with this element covers both parameter groups. These arguments apply to the lengths and blocks listed in CatalogueParity, including the paired block over $\mathbf F_{q^2}$ for $\,{}^2A_3,{}^2A_4$. In $\,{}^2A_2$, the corner pair is conjugate to an ordinary elementary pair over $\mathbf F_q$, so this suffices for $q>3$.

In the remaining case $\,{}^2A_2(3)$ use coordinates preserving the antidiagonal Hermitian form. The matrix $\operatorname{diag}(s,\bar s/s,\bar s^{-1})$ belongs to the determinant-one unitary group and acts by $s\bar s$ on the top right corner. Choose $s\bar s=-1$ by surjectivity of the norm. Thus the order-three top right corner group belongs to $H'$ by commutation, as does its opposite by using the inverse scalar. These corner groups exist over the trace-zero parameters by the fixed equation and are not mutually central. This again gives an order-three element in the simple quotient. The excluded index $q=2$ is not needed.

## 2. Other Lie rows

Use the fixed groups, step sizes and action proved in [FixedCells, §§1–4,6](../outer/FixedCells.md), with its exact matrix and fixed-point inputs. In the ordinary exceptional rows and the half $F_4$ rows choose a simple orbit $D$ consisting of a singleton or, in half $F_4$, the commuting outside pair. There is a singleton also for triality and the symmetry of $E_6$. The step size is $Q_D=q$. In characteristic three the positive unipotent group embeds in the simple quotient by §4 there and is nontrivial. This also covers the half $G_2$ row. For $q\equiv1\pmod 3$, the orbit torus contains an element of order three. It belongs to $H'$ since $T_0^2\le H'$, and it acts nontrivially by a square scalar on the chosen root group in $H'$. Thus it survives the central quotient.

If $q\equiv-1\pmod3$, use the transitive action of $H'/Z(H')$ on the cosets of $B_0$ in $H$. Its degree is divisible by $1+Q_D$. Indeed pair the relative Weyl elements $w,w r_D$ using right multiplication by this simple reflection. The longer cell has size $Q_D$ times the size of the shorter cell by the reduced product law. The integer $1+Q_D=1+q$ is divisible by three. This count also covers the two reserved rows at $q=2$, because [FixedCells, §6](../outer/FixedCells.md) proves transitivity on the same set and the sizes in the *ambient* group give its cardinality. In those two rows the designated step has size two, even though a step of the other type has size four or eight.

The only remaining row is half $B_2$. Its fixed matrix group is exactly the Suzuki model by [II, Chapter 2, exterior square and the Suzuki group](../../Embedding/02-models.tex). To check that its derived central quotient introduces no change, the multiplier group acts transitively on the nonidentity elements of both $U/Z$ and $Z$ in the notation of [Binary, §3](Binary.md). Hence $U\le H'$ by commutators. The same applies to $U^w$, and $w\in\langle U,U^w\rangle$ by $(u(0,1)w)^5=1$. Conjugation by $w$ inverts the odd torus, hence the entire torus belongs to $H'$ too. The action is faithful and doubly transitive, so every central element fixes the base point and then all points. Thus the group is perfect and centerless. Its order $q^2(q^2+1)(q-1)$ is prime to three for odd $f$.

## 3. Sporadic witnesses

Use the actual [relator list](../../Shared/catalogue_data/words.json), also present [here](../../B4/data/words.json). The two workspace copies have SHA-256 49DEBA8CDF3EFDAAFBC7F5DA4C3053B41745C6AE8DBEAC0A8806197C4FB5D198. A word with letters $2i,2i+1$ uses generator $i$ and its inverse respectively. For the calculations with permutation or matrix images the transition derivations are essential. They make every evaluated tuple satisfying the relators a homomorphic image of the *input simple table*, by multiplication along its representative words. Thus a nontrivial evaluated image is isomorphic to the input table. This uses [SporadicRank, §2](../../B6/SporadicRank.md) and does not require an advance identification of the presented group.

Fifteen rows already have elements of order three by [SporadicRank, §§1–3](../../B6/SporadicRank.md), including the two matrix cases [here](../../B7/Sporadic.md). These are the Monster, Baby Monster, $\mathrm{Fi}_{23},\mathrm{Fi}_{24}'$, $\mathrm{Co}_1,\mathrm{Co}_2,\mathrm{Co}_3$, HN, Ly, O'N, Suz, McL, $\mathrm{Fi}_{22}$, Th and $J_3$. In the last case the nontrivial elementary plane in the projective image suffices.

For seven more rows, write the generators as $a,b,c$ in order. Assume the group has order prime to three. The following relator deductions would make it cyclic, trivial or generated by two involutions.

| Row | Deduction |
|---|---|
| $M_{12}$ | $(b^{-1}a)^3=1$ gives $a=b$. |
| $M_{23}$ | $a^2=b^4=(ab^2)^6=1$ gives $(ab^2)^2=1$, so $b^2$ is central. Hence $b^2=1$. Two involutions generate a group with a cyclic subgroup of index at most two. |
| $M_{24},J_1$ | $b^3=1$ leaves only $a$. |
| $J_2$ | The braid relation $aba=bab$ implies $(ab)^3=(aba)^2$ is central, since $aba$ interchanges $a,b$ by conjugation. Hence $ab=1$. |
| $J_4$ | $b^3=1$, $a^2=(ab)^{23}=1$ leave only $c$. |
| Ru | $(a^2 b)^3=1$ and $a^4=1$ give $b=a^2$. Now $(ab)^7=1$ gives $a=1$, leaving only $c$. |

The other four rows have the following existing finite checks, all using the same relator convention.

| Row | Check sufficient for divisibility by three |
|---|---|
| $M_{11}$ | The generated permutation group has order 7920 by [SmallActors, §2](../../B6/SmallActors.md). |
| $M_{22}$ | The permutation order 443520 is given by [SmallActors, §1](../../B6/SmallActors.md). |
| HS | The three binary vector orbit lengths 1100, 280 and 144 give order 44352000 by [BinaryActors, §1](../../B6/BinaryActors.md). |
| He | The first transport with target $z$ in [Held, §2](../../B6/Held.md) gives a product of order 21. |

Only those stated finite evaluations are used from the four checks. Their stronger conclusions about normalizers, automorphisms and socle configurations are unnecessary here.

## 4. Scope

This proof of the claim uses the earlier chart and finite witness calculations as inputs. In particular it cannot be applied to a simple group lacking a catalogue certificate. Every field, matrix and word operation employed has the bounded or supplied finite traces in the references.
