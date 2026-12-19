# The outer groups at indices 11 and 12 have 2-power order

**Theorem.** If a nonabelian simple table $F$ has a [v2 signed witness](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L505) at He or Ru, then $\operatorname{Out}(F)$ is a 2-group.

## 1. Method

Let $S$ be a Sylow 2-subgroup of $F$. We exhibit a generating pair $g,h$ of $F$ such that, for $x=g,h$,
$$
                D_x=S\cap x S x^{-1},\qquad C_F(D_x)\le S .           \tag{1}
$$
An automorphism $\alpha$ of odd prime order fixing $S$ pointwise fixes $x$. Indeed for $t\in D_x$, both $t$ and $x^{-1}tx$ are fixed, so $x^\alpha x^{-1}$ centralizes $D_x$. It lies in $S$ by (1), hence is fixed by $\alpha$. Iteration to the order of $\alpha$ gives $x^\alpha=x$. Thus $C_{\operatorname{Aut}(F)}(S)$ is a 2-group by generation.

We also prove $\operatorname{Aut}(S)$ has 2-power order. Then the full normalizer of $S$ in the automorphism group is a 2-group. Its image in the outer group is onto by Sylow conjugacy, giving the theorem.

## 2. The inherited models and order checks

All assertions used below concern nontrivial generated images on the literal relations, with the given signed transition paths transporting the *input* table isomorphically onto those images by [SporadicRank §2](../../B6/SporadicRank.md). Conjugation by an isomorphism transports automorphisms and the inner subgroups. The proofs do not require the reverse comparison for producing witnesses.

* For He use [Held §§1–2](../../B6/Held.md) and [its replay](../../B6/held.mjs), with the 8330 points indexed by first discovery. Take $S$ as the group $U$ on the four prescribed registers in that order and $(g,h)=(a,b)$ of §2 there. The transport exponents for the two words are $(21-1)/2$ and $(7-1)/2$, with targets $U[5]$ and $U[449]$. The group order is 4030387200 and $S$ has order 1024.
* For Ru use [BinaryActors §§1–2](../../B6/BinaryActors.md) and [its replay](../../B6/binary.mjs), with the degree-28 binary matrices acting on columns. Take $S$ as the group $U$ on the three prescribed registers in order and $(g,h)$ as the two registers specified by the factors entry. The group order is 145926144000 and $S$ has order 16384. The first vector of the old separating base is 1, whose orbit has 4060 elements.

The previous tests verify these group orders, generation, and separating bases in both actions. Their only use as bases here is that equality of two elements of $F$ may be tested by comparing the images of the listed base points. For the computations in §4 we build other bases.

## 3. A small characteristic quotient

In [TwoOuter.mjs](TwoOuter.mjs), enumerate $S$ from identity by right multiplication by the given generators. If there are $d$ generators, start the identity with label zero and toggle bit $i$ on appending generator $i$, starting at zero. Check label consistency at every repeated element and occurrence of all $2^d$ labels. This is a homomorphism to the elementary abelian $2^d$ by multiplying along the words. It identifies $S/\Phi(S)$ since that quotient has dimension at most $d$ and the label map kills $\Phi(S)$.

For each label count elements of each order $1,2,4,8,16$ in the coset, by repeated squaring. Group labels by their resulting five counts. The labels belonging to parts of size at most two are exactly
$$
           \begin{array}{c|c|c}
            &\text{labels}&\text{order of their span}\\ \hline
            \mathrm{He}&0,2,4,9&8\\
            \mathrm{Ru}&0,1,2,3,4,5,6,7&8 .
           \end{array}
$$
An automorphism of odd order fixes each such label. Their span has codimension at most one, so the automorphism acts trivially on the entire quotient, as the residual shear group has exponent two. For clarity the kernel of the action on the Frattini quotient is a 2-group. Indeed all tuples lifting a fixed basis generate $S$, since a maximal subgroup containing those lifts would give a nonzero linear functional annihilating that basis. The kernel acts freely on these tuples, whose number is a power of two. This proves the assertion on $\operatorname{Aut}(S)$.

