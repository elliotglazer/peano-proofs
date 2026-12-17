# Binary squares and the finite rank argument

This note examines §§86–90 of *Polynomial density Hales–Jewett in Peano arithmetic*, in particular the inference from Proposition 89.1 to Theorem 86.1. The source checked has SHA-256 `ce9cc2082dffb7a034c74e933d93c8f9595bad3813d3f8afef6b1f70f2c8e61c`. The section names below refer to this version.

## Scope and conclusion

The cutoff argument in §87 and the physical transfer in §90 work with the constants displayed there. The intervening argument must distinguish the information describing a fixed program from the sizes of its computed data. The following restriction on Lemma 88.1 is important. The rank count applies to **bounded descriptions of the local rules, including the conditions identifying the programs used by those rules**. A bound on the levels of the numerical tests alone would give a false general principle.

The restriction can be imposed in the binary application. The construction below gives one way of doing so without increasing the arity. The numerical counts in §89 are upper estimates for an informal proof. The checks here cover their logical interfaces, the numerical searches, conditional sampling and the order of choices. They use the estimates proved in the binary appendix. They do not establish the general density theorem afresh or give a machine-checked derivation of Proposition 89.1.

## An obstruction to an unrestricted reading of Lemma 88.1

Put \(B=2^{40}\), \(s=2^{64B}+20B+100\) and \(R=R_{514}(s)\). Let \(Q(z)\) say that \(z>1\) and the regressive coloring property of §87 holds on \([z-1]\) at arity \(514\) and target size \(s\). This has a short bounded formula. For instance, use a slot for each base-\(z\) encoding of a tuple, with \(z\) bits per slot, and quantify the color table below \(2^{z^{515}}\). Read only the slots for increasing positive tuples. The proposed homogeneous set is a bit mask below \(2^z\), with a bounded partial sum table. All the constants in this test have small term height.

There is an ordinary finite verification of \(Q(R+1)\). In particular a proof by evaluating that closed bounded instance can use small unbounded rank and arbitrarily long numerals or expressions. Yet \(\exists z\,Q(z)\) has no witness at most \(R\), the proposed cutoff at input bound zero. The same example works if one breaks a numeral into successive instructions for appending binary digits. A condition saying only that a record was produced by legal bit appends does not specify *which* digits were appended. The identifying information cannot disappear on passing from one existential witness to the next. This example concerns an unrestricted extension of the rule. It respects neither the height restriction on the long numeral in §87 nor the description restriction given next.

## A sufficient description convention for §88

A fixed numerical construction is presented by an acyclic list of instructions. References to earlier constructions are by position. Use elementary register templates, composition, branching, finite iteration, search, program execution and a query with a specified level. Lists allow one input or output even for a rule of variable arity. Pairing and projections, list reads, appends and relocations are the elementary routines of §88.1. A query about a search refers to the appropriate earlier program at the lower level. Iteration in a numerical argument uses a loop in the program.

Set \(H=2^{20}\). Permit at most \(2^H\) rows with 32 fields per row, each field less than \(2^H\). One row contains a tag, a level, any literal operands and the needed references. Use further rows for a list of operands. This is a bound on the **source description**. A runtime input, a bound supplied by an earlier operation, a program obtained by a numerical construction, a trace and the output of a search may all be larger.

Use the arithmetic pairing \(p(x,y)=(x+y)^2+x\). The fixed source \(\sigma\) has a closed term as follows.

* Write each field in binary by the operations \(x\mapsto 2x+b\), \(b=0,1\), at height at most \(2H+2\).
* Pair the 32 fields in a balanced tree. Pad the rows to the next power of two and pair the rows in another balanced tree. Pair on the length. Each pairing adds at most three to the height. Thus the total height is at most \(5H+20<2^{23}\).
* A lookup with a fixed row index follows at most \(H\) edges. Each child has a closed term which is literally a subterm of the parent. The two possible exact projections follow from the elementary pairing identities. Prove the reads by these identities on successive lines. There is no need to evaluate the term and reinsert its value as a unary numeral.

Here is the condition needed in the discharge argument. For each prefix length \(i\) let \(D_i(s)\) check the following data in one record \(s\).

