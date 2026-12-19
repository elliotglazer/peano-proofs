# Integer combinations of the sporadic relators

[The MM0 specification](word_sums.mm0) and [binary proof](word_sums.mmb) verify the 124 combinations requested at milestone M2 of [v2 §30](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). They also prove 124 corresponding congruence implications, collected into `allCyclicImages`. The file has 326 theorems and the [original 67 primitive rules](Foundation.md). All its theorems have zero judgement premises. Each implication states its own arithmetic hypothesis inside the formula.

## Reading the signed equations

Use a pair of arbitrary naturals $v_{2j},v_{2j+1}$ for the formal difference assigned to generator $j$. The code $2j$ is positive and $2j+1$ negative. For a listed word $w_r$, form
$$
 L_r=\sum_{a\in w_r} v_a,\qquad R_r=\sum_{a\in w_r} v_{a\mathbin{\mathrm{xor}}1}.
$$
These are sums over positions. The terms in the specification use the original word order, retaining repetitions. For example, a positive occurrence of letter zero contributes $v_0$ to $L_r$ and $v_1$ to $R_r$. A negative occurrence interchanges these contributions.

For row $j$ of the supplied left inverse let $m_r$ be the nonzero coefficients. Write $\widetilde L_r,\widetilde R_r$ for $L_r,R_r$ in that order if $m_r>0$, in reverse order otherwise. Use the same interchange on a pair of arbitrary naturals $s_r,t_r$ and put
$$
 (P,N,U,V)=\sum_r |m_r|\,(\widetilde L_r,\widetilde R_r,\widetilde s_r,\widetilde t_r).
$$
For catalogue position $i$, `wordIdentity`$i$`g`$j$ proves the literal polynomial identity
$$
                 P+v_{2j+1}=N+v_{2j}.
$$
Setting just one positive variable to 1 and all others to zero gives the corresponding entry of the integer matrix product. The identities therefore certify that the product is the identity matrix. Every integer is a difference of naturals, so the two-variable representation also allows arbitrary signed evaluations.

The companion `residueRow`$i$`g`$j$ proves for arbitrary $d$ (named `width`)
$$
  \left(\bigwedge_r L_r+s_r d=R_r+t_r d\right)
  \ \Longrightarrow\
  v_{2j}+Ud=v_{2j+1}+Vd.
$$
Scale each equality, reversing it for a negative coefficient. Add them to get $P+Ud=N+Vd$. Substitute the first identity, commute the summands and cancel $N$. The proofs are `residueScale`, `residueSum` and `residueExtract`. Only the relators with nonzero coefficients in that particular row are needed.

For $d>0$ this says every assignment to a cyclic group respecting all relators kills every generator. The same calculation at $d=0$ covers the additive integers. In ordinary mathematics the exponent-sum identities also show that the abelianization of each specified presentation is trivial. The MM0 statements concern the displayed arithmetic identities and implications. They give no order, simplicity or isomorphism certificate.

## Audit

The [proof producer](word_sums.py) sorts signed sums by successive binary splits of the variable indices. Its comparisons and rearrangements emit MM0 deductions. The checker receives no axiom about sorting, relators or matrices. [The inventory](word_inventory.json) traces the final theorem through 292 earlier theorems and 39 primitives, including all 124 identities and their consequences.

[The separate reader](word_boundary.py) flattens the additions in the specification. It reads the unary multipliers, decodes the letters, checks their order, matches the signs of the slack variables and checks the final collection of implications. It compares them to the pinned [words](../catalogue_data/words.json) and [left inverses](../catalogue_data/inverses.jsonl) without importing the producer. The 836 nonzero coefficients touch 293 of the 707 relator positions. The other positions are outside these particular proofs. The reader checks 1,784 unit-vector evaluations and rejects 248 coefficient changes.

The [replay](replay_words.txt) reports 3,655,072 proof instructions. The C checker rejected 326 missing proofs, 124 changed generator signs and 27 changes of modulus.

The [catalogue data and original checker](../catalogue_data/README.md) also verify the balanced words by free reduction. The [three-list verifier](../Presentations.md) addresses the separate presentation problem.

~~~sh
python -B ../catalogue_data/verify.py
python -B word_boundary.py
python -B replay_words.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~

The signed presentation input is mathematical data compiled and reordered from [Tau Ceti](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8), copyright (c) 2026 The Tau Ceti contributors, distributed with the [Apache 2.0 license](../catalogue_data/LICENSE). The specification expresses the relevant signed words as two sums and the coefficients as natural multipliers.