## 4. Centralizer test

The table shows all data needed for (1). Here $\Omega$ denotes the orbit specified in §2, $b$ is a point label, $D=D_x$, and $D_b$ its stabilizer.

| Index | $x$ | $b$ | $\lvert D\rvert$ | $\lvert Db\rvert$ | $\lvert\operatorname{Fix}_\Omega(D_b)\rvert$ | Nonunit tree sizes | Surviving images | $\lvert C_S(D)\rvert$ |
|---:|---|---:|---:|---:|---:|---|---:|---:|
| 11 | $g$ | 6 | 128 | 32 | 66 | 8330,4480,54,2 | 2 | 2 |
| 11 | $h$ | 0 | 512 | 256 | 346 | 8330,720,168,4 | 4 | 4 |
| 12 | $g$ | 1 | 2048 | 128 | 2 | 4060,1755,640,32 | 2 | 2 |
| 12 | $h$ | 1 | 4096 | 1024 | 12 | 4060,2304,975,16 | 4 | 4 |

The following explains why the final counts are rigorous upper bounds without enumerating all elements of $F$.

1. Enumerate $D$ by testing $x^{-1}t x\in S$ for $t\in S$. Enumerate $C_S(D)$ by testing commutation. List the first 32 distinct points $b_i=d_i b$ as $d_i$ runs through $D$ in inherited order, keeping the last $d_i$ for a repeated image. These points will form a separating base for $F$.
2. For each level $i$ construct a tree of distinct images of $b_i$ by a list of elements fixing the preceding points. Start with identity at the root. An edge for $a$ extending a representative $u$ has image $a u b_i$ with representative $a u$. For every level choose any one representative. The products $u_1 u_2\cdots u_{32}$ taken over all these choices are different, since the first different choice is detected on its own point after removing earlier representatives on the left. The product of the 32 tree sizes equals $|F|$ in each row by the displayed data. Thus the products exhaust $F$ and the points separate $F$. This count needs only that each edge uses a group element fixing the earlier points.
3. To test an image tuple, read its first point in the first tree, then apply the inverse representative to the remaining images. Continue at the next tree, rejecting any tuple with a missing entry. The decomposition in step 2 shows this test never rejects an actual tuple of images. An element $c\in C_F(D)$ must send $b$ to some $y$ fixed by $D_b$. Then $c b_i=d_i y$ for all $i$. Thus the number of surviving choices of $y$ bounds $|C_F(D)|$ from above, since the $b_i$ separate $F$. In every row the count equals $|C_S(D)|$, proving (1).

For reproducibility the trees start with the two original permutation generators in the first case and the two recovered matrices in the second. At each level use the current list members fixing all previous points. To enlarge the list use at most 80 words of 57 letters in the generating pair and inverses in signed order. The seed 314159 is multiplied by 16807 modulo 2147483647 before each letter, choosing the residue modulo four and multiplying on the left. Strip the resulting word from the first tree downwards by inverse representatives as above. At the first missing image put the current residue into the list and rebuild the trees. Every inserted element is a product of checked elements, and every preceding point is fixed. The tests of the final sizes supply all completeness assertions, independent of how the trial words were chosen.

## 5. Evidence and transfer

Run the two inherited replays in §2 and [TwoOuter.mjs](TwoOuter.mjs) in order. The latter checks separately that the surviving images equal the actual images by $C_S(D)$. It also checks failure after toggling one generator label and after reducing the first tree size by one. Every enumerated Sylow list and ambient point orbit is bounded by the indicated input sizes. The remaining products and tests are on fixed finite records. The variable part consists of the transfer along the signed derivations, conjugation by the resulting bijection and finite automorphism, order and Sylow tests. These have the uniform arithmetic interpretation of [Fixed F2](../../HighRank/transfer/Fixed.md) in $I\Sigma_1$.