1. For each \(j<i\), a path of pair projections from the **fixed term for \(\sigma\)** reads row \(j\). The choices on the path are the bits of the row index in the padded tree.
2. The indicated input codes are read from the specified earlier positions, and the output code and the stored work certify the prescribed syntactic construction on these inputs, including relocations, query tags and literal operands.
3. The record retains the earlier prefix, or a certified copy of it, so a later line can recover the same previously used fields.

Each test is bounded. Store paths and intermediate code manipulations as lists, with the witnesses already in \(s\), and check their local steps by bounded scans. Compilation itself asks no halting question. If the original code is passed as a numerical argument, retain the hypothesis identifying that argument as well. The semantic trace and totality implications are separate from this syntactic check.

For each fixed \(i\) prove
\[
 D_i(s)\ \longrightarrow\ \exists s'\,
       [D_{i+1}(s')\wedge\operatorname{Prefix}(s,s')].
\]
The input row is available by the projection identities, and the elementary constructor supplies its work. To eliminate \(s'\), extend the validity of the implication using the longer record to the next parameter interval, exactly as in §87. Its conclusion must be independent of \(s'\). Discharge from the end back to the empty record. Alternatively keep the specified tuple of earlier codes as the common parameter of the two implications in §88. Neither procedure adds a nested unbounded quantifier per instruction. The term for \(\sigma\) need not be below \(a_1\). Instantiation uses a later cutoff for the term. The other tests on its projections are bounded even if the value is large.

The extra description fits inside the displayed height reserve. Keep the fixed source term on a separate equality or read branch, with one bounded scan of rows and their local work. The projection path is checked as a list, with one pair test at an indexed position. Including the term and the bounded checks still costs less than \(2^{24}\) on this branch. For auxiliary hypotheses use numerical tuple fields and balanced Boolean conjunctions. Even a conjunction indexed by the source rows would add at most \(H\) to the height. The graph and induction budgets in §88 therefore suffice. Proof length remains unrestricted within this convention.

### Size check for the binary constructions

One can keep this check separate from the quantifier count. Use one definition per numerical operation in the expressions, hypotheses, conclusions and induction predicates of §89 and the cited parts of the probability and binary appendices, including the finite additive lemma. Refer to a previous definition by its number. A proof of a lemma is never copied into the program using its conclusion. The number of written operator and reference positions is below \(2^{24}\), even counting one per byte in the full source. This count is for positions in the written recipes, before providing the following helper operations.

The following coarse allowance makes the treatment of implicit loops explicit. Reserve four helper layers in each of eight groups, and \(2^{16}\) immediate instructions or calls per helper. The groups are ordered from the elementary ones upwards.

| Group | Operations used for a single call |
| --- | --- |
| Elementary programs | Register instructions and copy, address changes, conditional transfer, loop and first search. A query dispatch needs at most 513 possible level tags. |
| Codes | Pair and bounded inverse, binary field access by division, scans, append and reformat. Lists of configurations contain the data for an interpreter step. |
| Arithmetic | Signs and rational pairs, complex pairs, finite powers and sums, series truncation by a rational tail test. Indices and precisions are arguments. |
| Finite families | Enumerate tuples, subsets, permutations and maps by digit scans. Tabulate a relation, count or sum on a list, minimize or search it, and iterate a row update. Matrix reduction, rational elimination and subgroup generation use the same loop on the current table. |
| Scalar names | Evaluate an expression on supplied rational names, propagate errors, search for strict signs and use halting tests for exact comparisons. Store branches. A limit uses a tail query and one new precision. A compact choice uses cell membership, an infinite occurrence test, a refinement loop and one witness search. |
| Events and laws | Evaluate a cylinder or simple function by a finite sum. A named union takes one limit of finite unions. Truncate, round and test cells. Conditional averages use finite ratios then a norm limit. A product law uses one finite product for each prefix. |
| Samples and comparisons | Enumerate a prescribed record, form a conditional trial, compare labels on a list, count classes, evaluate a finite group identity, compute a finite average or test a bound. Consecutive named limits or new kernels use separate definitions. |
| Parameter choices | Form a finite request list, test simultaneous conditions, find a threshold, take maxima and iterate a schedule. An assertion about a list is a query with that list as argument. |

