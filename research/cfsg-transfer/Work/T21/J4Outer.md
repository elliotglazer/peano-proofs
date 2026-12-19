# The outer group at index eight has 2-power order

**Theorem.** If a nonabelian simple table $F$ has a [v2 signed witness, index 8](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L505), then $|\operatorname{Out}(F)|$ is a power of two.

Use [J4 §§1–4](../../HighRank/quasithin/J4.md) and its [verified affine certificate](../../HighRank/quasithin/j4/certificate.json). The small extra checks below are in [J4Outer.mjs](J4Outer.mjs). The proof uses no prior description of either the linear group in degree 11 or its automorphisms.

## 1. The cosets of the affine subgroup

The signed transition argument identifies $F$ with the nontrivial 112-dimensional image, with $F=\langle K,t\rangle$ in the notation of J4. Its subgroup $K$ acts faithfully by the specified 12-dimensional affine matrices on columns, with full translation group $E$ of order $2^{11}$. The linear group $A=K/E$ acts faithfully on $E$. We have $|K|=501397585920$ and $t$ is the indicated involution outside $K$. A Sylow 2-subgroup of $K$ is Sylow in $F$, with $E$ characteristic in it.

For clarity we strengthen the coset calculation of [J4 §1](../../HighRank/quasithin/J4.md) as in [T29 R1](../T29/Ranks.md). The seven weights of the right double cosets of $K$ from the representative list, in order with $w_0=1,w_1=t$, are
$$
       (m_0,\ldots,m_6)=(1,15180,3400320,32643072,28336,54405120,82575360).
$$
The weighted identity gives
$$
                [F:K]\sum_{i:\ w_i\in K}m_i=\sum_i m_i=173067389.
$$
Among all 64 subsets including position zero, only the singleton and full set have sum dividing this total. Since $t\notin K$, the index is the total. The representative lists exhaust the cosets by the positive constant weight argument in J4 §1. Each orbit of $K$ on the right cosets $K w_i K$ has size at most $m_i$, since the specified $H_i\le K\cap K^{w_i}$ has index $m_i$ in $K$. Thus all sizes are equalities, all orbits are distinct and the stabilizers are $H_i$. Here $g^x=x^{-1}gx$.

Any intermediate subgroup has index over $K$ a sum of the orbit sizes including $m_0$, dividing the total. Therefore $K$ is maximal and $N_F(E)=K$ by simplicity. In particular $C_F(E)=C_K(E)=E$ by the faithful linear action.

## 2. Automorphisms fixing the translations

Let an automorphism $\alpha$ of odd prime order fix $E$ pointwise. It normalizes $K$ and for $k\in K$ the difference $k^{-1}k^\alpha$ lies in $C_K(E)=E$. Iterating gives trivial difference by coprime orders. Thus $\alpha$ fixes $K$ pointwise and induces a permutation of $K\backslash F$ commuting with the right action of $K$. By the distinct orbit sizes it preserves the orbit of $Kt$.

In the coordinates of [J4 §3](../../HighRank/quasithin/J4.md) this orbit identifies with the orbit of the plane whose nonzero rows have integer codes $447,751,848$, by their common stabilizer $H_1$. Among all 15180 plane labels just the starting label is fixed by $H_1$. The script checks this by right multiplying each row of each plane by all three generators of $H_1$. Thus $\alpha$ fixes $Kt$ and $t^\alpha=k t$ for $k\in K$ of order dividing $|\alpha|$. Since $t$ carries $H_1$ into $K$ and $K$ is fixed pointwise, one has $k\in C_K(H_1)$.

This centralizer has 2-power order. Indeed $D=H_1\cap E$ consists of the translations annihilated by the indicated two-dimensional row space. The rows initially have last coordinate zero, and translation adds the pairing with the translation column to that last coordinate. Thus $D$ has codimension two. The three generators of $H_1$ on the three nonzero rows give the permutations
$$
                        (0\,1),\ (1\,2),\ 1
