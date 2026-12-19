# From the order calculation to the tag-3 witness

This note separates the **existence proof** for $C(G)$ from an explicit numerical record. [Recognition](Recognition.md) proves an isomorphism from the specified simple matrix group $S$ to $G$. Section 2 of [Co1Model](Co1Model.md) gives the opposite direction required for the presentation by reducing words to a list of the right size. Here are the details for the move relation of [v2 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).

## 1. Elementary paths

Number $a,\ldots,h$ by $0,\ldots,7$. A positive letter $j$ has code $2j$ and its inverse code $2j+1$. A path is a finite list of words, including both endpoints. Its steps insert or delete an inverse pair, a listed signed relator or its inverse, in any context. Write $\equiv$ for existence of such a path. One-term paths witness reflexivity.

Paths concatenate at an equal endpoint, reverse, and admit arbitrary prefix and suffix contexts. Inverting all the words also preserves the move test because the inverse of an inserted relator is allowed. A pair $u^{-1}u$ or $uu^{-1}$ for any word contracts by successive inverse cancellations. For each generator $b$ there is a two-step path
\[
                  b^{-1}\ \longrightarrow\ b^{-1}bb\
                         \longrightarrow\ b .
\]
This uses the listed square and a cancellation. Thus a relator scanned with positive letters has a path to the actual signed relator, by reversing the necessary letter paths, followed by one deletion. For a cyclic rotation $vu$ of a proved identity $uv$, insert $u^{-1}u$ on the left, apply the identity to the middle $uv$, then cancel. These are sufficient rules to use the scans in the scripts with the original signed relator list. Reordering the scans adds no move.

## 2. Proof carried by a coset table

At a level $H\le D$ in the calculation, use words for the generators of $H$ on the same alphabet. Give every original row a representative $t_i$, with $t_1$ empty. A fresh neighbor $j$ of $i$ across $b$ may be named $t_i b$. The proof for this edge is the one-term path. For every other edge $i\xrightarrow{b}j$ retain a word $h$ on the subgroup and a path
\[
                              t_i b\equiv h t_j .                           \tag{1}
\]
A merge has the same form with $b$ empty. A loop from an initial subgroup generator at row 1 uses that generator as $h$.

The reverse edge follows by cancellation. More generally $t_i u\equiv h t_j$ gives $t_j u^{-1}\equiv h^{-1}t_i$ by inserting $h^{-1}h$, reversing the path in context and cancelling $uu^{-1}$. Reverse letters may then be made positive by §1. Two successive edges concatenate their left factors in the order of traversal. The same operations redirect an edge after a merge. For example, if $t_i\equiv p t_{i'}$ and $t_j\equiv q t_{j'}$, the redirected factor in (1) becomes $p^{-1} h q$.

For a scan suppose one knows $t_i u b v\equiv h t_t$, and that following the known ends gives
\[
               t_i u\equiv l t_j,\qquad t_t v^{-1}\equiv m t_k .
\]
Then $t_j b\equiv l^{-1} h m t_k$ by contexts and cancellation. When $b$ is empty this is a merge. A competing pair of targets is the same calculation by reversing one of the two paths. The initial total scan is supplied by a cyclic identity and its known first edge. Thus all edge and coincidence deductions preserve the path invariant. Pointers used to find representatives can be expanded to their previous merges, in order of creation. Compressing a pointer just composes these paths.

The auxiliary table on $abcdf$ has trivial subgroup. Following its closed path at row 1 proves
\[
                       d(cbc)d(bcbcb)d(cbcb)\equiv 1 .
\]
Here and below $1$ as a word denotes the empty word. The table on $abcf$ likewise proves $(abc)^5\equiv 1$. Thus the added scans have actual move paths, even if these paths are long.

For the full blocks of the $abcdef$ table, a row in block $r$ named by $h\in H=[abcef]$ has representative $t_r v_h$ for the chosen lower-level word $v_h$ with image $h$. Right translation by $k\in H$ uses a lower-level reduction $v_h v_k\equiv v_{hk}$. Its proof is supplied by §3 for the preceding levels. A new block needs only its first representative, obtained by an extension by $d$. In the initial block each $v_h$ is a subgroup word, proving the identified cosets directly. Merging all five translates of a pair is justified by putting the translating letter in the suffix and using the lower-level reductions. The backward scan for a chunk uses its inverse, as in the general scan formula.