Here each row describes a repertoire of helpers. In each group keep a single update, its loop, the extraction of an entry from its output and the assembly of a requested list as separate operations. The bodies need only the indicated arithmetic expressions or calls to earlier operations, with each written subexpression already charged its own position. In particular a column trial over \(k\) rows, a prescription on \(m\) blocks and a search over a simplex mesh use no fixed list of \(k\), \(m\) or mesh-size instructions. One iteration for each instruction of a program supplied as data is a loop with a finite case dispatch. Even giving every tag 100 instructions at a dispatch fits \(2^{16}\). Products and membership on a finite list need just the indexed read, the test and the accumulator update. In the analytic operations the index over precisions, including the level of a finite grid, is always numerical. Neither a convergence threshold nor a table of the witnesses in a particular instance is a fixed operand.

Thus the additional helper count can be taken below
\[
 2^{24}\sum_{j=0}^{32}(2^{16})^j < 2^{537} < 2^H .
\]
The bound uses sharing of earlier written expressions, including earlier named search and jump routines. Nonliteral powers, group orders and lists of test points are obtained by computation. Literal field widths of \(H\) bits suffice for the tags, addresses, displayed small coefficients and indices. This is a construction estimate for the particular repertoire, with no size conclusion for an arbitrary paper proof that happens to use the same oracle levels.

## The cutoff calculation

For the §87 coloring there are at most \(C=2^{2^{2B+4}}\) formula and closure tests. Binary syntax trees of height \(B\) use fewer than \(2^{B+1}\) positions. The payload on inputs below \(m\) therefore takes at most \(Cm^B\) bits. With \(h=\lfloor x^{1/4}\rfloor\) and \(2^{Cm^B}\le h\), the two clipped difference coordinates and this payload have at most \(h(h+2)^2\le x\) values once \(h\ge4\). The zero convention covers the other cases.

Among the four vertices after a sufficiently large minimum \(x\), constant pairwise highest differing bit below the clip is impossible on a triple. For the length indices, the equality sentinel would make all four lengths equal. Moving the minimum to the first of the four then exposes a common actual highest differing bit on the remaining three, since \(h(y)>\lfloor\log_2 y\rfloor\). Thus the second vertex \(z\) after \(x\) is at least \(2^{2^{h(x)}}\). For \(j=\lfloor\log_2 x\rfloor\ge64B\),
\[
 h(x)-2\ge 2^{\lfloor j/4\rfloor}-2\ge 2^{2B+4}+B(j+1),
 \qquad \log_2 h(z)\ge 2^{h(x)-2}\ge Cx^B .
\]
The comparison starts at the first four \(j\)'s and doubles the power term every four steps. Hence \(m(z)\ge x\).

With \(T=2B+r+8\), the last selected index and the padding require \(4T+2+r+4=8B+5r+38<20B+100\). Stability at \(b_i\) applies to all assignments below \(a_i\). One extra bit at \(b_0\) for the simultaneous closure gives validity on the whole next parameter range by changing the first cutoff from \(a_1\) to \(a_i\) and keeping a common tail. This handles both generalization and the witness discharge above. For term instantiation use the formula *after substitution* at the enlarged cutoff, then its own stability. For induction, use one common tail after \(a_2\) for the initial, predecessor and successor tests. Finite induction on this one table suffices. The independent PA proof of totality thins the arithmetically defined infinite coloring a fixed \(513\) times. No assertion of unrestricted reflection in PA enters this calculation.

## Proposition 89.1 and its application

The terminal symmetric predicate is bounded. A membership table has \(2^{n(n+1)/2}\) positions and its partial sum needs one more bit than the word length. The mask is existential, nonempty and common to both words. A rank-one antecedent \(\forall n\,\neg P(u,n)\) supplies a counterexample at every positive size when \(u>0\). The dummy case \(u=0\) has witness \(1\).

The two numerical restarts matter. For the sampler, the same random corrected sample handles a whole rectangle. Internal collisions and shared indices in two independent index tuples have probability at most \(K^2/p\) each. Centering at the conditional means gives a sampling bound before taking minima of distances. The rational inequalities use strict slack. Failure produces one sequence of finite laws, with the four alternating bit operations and both applications of persistence on those data. For the edit theorem a record includes *all* words of each retained list. Failure of all mesh rules on a single distribution is a finite conjunction of weak linear inequalities. Equal word totals permit matching copies separately for each list after clearing denominators. Success gives a rule after fixing the distribution. On a large array the distribution includes the random sublist, so the size selected is common to that mixture. Only the rational searches and their numerical implications recur later.

