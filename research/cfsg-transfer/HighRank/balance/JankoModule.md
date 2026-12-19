# Direct identification for the five-letter centralizer

**Theorem JM.** A finite nonabelian simple $G$ with elementary Sylow two-group of order eight and $H=C_G(t)=\langle t\rangle\times A_5$ is unique up to isomorphism. It has the exact tag-3 witness at zero-based index 5 of the [pinned catalogue](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L496-L582).

We follow the characteristic-eleven idea described in [Chevalley, *Le groupe de Janko*, §II.5](https://www.numdam.org/article/SB_1966-1968__10__293_0.pdf#page=15), reporting Janko's proof. The degree calculation, unramified line theorem and trace comparisons below supply all the needed steps. There is no appeal to a classification of the sporadic groups, to a character table as an input, or to an external uniqueness theorem. The signed-word comparison at the end uses the same finite image and upper bound as [20](../projective/20-five.md).

## 1. A seven-dimensional module

Apply [JO](JankoOrder.md). At $p=11$ the centralizer of the group of order eleven has order eleven, the automizer is full and every element of $G$ is conjugate to its inverse. Thus [DL](DefectLine.md) applies with $m=175560/11$. The ordinary rows of degrees prime to eleven, counted individually, form a line beginning at the principal character. Consecutive vertices have opposite degree residues modulo eleven. Use the labels of JO §4. The five remaining positions of residue one carry the labels
$$
                           1,2,6,7,8 ,
$$
and the five of residue minus one carry
$$
                           3,4,5,5,5 .
$$
Here the three copies of label 5 stand for distinct ordinary rows with identical restrictions to $H$.

We can test this line solely on $H$, of order 120 prime to eleven. If the successive ordinary restriction vectors are $u_0,\ldots,u_{10}$, the simple modular characters on the edges have restrictions
$$
          v_0=u_0,\qquad v_i=u_i-v_{i-1}\ (1\le i\le9),
                 \qquad v_9=u_{10}.                            \tag{1}
$$
Each is an ordinary character on $H$ under the prime-to-eleven lift of eigenvalues by [Fields, FM-06](../../Transfer/Fields.md). Thus each must satisfy the ten nonnegative multiplicity tests of JO (5). Except for $v_0$ the corresponding simple modules have dimension at least seven. Indeed the other edges label distinct nontrivial simples, faithful by simplicity. On the elementary abelian Sylow group $P$ of order eight there must be a nonprincipal weight, and all seven then occur, since its order-seven normalizer action cycles both nonzero elements and nonzero linear forms.

Interleave the two displayed lists in all $5!\cdot 5!/3!=2400$ orders starting after the principal vertex with a minus label. The recurrence (1), degree bound and multiplicity tests leave the following six words. The column at right records the degree of each edge in order.

| word | degrees |
|---|---|
| 03657524851 | 1, 75, 58, 62, 71, 49, 7, 69, 64, 56 |
| 03658514752 | 1, 75, 58, 62, 71, 49, 7, 69, 64, 56 |
| 05736524851 | 1, 119, 14, 62, 71, 49, 7, 69, 64, 56 |
| 05756324851 | 1, 119, 14, 106, 27, 49, 7, 69, 64, 56 |
| 05836514752 | 1, 119, 14, 62, 71, 49, 7, 69, 64, 56 |
| 05856314752 | 1, 119, 14, 106, 27, 49, 7, 69, 64, 56 |

The replay is procedure *paths* of [janko_one.py](janko_one.py), with the command, digest and controls in JO §5. It computes all eight coordinates by successive integer subtractions. For $v_6$ the result in JO (4) is always one of
$$
                 (7,-1,-1,2,1,1,0,1),\qquad
                 (7,-1,-1,1,-1,1,-1,-1).                      \tag{2}
$$
Thus there is a faithful representation on a space of dimension seven over the finite residue field $k$ of characteristic eleven. Its trace at every involution is $-1$. Its trace at any element of order five is one of the roots of $X^2+X-1=0$, namely $3,7$ in the prime field, and squaring such an element interchanges the two values by $X'=-1-X$. Both order-five classes occur in $H$ by JO. These are only necessary line tests. It is immaterial which of the six words extends to a full decomposition matrix.

## 2. The generating subgroups

By [01 §§2–4](../projective/01-eight.md) we have
$$
             N_G(P)=P\rtimes\langle c,\tau\rangle,\quad
             |c|=7,\quad|\tau|=3,\quad \tau c\tau^{-1}=c^2 .
$$
Indeed the group on the seven nonzero elements is nonabelian of order 21. Take a complement to $P$ by coprime splitting, and within it one to the normal subgroup of order seven, using the appropriate generator of the complement of order three.

By JO the normalizer of $\langle c\rangle$ has order 42 and induces all six automorphisms. Take a complement of order six containing $\tau$, using Sylow conjugacy at three to make the choice. Its involution $y$ inverts $c$ and centralizes $\tau$. Let $s$ be the unique nonidentity member of $C_P(\tau)$. The order-three action has a fixed line on the binary three-space and is nontrivial. We have $s\ne y$, since an element of $P$ normalizing $\langle c\rangle$ would centralize it and the centralizer has odd order. Now $s,y\in C_G(\tau)\cong C_3\times D_{10}$ by JO. Their product has order five.

The group generated by $N_G(P)$ and $y$ has order divisible by $168\cdot5$. Its index divides $11\cdot19=209$. It contains the entire normalizer of $\langle c\rangle$, so its index in $G$ is one modulo seven by comparing the two Sylow counts. None of $11,19,209$ is one modulo seven. Therefore these subgroups generate $G$.

## 3. A basis that forces the matrices

In the module of §1 each nonprincipal weight of $P$ has multiplicity one and there is no principal weight. Label the lines by $\mathbf Z/7$, taking line zero to be the one fixed by $\tau$. Choose one nonzero vector $e_0$ there and use $e_i=c^i e_0$. The element $c$ now acts by $i\mapsto i+1$, and $\tau$ by $i\mapsto2i$ with the same scalar on every basis vector. That scalar has cube one and seventh power one, since $G$ is perfect and the permutation of labels is even. It is one. The image of $P$ is generated by the conjugates of $s$ under $c$ by transitivity.

Write $D$ for the diagonal matrix of $s$. Exactly three of its entries are $+1$, as three nonzero linear forms vanish at $s$. They form one three-cycle of $\tau$. Replacing the generator $c$ by a suitable power, preserving its relation with $\tau$, we may therefore take
$$
                 (D_i)_{i=0}^6=(-1,1,1,-1,1,-1,-1).
$$
The matrix $Y$ of $y$ satisfies $Yc=c^{-1}Y$ and commutes with $\tau$. Hence $Y_{ij}=B_{i+j}$, with indices modulo seven, where
$$
                        B=(a,b,b,e,b,e,e).
$$
All entries so far are in $k$, possibly larger than the prime field. Trace and the diagonal of $Y^2=I$ give
$$
               a+3b+3e=-1,\qquad a^2+3b^2+3e^2=1.              \tag{3}
$$
Also
$$
                 \operatorname{Tr}(DY)=-a+3b-3e=1+6b.
$$
For the trace of $(DY)^2$ the coefficient of $B_j^2$ is $\sum_i D_iD_{j-i}$. The seven coefficients are $(-5,-1,-1,3,-1,3,3)$. Thus in characteristic eleven
$$
      \operatorname{Tr}((DY)^2)
            =-5a^2-3b^2+9e^2=-5+b^2+2e^2.                      \tag{4}
$$
Since $sy$ has order five, (2) gives $1+6b\in\{3,7\}$, so $b=4$ or $1$. The trace in (4) is $-1-(1+6b)$, forcing $e^2=9$ for either choice. Substituting $a=-1-3b-3e$ in (3) gives $e^2+e+7=0$ for $b=4$ and $e^2+2e+7=0$ for $b=1$. The first would give $e=6$, contradicting $e^2=9$. The second gives $e=3$, hence
$$
                             (a,b,e)=(9,1,3).
$$
This rules out additional choices even in an enlarged residue field.

It follows that every group satisfying JO is represented faithfully by the **same** subgroup of $\operatorname{GL}_7(11)$, generated by $D,c,\tau,Y$ in these coordinates. There is no need to assume that a module is initially defined over the prime field. The computed generators lie there and generate the whole image.

## 4. The catalogue witness

Take the pair of matrices in [the fixed image data](../../B5/eights.json) at index 5, and let $K$ denote the group they generate. We use [20 §§1–2](../projective/20-five.md), with its direct input from [SmallImages](SmallImages.md) and [Presentations](../transfer/Presentations.md). Specifically, the matrix products satisfy the actual signed words, the image has order $175560$, and the corresponding coset deductions at the subgroup generated by $ab$ give at most 25080 cosets. Since $(ab)^7=1$, the presented group maps isomorphically onto $K$. The calculation and the elementary arguments of 20 §2 also prove that $K$ is simple with elementary Sylow eight and centralizer $2\times\operatorname{PSL}_2(5)$. These facts are obtained there before using any external recognition at five.

Apply §§1–3 to $K$ and to the input $G$. They are isomorphic, proving uniqueness and the required presentation identification. For explicit existence of the third list use [Fixed F3](../transfer/Fixed.md). Choose a representative word at each element, taking the empty word at the identity. Every signed-letter transition is an equality in the presented group, so it has a finite path of the prescribed insertions and deletions. Transport the generators, words and paths by the isomorphism. As the order is a fixed standard integer, [Fixed F1](../transfer/Fixed.md) applies to the finite existence statement with the exact tag-3 predicate. This replaces the historical uniqueness call in 20 §3.

The division between local proofs and the finite input is important. Neither the observed order of $K$ nor names of its classes were used to derive the input order or the module. The input order was proved from the section equations in JO. Only the final comparison uses both directions for the literal presentation.