## 3. Reduction and uniqueness

The ordinary order chain has these successive alphabets and bounds.

| Alphabet | Number of surviving representatives for this level |
|---|---|
| $abcf$ | 120 |
| $abcef$ | 336 |
| $abcdef$ | 22275 |
| $abcdefg$ | 47104 |
| $abcdefgh$ | 98280 |

Choose the empty word at the base row of every level. A table whose edges are all present reduces any word $w$ on that level to $h t_i$ by prefix induction. Use (1) on the new last letter. The new left factor appends to the current subgroup word. Then reduce the resulting subgroup word one level down, with $t_i$ in the suffix. Thus any word has a path to one of the products of the five representatives, taken in the order of the table. When the third level is being built only the first two levels are needed for the block multiplications. Their $120\cdot336$ products already have distinct images since the small matrix enumeration gives exactly 40320 elements.

At full length there are $n=4157776806543360000$ products of representatives. The matrix group has at least $n$ elements by the five orbit lower bounds of Co1Model §1. Each matrix is an evaluation and evaluation is constant on paths. The products therefore evaluate bijectively, by finite counting. In particular the identity has the empty product of base representatives. This is a finite-list argument throughout. It also shows that every lower-level reduction used for a block multiplication is valid without any assumption about the full group.

## 4. Transport to the input table

In [Recognition §5](Recognition.md), $B\le S\times G$ projects onto both factors and has $|B|\le2|S|$ by the alternate top enumeration. The first kernel has order at most two, hence is central. The image of a central element belongs to $Z(G)$ because the second projection is onto. Since $Z(G)=1$, the first kernel has trivial second projection. It also has trivial first projection by definition. Thus **the first kernel is trivial**. Its inverse projection identifies the second coordinate as an epimorphism $S\to G$, an isomorphism by simplicity of $S$ and nontriviality of $G$. This uses the shorter order bound only to identify $G$. The word reductions above use the full list of 45 identities and the smaller bound $n$.

For a numbered input table $G$ and this isomorphism $\alpha$, the record of v2 §3 can now be assembled as follows.

1. Use the eight images $\alpha(a),\ldots,\alpha(h)$ in that order.
2. For each table element $g$, select the unique product of representatives evaluating to $\alpha^{-1}(g)$. Take its concatenation as $u_g$, with the empty word for the identity.
3. For each pair $(g,b)$ in table order and then signed-letter order, reduce $u_g b$ by §3. Its terminal product is uniquely the one for $g\bar b$, so the reduction gives the required path to $u_{g\bar b}$. Expand the operations of §§1–2 into elementary moves before using the test.

For the proposed $I\Sigma_1$ proof, induction on the number of deductions may collect the words and paths at each finite stage. Their existence is witnessed by finite sequences with elementary move checks. A scan of length bounded by the supplied word uses prefix induction, and only five successive levels occur. All indices for the finite selection and collection in steps 1–3 are bounded by the table sizes. There is no need for a general decision procedure for derivability.

## 5. What has and has not been computed

The supplied scripts compute the finite matrix facts, scan and merge counts, the auxiliary closed paths in the two coset tables, subgroup order bounds, flag incidences, and short fillings. They do **not** store all word paths attached to all the intermediate edges or expand the uses of context and cancellation into the numerical move lists. They do **not** instantiate an isomorphism on a supplied arbitrary input table, enumerate its $n$ representative words, or serialize and run the v2 verifier on its $16n=66524428904693760000$ signed transition paths. These are the remaining tasks for a literal tag-3 record. If the concrete input is the seed group one also needs a fixed numbering of that group's full table, with identity first, and the ordered evaluation map for that numbering.

The paper conclusion is existence of this record under the theorem's hypotheses. A derivation of that statement in MM0, and an independently replayed numerical witness for a particular fully numbered table, are separate deliverables.