The edit proof has the largest budget. The four possible successive random parameters are the reserve, the marked observations, the trial rows and the opposing profiles. The remaining pair entries have finite conditional laws. A repeated projection test uses products of one kernel and powers of one miss probability. To infer many distinct projected rows, first make enough independent row trials, then use enough columns to detect the finitely many distinctions with the required probability. A high-character excess of distinct rows is tested before imposing selection. The correction maps are all tried on the same augmented law before choosing the map realized by an edit. The two-list calculation deletes the other finite list in empirical tests and uses positive cylinder conditioning only at each fixed size. These restrictions avoid an extra sequence of conditional kernels.

The later separation argument uses the same rounded exterior on the original and approximating waves. The auxiliary projection limits in (B1) use decreasing squared norms. In (B6) the balance accuracy is selected after the window, and the capped marginal permits passage from the tuple limits at fixed size. The marked recursion uses proper subgroups on a finite input. In (W10) a single schedule \(F\) is iterated on integers. The Gaussian comparisons ask for one finite list of moments at the chosen precision. These checks explain the uses of simultaneous operations in the following rank totals.

| Numerical implication | Groups of eight | Random interpretations | Including the assertion reserve |
| --- | ---: | ---: | ---: |
| Sampler | 18 | 0 | 240 |
| Edit rule | 30 | 4 | 464 |
| Binary system and alternatives | 30 | 1 | 368 |

The largest entry is \(30\cdot8+4\cdot32+96=464\). With the deterministic reserve \(32\) this gives \(496\le512\). The maximum is appropriate because the first two conclusions are numerical searches with independent proofs. A proof importing either limiting law itself as new data would require a fresh count. The event interpretation applies to fixed formulas and uses number induction on inclusions for constant numerical arguments. It supplies no satisfaction predicate for arbitrary formulas in the construction.

Finally apply the validity calculation at \(u=2p\), \(p=\lceil1/\delta\rceil\), with input bound \(2p+h\), \(h=M\lceil K_0/M\rceil\). The proof gives \(n<a_2\), a stronger assertion than the terminal bound \(n\le N_0\) by itself. Thus \(L=hn<a_2^2\) and \(L(4p^2 2^{L^2}+1)<a_4\le N_0\). For each prescribed logical word the disjoint lists have independent normalized indicators of second moment at most \(2^{L^2}\). Their average loses less than \(1/(2p)\) by Cauchy–Schwarz. The exterior distribution does not depend on that word. Averaging fixes one list and one exterior on which \(P(2p,n)\) applies. Replacing logical sites by the corresponding whole parts changes precisely the required principal square. The successive-square argument pays for all \(2^{v_i}\) possible subsets before fixing the exterior incident to the reserved sites. The prescribed-triple argument uses lists with prescription probability \(1/Q\) even when some components agree. The lower bound of two on the side distinguishes triples differing only in a pair entry.

## Assessment of the revision to §§88.2 and 89

The revised source with SHA-256 `a21308d03ee471b4d20bcb90d7b6a56f4c99723b9fdc50b8d240a32a3804ca83` includes the fixed-description hypothesis in Lemma 88.1, the prefix checks in its proof and the inventory immediately after Proposition 89.1. These resolve the specific objection above. Each \(D_i\) now verifies the actual path to each prescribed row, including earlier operands. A succession of unconstrained bit appends cannot identify the witness in the example \(Q\). Projection by the given pairing is unique, the closed term has height \(5H+20<2^{23}\), and the compilation checks are bounded on the stored work. The step to the next record concerns syntax. Execution still needs the separate guarded trace implication. The discharge uses exactly the whole-interval extension from §87.

The inventory uses six groups with four stages each, sharing earlier definitions. Even allowing 32 stages in total gives \(2^{24}\sum_{i=0}^{32}2^{16i}<2^{537}\) rows. This is adequate for the displayed constructions when the case dispatch and operand assembly are shared routines. The reference in §88.2 to an arbitrary finite Boolean expression must be read under the new hypothesis. A fixed expression counts toward the description bound, while an input expression uses a numerical loop. The calculation does not supply a compiler or prove a size bound for unspecified low-level programs.

The remainder of §89 from the terminal formula to its conclusion is unchanged. The revision adds no unbounded test to the rank count, so the paper estimate \(496\le512\) and the appeal to arity \(514\) survive this check. The check does not independently certify every analytic estimate in the binary appendix.
