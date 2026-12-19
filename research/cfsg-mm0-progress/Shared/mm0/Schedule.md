# A checked reduction to ten mathematical premises

The final theorem `conditionalRoot` in [schedule.mm0](schedule.mm0) and [schedule.mmb](schedule.mmb) proves an inference with **nineteen explicit premises**. Nine check syntax and ten require mathematical proofs. Its conclusion, with the long expressions abbreviated, is
$$
\forall n,b,c\quad \mathrm{In}(n,b,c)\to
   \exists z\,(\mathrm{Out}_0(n,b,c,z)\lor P(n,b,c,z)).
$$

The input and tag-0 disjunct are expanded in arithmetic. $P$ is a formula parameter for the rest of the catalogue, including any required traces. Its intended expansion has yet to be implemented. The theorem is conditional on the interpretations and proofs below. This is **not a closed proof of classification**.

## What changed from the first assembly

The earlier [assembly](Assembly.md) proved the common-bound induction. It retained a generic current-slot hypothesis. [slots.py](slots.py) derives the corresponding implication for a concrete arithmetic archive and folds the two answer paths under one existential. [bridges.py](bridges.py) links the eight routes to that schedule, ultimately removing the archive from the conclusion.

The archive consists of a length $L$, an integer $B$ and a positive stride $D$. The entry at $j<L$ reads three numbers from offsets $j,L+j,2L+j$ of the same remainder array. They are respectively the order $n$, the input table and rank code $b$, and its own stride $c$. A read at position $k$ of the archive tests
$$
 x<1+(k+1)D,\qquad
 \exists q\le B\quad B=q(1+(k+1)D)+x.
$$
Each field is also bounded by $B$. The predicate $V(B,D,L)$ says the archive is valid. It is a **bounded formula parameter**. In a future concrete version it can check finite evidence about the sections and their ordering. Auxiliary evidence can occupy unused archive cells. Validity is essential. An arbitrary array of passing inputs may omit a needed proper section.

Write $D_j(n,b,c)$ for $V$, positive stride, $j<L$, the three reads and $\mathrm{In}(n,b,c)$. In the following display $X=(n,b,c)$, $X\le B$ bounds each field and $R=\mathrm{Out}_0\lor P$. The actual slot and induction formulas are
$$
\begin{aligned}
 Q(j,w)={}&(\exists X\le B\,D_j(X))\to
      \exists X\le B\,(D_j(X)\land\exists z<w\,R(X,z)),\\
 F(i)={}&\exists d\,\forall j<i\,\exists w<d\,Q(j,w).
\end{aligned}
$$
The two triples in $Q$ must agree by remainder uniqueness. Inactive slots accept $w=0$. If $D_j$ holds for a triple and the one-group argument supplies $z$, use $w=z+1$. Thus $F(j)\to\exists w\,Q(j,w)$ follows from the one-group implication. The theorem `boundedPrefixes` now yields $F(i)$ at every $i$. The eigenvariables for the fields are chosen only after a passing entry exists. This avoids applying induction to the unbounded universal closure of the group theorem.

## Exact premises

The premise numbers below are one-based in the text specification. All the §6 group letters have the meanings in [the branch table](Assembly.md). In particular $K$ means coverage by the same catalogue of nonabelian simple sections with **proper top subgroup**.

| Positions | Obligation |
|---|---|
| 1–2 | Boundedness of $P$ in the stored variables and boundedness of $V$. |
| 3–6 | Four checked renamings for the three fields and the answer in $P$. |
| 7 | $F(j)$ and a passing selected entry imply $K$ for that entry. |
| 8–15 | B1 through B8, in order, on the narrower domains in the branch table. The common consequence in the recognition rows is $\exists z\,R(X,z)$. |
| 16–18 | Three checked renamings for the parameters of $V$. |
| 19 | Given $\mathrm{In}(n,b,c)$, there exist $B,D,L,j$ selecting that **same** triple in a valid archive. |

These premises are part of the theorem declaration. They are never added to the primitive axiom list. The numeric and formula dependencies of each parameter are recorded explicitly. The last proof takes a witness of premise 19, invokes `classifiedArchive` at the selected entry, discharges the four existential witnesses and closes the three input variables.

For the intended application to §6, construct a sorted list of all simple sections of the input, append or preserve its original triple at the top, and include the quotient maps. A quotient of a proper subgroup of any entry pulls back to a section of the input of at most half that entry's order. Thus a valid list supplies the intended earlier slot. Premise 7 still needs formal transport and the semantic link to the catalogue. Premise 19 still needs formal enumeration, ranking, coding and a concrete validity check. [The executable examples](../Sections.md) exercise this argument in small groups.

## Proof and audit

There are 97 theorems and the same [67 primitive rules](Foundation.md). The whole [earlier specification](assembly.mm0) is a byte prefix. The root proof actually depends on 90 prior theorems and 66 primitive rules. Its longest path has 25 edges. It uses `boundedPrefixes` directly through `codedEntries`, so it does not depend on the more schematic `classifiedSlots` result.

[inventory.json](inventory.json) lists the source function, typed binder dependencies, statement and proof byte intervals, hashes, immediate dependencies and depth for every declaration. Offsets are zero-based and upper bounds exclusive. Each key commits to the primitive prefix, identifier, statement, proof block and ordered keys of its immediate inputs. [inventory.py](inventory.py) reads actual rule applications from the emitted binary, checks that every reference goes backward and compares them with the generator's proof trees. This graph inspection complements the two MM0 verifiers.

[schedule_boundary.py](schedule_boundary.py) parses the final statement independently of the proof builder. It checks every antecedent, the common consequent, the original guard and the arithmetic reads. It also compares archive selection on 80 small cases and tests all 256 assignments of the eight remaining Boolean conditions with an active nonabelian slot, earlier records available and no accepted answer.

~~~sh
python -B replay_schedule.py
python -B replay_schedule.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~

The [recorded replay](replay_schedule.txt) includes all file hashes and the checks on 109 adverse inputs. The C verifier rejected removal of any one of the 97 theorem proofs and the twelve additional edits to the statement. See [the build notes](README.md) for the checker versions. All hashes are for the exact byte sequences, including LF line endings in the generated ASCII files.