$$
in the displayed order. The induced action on $E/D$ is consequently the full $\operatorname{GL}_2(2)$ by duality. A member of $C_K(H_1)$ fixes $D$ pointwise and acts trivially on $E/D$ by the trivial center of this linear group. Its action on $E$ is a shear of order at most two and the kernel of this action lies in $E$. This proves the centralizer assertion. Now $k=1$ and $\alpha$ fixes $t$, contradicting generation. Thus the kernel on $E$ of $N_{\operatorname{Aut}(F)}(E)$ has 2-power order.

## 3. Bounding the normalizer of the linear action

Identify $E$ with columns numbered $0,\ldots,2047$ by bits in increasing row order. Apply the three matrices of the affine certificate to columns with last coordinate zero. On nonzero vectors there are precisely two $A$-orbits, of sizes 276 and 1771 starting at 22 and 1 respectively. In particular any linear normalizer of $A$ preserves the smaller orbit $P$. Here are coordinates recovering 24 letters from this set.

Take the subset
$$
\begin{split}
 B_0=\{&22,124,147,322,341,650,718,787,914,970,993,1039,\\
       &1178,1200,1235,1518,1526,1673,1730,1889,1936,1970,2022\}.
\end{split}
$$
Its orbit has 24 members $B_i$. For $i\ne j$ the intersection $B_i\cap B_j$ consists of a single vector $e_{ij}$. The 276 vectors for unordered pairs are all the different members of $P$. Set $e_{ii}=0$. The checks give
$$
           e_{ij}+e_{jk}=e_{ik},\qquad
                         \langle e_{0i}:0\le i<24\rangle=E.           \tag{1}
$$
For $0\ne y\in E^*$ take the cut of the letters by $y(e_{0i})=0,1$. The two part sizes are always $8,16$ or $12,12$. There are exactly 759 distinct eight-sets.

The graph on $P$ in which distinct vectors are adjacent when their sum is in $P$ is the graph on pairs meeting in one letter. Indeed (1) gives adjacency for meeting pairs. An equality for disjoint pairs would give a relation among the $e_{0i}$ on a nonempty even set of at most six letters by cancellation. One may check directly that no such relation occurs, or use the following orbit count. At vector 22 direct addition gives exactly 44 neighbors in $P$, the number already supplied by the meeting pairs. Transitivity gives the same count throughout. Thus the largest cliques are precisely the $B_i$, since a family of pairwise meeting pairs not sharing one letter is contained in a triangle. A linear normalizer of $A$ therefore permutes the letters, and the permutation determines the linear map by (1). It preserves the collection of eight-sets by the cut construction, since changing the initial letter only changes the values of a cut by a constant.

For one eight-set $B$ and a letter $b$ outside it the script checks all eight-sets through $b$ meeting $B$ in four letters. There are 70 and the four-letter intersections are pairwise distinct. Moreover the membership lists in these 70 sets distinguish the 16 letters outside $B$. Hence fixing $B$ pointwise and fixing $b$ gives identity on all letters. This shows
$$
        |N_{\operatorname{GL}(E)}(A)|\le759\cdot8!\cdot16
                  =2|A|.
$$
The script uses the first eight-set encountered in increasing nonzero row order and the least letter outside it, ordering the 24 labels by first discovery. A negative control using only the first three sets fails to distinguish the outside letters.

## 4. Conclusion and bounds

Every automorphism of $F$ can be adjusted by an inner one to preserve the selected Sylow 2-subgroup, hence also its characteristic subgroup $E$. Thus $N_{\operatorname{Aut}(F)}(E)$ maps onto $\operatorname{Out}(F)$ with kernel $K$. Its image on $E$ normalizes $A$, as $K=N_F(E)$, so §§2–3 give the theorem.

For the new checks all input matrices and planes are read in exactly the encoding of [J4, verification](../../HighRank/quasithin/j4/verify.mjs). Only the small affine matrices are needed after the comparisons in that reference. The lists have fixed bounds 2048 columns or rows, 24 stars, 759 eight-sets, 15180 planes and 64 subsets, with the group and automorphism masks elsewhere bounded in the original table. The argument therefore uses the finite tests and supplied-transition induction of [Fixed F2](../../HighRank/transfer/Fixed.md) in $I\Sigma_1$.
