# The abelian Sylow argument used in §9

The [application](../../Papers/transfer.tex#L2920-L2944) and [rank-three and rank-four test](../../Papers/transfer.tex#L6438-L6445) at `21115db5cceb25fff3bce4fcfbb27600ee69eb6c` use a **linked internal proof**. The [input list](../INPUTS.md#L35) and [inventory](../INVENTORY.md#L27) correctly distinguish this from a published theorem. The [manuscript](../../../Abelian/README.md) leaves [its separate review](../../../Abelian/REVIEW.md#L38-L42) open. The required arguments run through the [31 chapters](../../../Abelian/abelian-sylow.tex#L10-L40), including the continuation through [the actual comparison and conclusion](../../T04/02-witness.tex#L5-L196). The [historical comparisons](../../../Abelian/sources.tex#L51-L69) supply no premise.

## Which implication is used

Take the actual nonabelian simple table with abelian Sylow $2$-subgroup, in particular $J/Z(J)$ after the [normal closure and odd quotient](ComponentActions.md#L5-L16). Equal isomorphism types give separate coordinates. The [reduction](../../../Abelian/01-reduction.tex#L103-L146) uses only smaller simple sections with the marked conclusion of VI.1.3. The exceptional smaller section already has an order-21 automizer and the indicated involution centralizers, enough for [rigidity](../../../Abelian/08-components.tex#L15-L165). There is no recursion through Ree recognition.

Two uses before recognition deserve emphasis. The [odd transitive lemma](../../../Abelian/07-rotations.tex#L19-L24) applies [after pair reversal forces odd order](../../T05/03-reduction.tex#L215-L223) and [to the faithful odd quotient containing all scalars](../../T05/09-suzuki.tex#L369-L375). For the [several summands](../../T05/03-reduction.tex#L319-L335) and [four-group](../../T05/05-four.tex#L229-L247) arguments, $U_x$ is odd and the acting $E=B_i$ or $B'$ has rank at least two. The maps on $C_{U_x}(b)$ agree on $C_{U_x}(E)$ and are $E$-invariant. For each hyperplane $F$ choose $1\ne b\in F$. Its map kills $[C_{U_x}(F),E]$. Thus the common restriction kills $C_{[U_x,E]}(E)$ by [VI.9.1–2](../../../Abelian/09-kernels.tex#L11-L123), so factors through $U_x/[U_x,E]$. This needs no commutativity of the target.

The [additional identification](../../T05/10-conclusion.tex#L80-L133) uses the forward implication of VI.1.2 because the eight lies inside the full nonsoluble centralizer and is Sylow even in the simple table. The occurrence assertion is unnecessary here. See [Walter](Walter.md) for the elementary abelian ranks, projective rows and both minimizations.

## Five and a direct identification of the matrices

With $q=5$ the full centralizer has order 120, giving the fixed bound in [V.1.5](../../../../../releases/double-covers-v1.0.0/double-covers.tex#L384-L444). The [index calculation](../../../Abelian/14-five.tex#L19-L85) discards 1575 because its three-valuation is two, leaving $120\cdot1463=175560$. The [integer search](../../../HighRank/balance/janko_one.py) and [output](../../../Abelian/janko-one.txt) include the restrictions and path test.

Realization over the cyclotomic field for $175560/11$ needs justification. In [VI.15.2](../../../Abelian/15-defect.tex#L77-L116) every elementary inducing group meeting eleven is a Sylow eleven by self-centralization. For a nontrivial linear source there, induction to $11{:}10$ is the rational affine augmentation, with values $10,-1,0$ at identity, nonzero translations and the rest. Now [I.3.24–25](../../../../../releases/odd-order-v1.0.0/odd-order.tex#L3170-L3435) and the nonzero intertwiner minor give the required descent. In the [residual algebra](../../../Abelian/15-defect.tex#L207-L366) full rank excludes a zero column and the degree congruence excludes a singleton. Half dimension and the triangular bound force precisely two occurrences. The unique flag has reverse order up to cyclic shift by duality, hence length at most two since the factors are distinct. The one singular class therefore gives a single path. The [six surviving orders among 2400](../../../Abelian/16-janko.tex#L12-L75) all give dimension seven on edge $v_6$.

Here is a direct check from the [forced matrices](../../../Abelian/16-janko.tex#L98-L169) to the literal [Walter](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/WalterAbelianSylowTwoMilestoneDefs.lean#L12-L32) and [Goldschmidt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GoldschmidtStronglyClosedAbelianMilestoneDefs.lean#L30-L50) seeds $U,V$ in [row order](janko.py#L7-L35). Put $a=D$, $b=YD c^{-1}\tau cDY$, $B=b^2=b^{-1}$. Over $\mathbf F_{11}$ take $P$ with rows

~~~text
6  8 1 2 3  0 1
2  5 2 8 1 10 4
6  5 1 2 3  6 9
5 10 4 1 7  8 6
1  4 6 2 3  1 9
9 10 9 7 0  9 8
8  4 8 0 7  8 1
~~~

Elimination using the first available pivot gives $6,6,10,3,6,10,5$ with one interchange, so $\det P=5$. Multiplication gives $Pa=UP,\ Pb=VP$. Starting from identity and multiplying on the right by each successive letter gives the indicated matrices.

~~~text
c    BabaBabaBababaBabaBaBababaBabaBaBababa
tau  babaBababaBaBabaBababaBababaBaBabaBaB
Y    baBaBababaBaBababaBabaBabaBabaBabaBaBaB
~~~

Thus $X\mapsto PXP^{-1}$ takes the entire forced group onto the native group. The [literal native files and the two matrix definitions](Models.md#L17-L21) give identical entries. This proves the identification for an input before using any signed derivations. The unconditional [order of the fixed carrier](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Walter/J1Props/Elt.lean#L89-L92) follows by the same conjugacy and [VI.16.3](../../../Abelian/16-janko.tex#L172-L233), with [matrix closure](../../../Abelian/seven.py), [output](../../../Abelian/seven.txt) and [second count](../../T04/review_janko.txt). For the literal catalogue conclusion retain [VI.16.4](../../../Abelian/16-janko.tex#L235-L265), [V.11.2](../../../../../releases/double-covers-v1.0.0/double-covers.tex#L3565-L3592) and the [signed construction](../../T04/J1.md). Its [replay](../../T04/j1_moves.txt) checks 702240 transitions in compressed form, with one expanded example.

## Larger fields and the editions used

For $B$ of prime order $b$ in the field group take $D=C_G(B)$ and $q_0=p^{f/b}$. At $q_0\ge5$ the [descent](../../T01/01-rotation.tex#L102-L188) passes to a simple normal $K$ in $D/B$. In characteristic three [minimality](../../T02/02-subfield.tex#L58-L100) kills the field image in $K$ at composite $f$. The [three-part calculation](../../T02/04-fusion.tex#L9-L30) retains the outer quotient, and at $f=3$ uses order 27 and an element of order nine in a Sylow subgroup of $D/B$.

For each of the two marked tables the [comparison](../../T04/02-witness.tex#L18-L106) requires the [nine-point calculation](../../T03/01-thompson.tex#L241-L289), the [exponent bound](../../T03/02-exponent.tex#L164-L318) and [two polynomial tests](../../T03/02-exponent.tex#L319-L422). The [data](../../../HighRank/projective/ree/witnesses.json), [algorithm and controls](../../T03/COMPUTATIONS.md), [output](../../T03/replay.txt) and [coefficient comparison](../../T04/compare_replays.txt) cover all 181 specializations and 1153 exclusions. Full binomial degree preserves the resultant test. The 71 moduli divide $X^{3^f}-X$, so a nonzero reduced remainder cannot vanish at every root. This forces $2j\equiv1\bmod f$. In the subsequent conjugacy argument [the smallest field](../../T03/03-conjugacy.tex#L123-L144) needs a separate calculation. At $z^3=z+1$ the obstruction is $z^2+1\ne0$. The supplementary test on 19684 points is unnecessary.

On the [matrix group](../../T04/01-model.tex#L64-L117) the lift in position three is $15+24$ and projection reads $15-06$ as in the [specification](../../../../../releases/cfsg-v2.0.0/cfsg.tex#L4343-L4349). The [coefficient check](../../T04/check.txt) distinguishes cubing even in characteristic three. The [word argument](../../T04/01-model.tex#L248-L267) transports kernel equations backwards one letter at a time. Thus [conjugacy](../../T03/03-conjugacy.tex#L245-L294) identifies faithful left actions and gives the required [derived central quotient map](../T30/Exceptional.md#L37-L47).

The [replay instructions](../../../Abelian/COMPUTATIONS.md) and [input checks](../../T04/replay.txt) accompany the proof. I checked all 142 [digest entries](../../../Abelian/SHA256SUMS) at `381ed33ddafde66a22efba2ce460897e4464b24b`. At the assembly revision only the enclosing project README and RESEARCH differ. I used the recorded large replays and checked the three recovery words and simultaneous conjugacy directly.

For a direct route independent of historical URLs in [VI's input list](../../../Abelian/INPUTS.md), I located each of its 18 earlier chapters as consecutive text in the following linked editions at the assembly revision, ignoring line endings and outer whitespace. Add the indicated offset to the cited chapter line to obtain the release line.

| Edition | Chapter numbers | Offsets in that order |
| --- | --- | --- |
| [I](../../../../../releases/odd-order-v1.0.0/odd-order.tex) | 1, 2, 3, 4, 11 | 205, 674, 1811, 3678, 13357 |
| [Embedding, II in VI](../../../../../releases/embedding-v1.0.0/embedding.tex) | 1, 2, 12 | 218, 1149, 9743 |
| [III](../../../../../releases/rank-two-v1.0.0/rank-two.tex) | 1, 2, 4, 5, 8, 15 | 215, 1183, 2670, 3299, 4944, 8385 |
| [IV](../../../../../releases/low-rank-v1.0.0/low-rank.tex) | 2, 22 | 1076, 12983 |
| [V](../../../../../releases/double-covers-v1.0.0/double-covers.tex) | 1, 11 | 229, 3401 |
