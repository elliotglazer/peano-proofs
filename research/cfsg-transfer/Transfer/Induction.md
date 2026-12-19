# Induction, dependent choice and search in the classification proof

We work in first-order $I\Sigma_1$. A theorem below concerning proofs is a rule for **each fixed family of formulas and deductions**. Its premises are ordinary arithmetic proofs for the stated input variables. None of the rules reasons internally about the soundness of an arbitrary deduction. Throughout, a finite list may have nonstandard length in a model of arithmetic.

The main change from induction on the sections of a fixed table is in I3. A changing state may carry labels, fields, words or auxiliary answers of unbounded size. It suffices in one useful case to bound the number of **inequivalent** states and prove how to reach representatives. I4 covers dependent calls even without such a list. Its second theorem permits an input-dependent number of existential questions with answers used on both branches, including unbounded affirmative witnesses. I6 gives a finite criterion for a presentation to have a table of order at most $N$. I7 treats a tower of reductions of variable depth. I8 checks the additional induction data for strong embedding. I9 treats a gallery argument where two joining edges have to be added during descent.

| Rule | Evidence needed | What is allowed to grow |
|---|---|---|
| I1–I2 | Fixed finite tests, or positive certificates and a proof of extension at each valid prefix | All stored entries, even along a dependent sequence |
| I3 | A finite family covering the cases up to transport, or a certified covering tree obtained in advance | The codes of the groups, their witnesses and answers |
| I4a | A bound on the total number of calls, possibly proved by a decreasing budget | Child inputs selected from earlier replies, and the replies themselves |
| I4b | A root bound on individual questions, grades or heights and progress at every truthful prefix | The data in each new question, the witnesses for affirmative replies, and the amount of intervening certified work |
| I5 | A finite search space, a positive existence proof, or an explicit finite collection of existential questions | The size of the first successful witness or of the common stage for that collection |
| I6–I7 | A short-word collision bound or a tower of verified coset reductions | Derivation lengths, reduced intermediate words and the depth supplied in the input |
| I8–I9 | The indicated local group and incidence hypotheses | The number of recognition requests or the length of an individual walk |

## I1. Tables and tests

Use [v2 §2, A trace convention](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/02-arithmetic.tex). Its coding lemma gives bounded reads and appending a row, and gives a bounded verification formula for each fixed primitive recursive computation with a supplied trace. Existential induction on the number of rows gives existence of a trace for each primitive recursion. Bounded induction comparing supplied traces gives agreement of outputs. A negative Boolean test is certified by a trace returning zero. Every test below can thus be used with its actual trace, without assuming that an arbitrary primitive recursive function is a term of the language of arithmetic.

A state is a finite tuple of numerical records. It may include a table on $[m]=\{0,\ldots,m-1\}$, subgroup masks, flags of subgroups, operations on cosets and inclusions or quotient maps. Test group laws and maps on all entries. When an asserted quotient is given by a surjection, verify its kernel too. For a change of representatives the induced map $gN\mapsto f(g)f(N)$ under a group isomorphism $f$ is well defined, bijective by its inverse and preserves multiplication. For a section of a section, preimages under $U\to U/V$ give $V\le D\triangleleft L\le U$ and the smaller table is identified with $L/D$. Embedded data must be carried along the identification. The indices $[U:L]$ and $[L:D]$ refer to different ambient groups.

Given an ordered finite domain and finite fibers, dependent sums are concatenations with a tag for the domain entry. To list dependent functions, extend each existing prefix once by every valid next entry. Induction on prefix length proves that this gives all valid rows, including the empty function on the empty domain. Empty required fibers give no rows. Equality on a quotient of these descriptions requires a proof of independence of representatives for each operation. The [finite reasoning note, FR1](../FT/finite-reasoning/README.md) gives further details for actions and subtypes. Fixed finite Boolean operations and bounded scans of these lists are single primitive recursive tests.

## I2. Rows of witnesses and the finite truth table

Call a property positive here if it has the form $\exists z\,R(s,z)$ with a fixed primitive recursive test $R$. This includes finite tuples of witnesses, verification traces and a choice of branch in a finite disjunction.

**Dependent choice for a prescribed number of steps.** Suppose a legal initial row exists, with a positive invariant on prefixes. Whenever $i<m$ and the prefix through $i$ steps with its evidence is supplied, prove the existence of a legal extension by one step and evidence of the invariant for the new prefix. Then a full row exists. The induction predicate asserts existence of the row through $\min(i,m)$ steps and its evidence. If all earlier steps must pass their own tests, include the old evidence and append one new entry. Positivity follows by verifying the supplied row and its traces. No bound on a possible entry is needed. The new entry may depend on the entire preceding row. If an object required later has several witnesses, the extension argument must apply to every admitted prefix, or one must carry a stronger invariant.

In particular, for a supplied list $s_0,\ldots,s_{m-1}$, the premise $\forall i<m\,\exists y\,R(s_i,y)$ gives a single row of simultaneous answers. This converts a finite conjunction of positive properties into one positive property. A finite disjunction uses an index and one witness. These assertions also hold over dependent finite lists when the list at issue has already been obtained or is included with its defining evidence.

**Two-sided use of a finite list of positive questions.** By [v2 §2, Three uses of induction](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/02-arithmetic.tex) every inhabited positive predicate has a least index. Otherwise, starting with an index $a$, existential induction supplies a witness at some index $j$ with $j+i\le a$ through $i=a+1$, a contradiction. Thus a bounded score with positive evidence of attainment has a maximum by minimizing the deficit from its bound.

Apply this to the number of distinct indices $i<m$ for which a row of witnesses for $R(s_i,y_i)$ is supplied. A row of maximum size marks exactly the true entries, since a missing true index would extend it. Its mask and the positive witnesses on marked indices can now be used as parameters. In particular, if
$$
        \forall i<m\quad\bigl(
        (\exists z\,A(i,z))\ \Longrightarrow\ (\exists y\,R(i,y))\bigr)
$$
with positive questions on both sides, first obtain the mask for the antecedents and then obtain a row of answers on it. This proves simultaneous choice on a finite domain with an unbounded existential membership test. The exactness of a mask includes a universal assertion about the unmarked indices. One does not assert that exactness has a positive test. Obtain the mask **outside** any induction that needs its negative entries.

The same method works for fixed Boolean combinations of positive predicates on an already covered list. Tabulate their finitely many instances and perform the Boolean operations on the resulting masks. This is useful for hypotheses such as the failure of an existential recognition assertion. A new list of questions depending on negative answers from the previous stage cannot automatically be treated by an input-dependent number of repetitions of this argument.

## I3. Induction with changing ambient objects

### I3a. Finite representatives

Fix a root. Let $\mathcal S$ denote the states at which the local argument will be required. It may contain extra cases. Let $E$ be an equivalence of these states and $P(s)$ the assertion to be proved. The following conditions suffice.

1. There is a supplied or proved finite list $s_0,\ldots,s_{h-1}$ in $\mathcal S$ meeting every $E$-class. Repetitions are allowed. A natural rank on states is constant on classes and is supplied on the list.
2. The truth of $P(s)$ transports in both directions along $E$. On the list one can form a correct truth mask for $P$. In particular I2 suffices for an existential output, its negation, or a fixed Boolean combination as there.
3. For each $s\in\mathcal S$, prove $P(s)$ assuming $P(t)$ for all required $t\in\mathcal S$ of strictly smaller rank. This is a mathematical implication, proved uniformly. It need not be the description of a search.

Then $P$ holds for every state of the family. Indeed freeze the mask in condition 2. If any entry fails, take a failing entry of least rank by finite comparison. Every required state has a representative of smaller rank and hence satisfies $P$ by transport. Condition 3 contradicts the failure. If witnesses are needed at all list positions, apply I2 to the proved positive conclusions. To return a witness on a new labeling one must supply the corresponding transport, including its effect on subgroup markers and any accompanying maps.

For a finite number of different assertions tag the state by the assertion. For a lexicographic tuple of ranks, even of a supplied common length, compare the finitely many tuples on the representative list. A least failing tuple exists by a finite scan using transitivity. There is no induction on the full class of tuples. Another version gives a finite directed graph of possible dependencies with a proof that it has no directed cycle. The longest path from a vertex has fewer than $h$ edges, since repetition gives a cycle. The maximum over paths of length below $h$ gives the required rank. For this version the graph or a finite acyclic overestimate must actually be supplied or justified.

The local implication may use a new group selected *after* a previous answer and may request it with an arbitrarily large code. It is enough to show that the new request is covered and the assertion is invariant. A numeric bound on $|G|$ covers an abstract group with fresh labels, using $\sum_{j\le |G|,\ j\ge1} j^{j^2}$ possible multiplication tables. It does not by itself cover an arbitrary extra integer, word, field or marking on the group.

### I3b. Two ways of obtaining representatives without bounds on their codes

**Positive evidence of distinction.** This case uses [General, Lemma 2](General.md). Suppose membership of $\mathcal S$ and inequivalence of two members have positive presentations. Suppose every list of pairwise inequivalent members has length at most $N$. The assertion that a length $b$ list of such members exists is positive by I2, including all pairwise evidence. The empty list qualifies. Maximize $b\le N$ by I2. Every member must be equivalent to an entry, since otherwise one could append the new member with the required evidence. This gives condition 1 of I3a once ranks are supplied. For example finite group tables with long auxiliary existence certificates can be compared by looking for isomorphisms of the marked finite structure after discarding the auxiliary proofs, provided the answer can be transported without them.

**Positive evidence of equivalence.** A different argument applies to generated objects when inequivalence is unavailable. The following precise version does not require a decision procedure for equality.

* There is a finite root list and a positive relation of allowed steps between admitted states. Admission evidence is carried with the state. Every state under consideration is reached from a root by such a finite history or is equivalent to one so reached.
* $E$ is an equivalence with positive evidence. Equivalent states simulate one step of one another. For $s E s'$ and $s\to t$ there is $s'\to t'$ with $t E t'$. In addition, at any reached state one can produce a finite list of actual successors covering all its successors up to $E$. Production uses positive evidence with a uniform proof that every accepted list covers. All these existence assertions include the new admission evidence.
* Every history of $N$ steps has two equivalent vertices, for a supplied $N\ge1$. A bound of $N$ on the number of classes implies this condition.

Then a finite cover exists. For any requested state $t$, minimize the length of a history ending at a state equivalent to $t$. This is positive by the history record and the evidence of $E$. If the length is at least $N$, use the repetition on its first $N$ steps. Delete the segment between the equal classes. Starting at the earlier occurrence simulate the original suffix one step at a time by I2, maintaining equivalence of the old and new endpoints with its evidence. The result contradicts minimality. Hence length below $N$ suffices.

Now expand the root list through $N-1$ levels, using the finite covers and I2 at each level. These constructions give one positive history of levels by recording the successor lists and their evidence. Every actual history of length below $N$ has an equivalent endpoint on its level by one-step simulation and coverage. For a positive induction predicate here one can follow the given history, storing the matched vertices and evidence of equivalence. This proves exhaustiveness of the combined list. The presence of extra states outside the reached part causes no problem if they were only requested up to equivalence. If the root list is empty the family must be empty.

For I3a the steps used to **generate representatives** can differ completely from the calls used to prove $P$. For example forward multiplication by a letter may generate the finite family while a proof at one state calls another state of smaller subgroup order. In I6 the same construction produces a finite quotient before any induction on its subgroups. Merely saying that a semidecidable equivalence has finitely many classes does not justify maximizing a list of pairwise inequivalent objects by the first argument.

### I3c. Preassigned children and direct counterdescent

If only the root conclusion is needed, it suffices to produce a finite list of lower-rank children at every admitted state **before** their answers, with positive evidence of all admissions and any local list conditions. A uniform implication from answers on that list to the parent answer must hold for every admitted list. Expand the tree level by level through the root rank $d$. Use I2 on the frontier for the next lists, storing parent indices and checks of all strict drops. Vertices at depth $d$ have rank zero and must have empty lists. Obtain these lists too, including their evidence. Now use a second existential induction on the number of levels answered from the bottom, appending answers and traces at each vertex by I2. This proves the rule for positive outputs even when no bound on the width of the tree is known. A child selected from prior replies is permitted when a preassigned list already supplies the relevant answers up to proved transport.

For a universal assertion with positive **failure** evidence, an even simpler rule suffices. Prove that a witnessed failure yields another witnessed failure of smaller natural rank. From a failure of rank $d$, existential induction for a failure of rank at most $d-i$ in the form $r+i\le d$, through $i=d+1$, gives a contradiction. No preassigned list is needed. Failure of a positive existence theorem cannot automatically be used as this evidence.

## I4. Adaptive dependent recursion

### I4a. Positive histories and a call budget

A local step at a state with the previous replies may return a checked answer or request another child, retaining the continuation data. Assume existence of a legal step is proved from the positive invariant on each open history. The parent acts again only when that child has returned a checked reply. All history tests, including resumption, must be finite checks with the traces or positive certificates supplied. Unbounded auxiliary choices at a local step are allowed by I2. Its proof of progress must be independent of the totality being proved.

**A budget proof.** Give the root a positive integer budget $B$. Each opened vertex $s$ has a budget $b_s\ge1$. For every prefix of requests by that vertex, require
$$
                          1+\sum_{t\text{ requested by }s} b_t\le b_s .
$$
Count completed children too. Summing these inequalities over the vertices created in a finite history gives at most $B$ vertices, by cancelling each nonroot budget once. There are at most $B-1$ requests after the root and at most $B$ returns. Apply I2 to histories of length $\min(i,2B)$ with padding permitted only after the root has returned. At the last step the root must have returned. Thus a verified answer exists. The budget may be chosen differently on different histories. The bound at the root must be available before extending the history.

For depth at most $d$ and a common bound $b$ on direct children at all vertices, the budget with $j$ levels below a vertex is $1+b+\cdots+b^j$. In particular one recursive request per level allows arbitrary changes in the size of the input to that request. If branching depends on a size parameter $m$, a monotone bound $f$ on every child's parameter as a function of its parent's parameter gives a sequence of bounds by $d$ iterations. A monotone branching bound on those parameters then gives budgets from the bottom upwards. Such bounds must hold for every allowed reply. Any other independently proved bound on the total number of transitions works by the same history induction.

**Limit of a depth argument.** The hypotheses cannot be replaced by a depth bound and a finite list length known only at each new input. For $f_0(n)=n+1$, take $f_{i+1}(n)$ to be $n+1$ successive applications of $f_i$ to $n$. Each request decreases the first index, and at its own input the number of direct requests is fixed. The next argument depends on the last output. A general rule here would establish the totality of a diagonal dominating every primitive recursive function. The [finite reasoning note, FR5](../FT/finite-reasoning/README.md) gives the domination proof and the precise use of Parsons' theorem. This last obstruction is an external diagnostic. The positive rules I1–I4 require no conservation theorem.

### I4b. A bounded number of dependent existential questions

Here the answers can be used on **both** branches of a question, including when no witness exists. The questions themselves need not have been identified at the start. There can be an input-dependent number of rounds. A bound on their total number is needed for this rule. A bound on the sizes of their parameters, witnesses or intermediate states is unnecessary.

**Theorem.** Fix arbitrary input data and obtain a number $B$ before the first question. A question with parameter $a$ has the form
$$
                           Q(a)\ \equiv\ \exists w\,R(a,w),
$$
where $R$ is a fixed primitive recursive test with all additional parameters included in $a$. One may combine a fixed finite family of tests by tags. A provisional history of length $k\le B$ contains $k$ questions with replies and all data used before asking each question. The empty history is permitted. The following requirements suffice.

1. The test that a supplied history is provisional is positive. One way to do this is to check every row on its preceding prefix, with supplied witnesses for the legal choice of the next question and the intervening work. An affirmative reply includes a witness passing $R(a,w)$. A negative reply needs no witness. **Stop each row at the reply**, before performing any work that depends on its value.
2. Prefixes are provisional. In particular a negative reply at any row can be replaced by an affirmative reply carrying a witness, when one exists, if the later rows are discarded. The data before this reply remain valid. It suffices that some such replacement exists. This prevents a later compatibility test from silently making a true affirmative unavailable.
3. Call a provisional history truthful if every negative reply is correct. For **every truthful provisional history**, prove that one can finish with the required conclusion, or that $k<B$ and one can extend it to a longer provisional history retaining its previous replies. The extension can simply supply the next question with a provisional negative. Thus no decision procedure for the next question is required. At $k=B$ a truthful history must give the conclusion. The proof of this progress condition is a separate mathematical obligation.

Then the required conclusion follows in $I\Sigma_1$ using only truthful replies. In particular a finished run and its positive output witnesses exist when these are included in the finishing conclusion. If a specific termination event is required, include evidence of that event in the finish clause.

**Proof.** For a provisional history use digits $d_j=2$ for an affirmative, $d_j=1$ for a negative and $d_j=0$ for unused positions. Form
$$
                 \operatorname{score}(H)=\sum_{j=0}^{B-1}d_j3^{B-1-j}.
$$
An attained score has a positive definition by supplying the history, verification data and numerical traces. It lies below $3^B$, so I2 gives a maximizing history. This maximization is over **all provisional prefixes**, allowing arbitrary unbounded data at each position.

If a negative in position $j$ is incorrect, a witness for $Q(a_j)$ exists. Cut off the suffix and replace that reply by an affirmative with evidence. The score increases by at least
$$
                    3^{B-1-j}-\sum_{e<B-1-j}2\cdot3^e=1 .
$$
This is impossible. Thus the maximizing history is truthful. An extension preserving previous replies would also increase the score, since it replaces padding by a nonzero digit. Condition 3 now gives the conclusion. This proof includes $B=0$. There is no induction on the correctness of provisional negative answers, and the proof does not require that a prefix with a false negative can be continued.

The assumption of progress for every truthful prefix allows several choices of a legal question or witness. These choices may produce completely different later questions. The maximization is unaffected because the replacement at the first changed digit discards all subsequent rows. If a conclusion needs agreement under change of choices, prove that agreement separately or carry the needed positive compatibility information at each step. No uniqueness of replies or uniform computable upper bound for their codes occurs in the proof.

**Independent inputs and dependent child calls.** Given a finite list of roots with independent initial evidence and budgets $B_i$, take the sum of the budgets and process the roots in order. The choices at later roots may read the earlier affirmative witnesses. The bound must continue to hold with those choices. A completed root and the passage to the next can be stored in the work before the next question or at final return. For example a parent may request, on a group or action selected using several earlier replies,
$$
         \exists t,u,f\quad \operatorname{Child}(H,t)
               \ \land\ \operatorname{Admit}(t,u)
               \ \land\ \operatorname{Compatible}(H,t,u,f).
$$
Here $H$ is the previous history and the three checks are positive. An affirmative supplies the actual child, its admission and the comparison map. A negative allows the alternative justified by nonexistence of **such a triple**. If a child itself needs more questions, include them in the same history in the order asked. The call budget of I4 bounds their total if each opened vertex asks at most a specified number of questions and a bound on the vertices is proved. Ordinary returns and positive calculations between questions may be grouped into a witnessed finite block provided the existence of the next block or the finish is proved from the truthful prefix. A single unproved recursive call cannot be hidden in this block.

For a list of independent roots the assertion that all are processed is justified, for example, by storing finished positive outputs and the current root position. When a block must skip any number of roots requiring no further question, its existence needs the same prefix-extension argument as in I2. If that step has additional negative tests, count them among the questions. A new budget chosen after the first affirmative may be arbitrarily large. It can be used only when the combined bound has been proved in advance, or by a separately justified subsequent application of the theorem.

**Finite higher-order choices.** A question may request a subset of a newly given group, a function between its subgroups, a family of such functions on a flag, or a compatible family of maps over an extension field yet to be chosen. Supply the carrier, masks, function rows and all positive evidence as one $w$. All equations on the finite carrier, including universal and negative assertions with finite truth tests there, are allowed. For example one can ask for a subgroup, an action on a finite space of unspecified dimension and a function assigning an invariant subspace to every member of a supplied finite family, with the dimension and incidence equations checked on the witness. This uses the finite descriptions of [General §§3–4](General.md). It gives no quantifier over all subsets of the natural numbers. Questions about whether an **unbounded** search has failed cannot be placed arbitrarily inside $R$.

**A graded version.** Instead of yes and no, at position $j$ allow a reply with positive evidence and a score $0\le s_j\le c_j$, where the list of bounds for $j<B$ is available in advance. Call the reply truthful if no possible reply to the same question on the same prefix has higher score. Assume replacement by any better attainable score is allowed up to truncation, and require the same progress on every truthful prefix. Maximize the mixed-radix number with digits $s_j+1$ and padding zero, using radix $c_j+2$ at position $j$, earlier positions more significant. The product of the radices bounds the score and an earlier strict improvement dominates the entire lost suffix. Thus the theorem holds with local optimality in place of truth. All digits and products have fixed primitive recursive calculations.

This includes an input-dependent sequence of bounded optimizations. For a set of indices presented only after the earlier replies, a provisional answer can consist of distinct indices having positive witnesses. Score it by the number of indices. If a prior bound $c_j$ on that number is proved, a truthful answer lists exactly the positive indices. The full index set may be far larger than $c_j$, and its size need not be known in advance. The missing-entry argument requires that appending any other positive index preserves admissibility. In a problem with additional compatibility constraints one obtains only a family of maximum score unless that extension property is proved.

**Application to the presentation obstruction in I6.** Let the number of positive generators be $k$. There is an alternative proof using at most $kN$ adaptive existential questions that gives the following disjunction. Either a three-list table of size at most $N$ exists, or a list of $N+1$ pairwise inequivalent words exists. The latter statement includes negative information.

Start with the empty word as label zero, and process all positive-generator extensions of each discovered word in order of discovery. At the next extension $u_i a$, ask whether there is a prior label $j$ and a path $u_i a\sim u_j$. On an affirmative record the path and the directed edge with target $j$. On a negative append $u_i a$ as a new label, with its one-word edge path. Stop at $N+1$ labels or when every discovered label has been processed. Only the first $N$ labels are ever processed, proving the asserted bound on all truthful runs. The extension after a reply can be stored with the next question or the finish. Its new word, order of processing and edge bookkeeping depend only on the supplied replies and are finite checks. Truthful negatives guarantee pairwise inequivalence of the list, since a new word was compared to **all** earlier ones.

If the list closes, every positive letter induces an injection on labels by cancellation and inequivalence, hence a permutation. From $u_i a\sim u_j$ the inverse edge has path $u_j a^{-1}\sim u_i$ by reversing, adding a suffix and cancelling. Thus all signed transitions are present. The table construction from (6.1) applies. If the list instead reaches $N+1$, every label has length at most $N$ because appending a new label increases the maximum length by at most one. The sharper radius of I6 follows from a separate ball-growth argument. In particular a proved congruence bound rules out the second alternative. The number of questions here does not measure the length of their answers or provide a decision procedure for path existence.

**Orders of bounded height.** There need not be any numerical bound on the values being compared. Suppose a provisional reply is an object with positive evidence, strictly improvable by a relation with positive evidence. Assume every chain of strict improvements at position $j$ has at most $c_j$ steps. As extra positive evidence attach a chain ending at the proposed reply, using its length as the local score. A singleton chain has score zero. If the final object of a truthful row admitted a strict improvement, appending it would increase the score. Hence the reply is maximal for the original order. For example, choices of subgroups carrying presentation or module witnesses may be ordered by strict inclusion, comparing the images in a marked finite table. The number of strict inclusions is at most the table size, even if the auxiliary records for each image have no prior bound. One can allow a dummy bottom reply when emptiness is possible, increasing the height bound by one. A greatest object still requires a mathematical argument. This also shows how to require local maximality without including a universal test on each provisional row.

**Why a bound on rounds alone fails for arbitrary batches.** The following diagnosis uses the same hierarchy and external conservation result as [FR5](../FT/finite-reasoning/README.md). A proposed variant might allow $B$ rounds, with the number of independent existential questions **within each round** finite but bounded only by the actual previous replies. Equivalently for the example below, allow one optimization per round with a bound known only at its current input. Neither unrestricted variant is valid.

A trace of $f_0(s)=s+1$ is immediate. A trace for $f_{i+1}(s)$ requires $s+1$ successive traces at level $i$, with the first input $s$ and each new input the preceding output. The finite trace test is primitive recursive. Suppose the initial call $(r,n)$ has no trace. At a current call $(i+1,s)$ ask the independent existential questions
$$
   Q_j:\quad\text{there is a legal prefix of }j\text{ of those successive traces},
             \qquad 0\le j\le s+1 .
$$
An affirmative contains the entire prefix. Equivalently ask for a witnessed prefix maximizing $j\le s+1$. A provisional choice always exists, since $j=0$ is legal. A truthful batch gives a largest successful $j$ with its witness. If $j=s+1$ it supplies the forbidden trace. Otherwise let $x$ be the last output in the prefix, taking $x=s$ for the empty prefix. The single next call $(i,x)$ has **no trace**, since any such trace would extend that very prefix and contradict maximality.

This verifies progress from every truthful prefix under the initial failure assumption. At a noninitial call, failure already follows from the last truthful batch. At level zero it contradicts the explicit successor trace. The number of batches is at most $r$, and each batch size is fixed before any answer to that batch. All questions have one fixed test with parameters. Thus either unrestricted variant would refute failure for every $r,n$ and prove totality on the diagonal. FR5 shows why $I\Sigma_1$ cannot do this. The distinction is between a bound at the root for individual questions or grades, as above, and merely local finite bounds on whole batches. This is a limit on the proposed general rule. A particular computation may have additional invariants proving its own termination.

## I5. Search and minimization

The following distinctions apply equally to subgroup choices and to less obviously finite choices.

* A finite description with a tested order gives a first, smallest or largest passing entry once nonemptiness is proved. For a partial order, repeated strict improvement takes fewer steps than the number of entries. A maximum requires proof that it dominates every competitor.
* For an unbounded successful search with a fixed primitive recursive test, a proof of existence of a witness gives a least success by I2. The least witness may be found by searching up to any given witness, including its traces if the test itself is presented by witnesses. The least *index* of a positive predicate exists by I2 even if no upper bound on the evidence at smaller indices has been given. Testing that an index is least then includes negative information.
* A known bounded score attained with positive evidence admits a maximum even if the data attaining it are unbounded. For an unbounded score use a separate bound or another argument. A fixed list of questions with both signs in later use can be answered by the finite mask of I2. One must justify how the whole list was obtained.
* If finite candidate generation is intended to give an exhaustive test for structures over arbitrary carriers, prove the parameter bounds and the transport in both directions. For example a scan of homomorphisms from a defining presentation supplies maps to the tested group. Equality with the group of that presentation needs a further argument. The following application supplies one.

## I6. A sharp short-word test for a finite presentation

We prove a criterion for the [three lists of v2 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/03-target.tex) for a **variable** finite presentation. The certificate uses the original relators, even if additional deduced identities are used in the argument. The prior dictionary argument in that section stores a passing table if one exists. Here the issue is how to get such a table from a bound on a congruence.

Write $\mathcal A$ for the signed letters, with $2j,2j+1$ the two signs of generator $j$. A move inserts or deletes a signed inverse pair, a listed relator or its inverse in any context. Write $u\sim v$ if there is a finite path of moves, allowing an unchanged one-word path. Reversal of a path, concatenation, inversion and placement in a context are operations on finite lists. In particular this is a positive equivalence, compatible with products and inverse. Both left and right cancellation follow by adding inverse contexts and deleting pairs.

**Theorem.** Let $N\ge1$ and $r=\lceil N/2\rceil$. The following assertions are equivalent in $I\Sigma_1$.

1. Every list of $N+1$ words of length at most $r$ contains two entries in distinct positions joined by a path.
2. There exists a group table of order at most $N$ with a successful three-list certificate for this presentation.
3. Every list of $N+1$ words of arbitrary lengths contains two entries in distinct positions joined by a path.

The radius in 1 is best possible, including when the data already specify a generating assignment satisfying the relators in a group of order $N$. The length bound concerns the words in the question. It puts no restriction on intermediate words or path lengths.

**Proof of $1\Rightarrow2$.** List all words of lengths at most $r+1$. By I2 obtain the exact mask for $\sim$ on pairs in this finite list, with positive paths where applicable. For $0\le i\le r+1$ let $B_i$ be the classes represented by words of length at most $i$. Use least representatives in length order, with the empty word first. Throughout the proof these symbols mean finite lists of representatives with equality by this mask. Intermediate steps of an equivalence proof can be outside the list. The hypothesis says $|B_r|\le N$, by choosing $N+1$ different representatives otherwise.

Write $1$ for the empty word. Left or right multiplication of a class by a signed letter is injective wherever used, by cancellation. For $1\le i\le r$,
$$
                B_i=(\{1\}\cup\mathcal A) B_{i-1}
                    =B_{i-1}(\{1\}\cup\mathcal A).
$$
A ball is called closed here if appending any signed letter to any representative gives an equivalent member of the same ball. We claim that if $|B_i|-|B_{i-1}|\le1$, then $B_i$ is closed. Equality of the two balls immediately gives closure. Otherwise $B_i\setminus B_{i-1}=\{u\}$. Suppose $ua\notin B_i$ for a signed letter $a$. For each $v\in B_{i-1}$ we have $va^{-1}\in B_i$, and it cannot equal $u$, since then $v=ua$. Thus
$$
                   B_{i-1}a^{-1}\subseteq B_{i-1}.
$$
Finiteness and injectivity give equality, and hence $B_{i-1}a=B_{i-1}$. Using the **left** expression for $B_i$ above gives $B_i a=B_i$, a contradiction. Appending a letter to any other entry of $B_i$ already stays inside. This proves the claim, using classes of words through length $i+1$.

If none of $B_1,\ldots,B_r$ is closed, each increase is at least two, so $|B_r|\ge1+2r>N$. Choose a closed ball $B_i$, and let $u_h$ be its representative at position $h$, including $u_0=1$. Its size is at most $N$. For every position and signed letter take the unique position $\tau(h,a)$ and a path
$$
                         u_h a\sim u_{\tau(h,a)}.                       \tag{6.1}
$$
These paths can be read from the initial mask with its positive witnesses. By I2 on prefixes, reading a supplied word $w$ starting at $h$ ends at a position $\tau(h,w)$ with $u_h w\sim u_{\tau(h,w)}$. This remains true for words beyond the radius. For the next letter extend the old path in a right context and append (6.1).

Define $h*k=\tau(h,u_k)$. Then $u_h u_k\sim u_{h*k}$, proving associativity by contexts and uniqueness of the short representatives. The identity is position zero and the inverse of $h$ is $\tau(0,u_h^{-1})$, by cancellation. Assign to each generator the position obtained by reading its positive letter from zero. The negative letter gives its inverse. The value of each word $w$ is $\tau(0,w)$ by induction on prefixes and the product formula. Each relator therefore evaluates to zero, the identity label. Each $u_h$ evaluates to $h$, and $\tau(h,a)=h*\tau(0,a)$. Thus (6.1), in order of $h$ and then the signed letter, gives all required paths. These data are the three lists.

**Proof of $2\Rightarrow3\Rightarrow1$.** Given a passing table, append the path from its transition list at each letter as above to obtain $w\sim u_{\bar w}$ for every supplied word, where the bar denotes evaluation. In $N+1$ evaluations two positions coincide by finite counting. Their two paths give the required equivalence. Restriction gives 1.

**Sharpness.** For $\langle x\mid x^{2N}\rangle$ the words of length at most $r-1$ reduce by cancellations to powers of exponents between $1-r$ and $r-1$, at most $2r-1\le N$ possibilities. They pass the smaller-radius test. The assignment to a generator of a cyclic group of order $2N$ is constant on paths and distinguishes $1,x,\ldots,x^N$, so assertion 3 fails. There is also a generating assignment to the cyclic group of order $N$ satisfying the same relator. This includes $N=1$.

**Passage to a prescribed table.** Suppose in addition to 1 that a group $X$ of order at least $N$ has a generating assignment satisfying the relators. Evaluation in $X$ is constant on every path. The table in 2 maps onto $X$ by $h\mapsto\bar u_h^{\,X}$, since the product paths prove multiplicativity and the letters generate. Hence the two orders are $N$ and the map is bijective. Transport the words and paths along this map and take the supplied images in $X$. For an actual catalogue entry the index and relators must be the designated ones. This proves the tag-3 witness with that index.

There is a shorter proof when $|X|=N$ and assertion 3 is known. Choose for each $h\in X$ a shortest evaluating word $u_h$ by the finite Cayley graph, with $u_1$ empty. Its length is at most $N-1$ by deleting a repeated prefix value. For each signed letter $a$ apply 3 to the list of all the $u_k$ and one extra entry $u_h a$. The only possible collision is with $u_{h\bar a}$ by evaluation. I2 collects precisely these paths without deciding any other path question.

Assertion 1 is positive, since there are finitely many word lists to consider and paths can be collected by I2. It need not be a decidable test of the presentation data alone. A bound applying only to the sizes of **finite images** does not give assertion 3 by this proof. A path, a proved reduction to at most $N$ possible words, or another proof of membership in the actual presentation congruence is needed.

## I7. Dependent coset reductions through a variable tower

An exception to a naive use of finite lists in I6 arises when a top-level word is reduced to a new subgroup word whose length and expression are supplied only by previous path witnesses. We now give a uniform tower theorem. No independent bound on the size of such intermediate words is needed.

Work in the same signed-word congruence. Supply a list of finite signed alphabets $\mathcal A_0,\ldots,\mathcal A_d$ and substitutions $\phi_i$ sending each positive letter to a word in the original alphabet, extending by inversion and concatenation. Assume every original letter has a path to some substituted top-level word. At level zero assume a path to the empty word for each substituted letter. The empty alphabet is allowed. At level $i>0$ give $m_i\ge1$ representative words $t_{i,j}$ in the original alphabet with $t_{i,0}$ empty. For every $j<m_i$, $a\in\mathcal A_i$ require an index $k<m_i$, a word $v$ on $\mathcal A_{i-1}$, and a path
$$
                  t_{i,j}\phi_i(a)\ \sim\ \phi_{i-1}(v)t_{i,k}.         \tag{7.1}
$$
There is no need for different $j$ to denote distinct cosets. All these local requirements are positive and their answers may be collected simultaneously by I2. If the record for the next level uses previous records, it suffices to prove the prefix-extension hypothesis of I2 on the supplied number of levels.

**Conclusion.** There is a passing table of order at most $\prod_{i=1}^d m_i$. If a generating assignment as in I6 has image of at least this order, its image has a successful three-list certificate.

**Proof.** For $w$ on $\mathcal A_i$, $i>0$, prove by prefix induction a path
$$
                  \phi_i(w)\ \sim\ \phi_{i-1}(u)t_{i,j}.
$$
Initially use the empty word and index zero. On appending $a$ use (7.1) in the existing left context and append $v$ to $u$. Thus one local stage, no matter how long the supplied $w$, produces just one word to be reduced at the next lower level. Keep the collected representatives as a right context. At level zero erase the substituted word one letter at a time. A path for the original word is obtained by first replacing its letters by the given top substitutions. At each stage the predicate asserts existence of the current word, indices and a path from the input word to the current substituted word followed by the accumulated suffix. I2 applies to the prefix work for each supplied word and to the $d$ successive levels. Equivalently I4 has one recursive child per level with budget $i+1$. This justifies the changing word even though its length is known only after the last local reduction.

The terminal word is $t_{1,j_1}\cdots t_{d,j_d}$. For a supplied list of $1+\prod_i m_i$ words collect these reductions by I2. Two index tuples coincide. This gives I6 assertion 3 and proves the conclusion. Empty products give the correct bound one.

**How an edge deduction supplies a path.** Suppress level indices. Suppose a scan has a proved path $t_i u b v\sim h t_t$ and the two already known ends give $t_i u\sim l t_j$ and $t_t v^{-1}\sim m t_k$. Here $h,l,m$ are substituted lower-level words, $b$ a letter or the empty word. Concatenation and cancellation give
$$
                          t_j b\sim l^{-1} h m t_k.
$$
The empty case allows a merge. Reverse edges follow by inserting the inverse lower factor and cancelling. If representatives are replaced using $t_i\sim p t_{i'}$ and $t_j\sim q t_{j'}$, the factor on the edge $i\to j$ changes from $h$ to $p^{-1}h q$. These are positive constructions of paths. A list of such deductions in which all earlier uses are supplied can be expanded by I2 on its length. Initial subgroup loops at the base row use the subgroup word as lower factor. An unrelated row would require its own proof. The tower theorem does not guarantee that an unrestricted attempt to fill a coset table terminates.

**The Conway application.** The [B8 order chain](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B8/Co1Model.md) and [its path argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B8/Certificate.md) use the following values. The top entries are the eight named generators in [the specified presentation](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Conway/One.lean).

| Level | Alphabet before adding inverses | $m_i$ |
|---|---|---:|
| 0 | empty | |
| 1 | $abcf$ | 120 |
| 2 | $abcef$ | 336 |
| 3 | $abcdef$ | 22,275 |
| 4 | $abcdefg$ | 47,104 |
| 5 | $abcdefgh$ | 98,280 |

All letters square to the identity by listed relations, so the path $b^{-1}\sim b^{-1}bb\sim b$ justifies processing negative letters as positive. The auxiliary alphabet $abcdf$ proves an additional identity by a loop at the trivial subgroup. It contributes **no** factor to the product. In the third level the reductions used inside blocks of size $40{,}320$ depend only on levels 1 and 2. The bound from the displayed rows is
$$
      N=120\cdot336\cdot22275\cdot47104\cdot98280
       =4{,}157{,}776{,}806{,}543{,}360{,}000.
$$
The opposite order inequality stated for the matrix image uses the product $98280\cdot46575\cdot22528\cdot3360\cdot12=N$. Given the edge deductions for the full 45 relators, the generating assignment in the matrix image and this lower bound, I7 and the last construction of I6 supply all $16N$ paths required at index 15. An isomorphism to an ambient input transports the result to that input. The bound $2N$ after omitting one relator used in [B8 recognition](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B8/Recognition.md) is a different calculation and cannot replace the bound $N$ here.

This application isolates the numerical premises. It gives the path construction from the stated complete edge deductions and opposite inequality. It supplies neither an independent proof of the large numerical orbit and edge calculations nor the local hypotheses needed to recognize a new ambient group. The tower theorem itself is uniform in the input alphabets, the number of levels and all lists of correct edge deductions.

## I8. Simultaneous recognition data for strong embedding

This is a separate induction from the one producing catalogue answers. We give both the transfer of the all-smaller-groups implication and a choice of simultaneous data that suffices for the [B2 argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/reduction.md).

### The states and the conclusion

Write $\operatorname{SE}(X,M)$ when $M<X$ has even order and $M\cap M^g$ has odd order for $g\in X\setminus M$, with $M^g=g^{-1}Mg$. Let $L=L(X)$ be generated by the involutions of $X$ and let $O=O_{2'}(L)$, the largest normal odd-order subgroup of $L$. Write $R(Y)$ for the existence of an isomorphism to one of the three [specified models, lines 37–54](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Models.lean#L37-L54).

| Model | Retained parameter | Additional data |
|---|---|---|
| $\mathrm{PSL}_2(q)$ | $q=2^e$, $e\ge2$ | The matrix identification |
| $\mathrm{Sz}(q)$ | $q=2^{2m+1}$, $m\ge1$ | The matrix identification and exponent $2m+1$ |
| $\mathrm{PSU}_3(q)$ | $q=2^e$, $e\ge2$ | The field of size $q^2$, involution with fixed field of size $q$, antidiagonal form of ones and projective matrix identification |

The assertion $T(X,M)$ either gives the absence of a four-group in $L$, or gives all of
$$
             O\le M\cap L,\qquad R(L/O),\qquad
             (M\cap L)/O=N_{L/O}(S)
$$
for a Sylow 2-subgroup $S$ of $L/O$, with that normalizer solvable. This is the joint requirement of [Interfaces, lines 287–293 and 337–369](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Interfaces.lean#L287-L369). The last assertion is about the image of the given subgroup in that same quotient. The exponent of a Suzuki model and the fixed-field size of a unitary model must remain available.

**Exact transfer of the induction step.** If the local mathematical implication in the cited minimal step has been proved in arithmetic, then $T$ follows for all strongly embedded pairs in arithmetic. Indeed for an input of order $n$ take every marked multiplication table of orders $1,\ldots,n$, at most $\sum_{j=1}^n j^{j^2}2^j$ entries. Filter by the group laws and strong embedding. A relabeling carrying the marking sends $L$, $O$ and $M\cap L$ to their namesakes. Its induced quotient bijection carries Sylow subgroups, normalizers and derived series to the corresponding ones. Composing the inverse quotient bijection with an existing isomorphism transports the same field and model data. The assertion is positive, since field tables, matrix maps and the Sylow mask are finite witnesses and the rank test is a finite scan. Thus I3a with rank $|X|$ applies to the full smaller-group hypothesis. No upper bound on the sizes of the recognition witnesses was required.

At the [pinned minimal step, lines 646–784](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Final.lean#L646-L784), a proper $L$ gives a smaller subgroup with marking $M\cap L$. In the case $L=X$, $O\ne1$, the new marking is the image of $M$ in $X/O$. Both occur among the marked tables. The case $L=X$, $O=1$ needs the simple-group step. The list argument does not prove that step.

### Obtaining the simultaneous data from the simple-group step

Here is an alternative local implication with explicit premises. Let $\mathcal D$ be a class of inputs closed under taking sections. It suffices to use the sections of one fixed table on which all odd-order sections are solvable. Assume the following three results only for nonabelian simple $Y$ in $\mathcal D$ containing a four-group and having a strongly embedded $B$. For the last two one may assume $T(A,C)$ for all $A<Y$ and $\operatorname{SE}(A,C)$. Write $\Omega=Y/B$, $\alpha=B$.

* D gives an involution $t\notin B$ with $[B:B\cap B^t]=|\Omega|-1$.
* N gives, for some such $t$, a normal subgroup $Q$ of $B$ with $Q(B\cap B^t)=B$ and $Q\cap B^t=1$.
* S gives $R(Y)$ when a normal subgroup of $B$ acts regularly on $\Omega\setminus\{\alpha\}$.

Use also the model property from [B2, Models §§1–5](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/models.md) that each model acts transitively with a point stabilizer having a nontrivial normal 2-subgroup regular off that point and abelian odd-order quotient by that subgroup. We prove $T(X,M)$ simultaneously for every strongly embedded pair in the family. As in the [B2 reduction §§2–4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/reduction.md) there is no need for a recognition result on all odd-core quotients as an extra hypothesis.

First a nontrivial 2-subgroup of $M$ has normalizer in $M$ by the intersection condition. A Sylow 2-subgroup of $M$ is Sylow in $X$, since otherwise its normalizer in a larger 2-group would be strictly larger, contradicting maximality in $M$. Strict normalizer growth follows by counting fixed cosets modulo two. Hence every involution lies in some conjugate of $M$, and each involution in $M$ has its centralizer in $M$. There are involutions outside $M$ by conjugating one in it by any outside element.

For an inside involution $z$ and an outside involution $s$, $zs$ has odd order. An even order would give its middle power an involution commuting with both $z,s$ since each inverts $zs$. This power would belong to $M$ by the centralizer of $z$, and then $s\in M$ by its own commutation with that power. In the dihedral group generated by $z,s$, conjugation by a power of $zs$ takes $z$ to $s$ since multiplication by two is invertible modulo $|zs|$, where $|zs|$ denotes the element order. Thus all involutions are conjugate inside $L$, using an outside or inside one to connect two on the same side. Every even-order normal subgroup of $L$ is all of $L$. Every proper normal subgroup is therefore contained in $O$.

If $L$ has no four-group, the small-rank alternative is proved. Otherwise $Y=L/O$ is simple, and it is nonabelian since the four-group injects into it. Choose a four-group $E$ in a Sylow 2-subgroup of $M$ by Sylow conjugacy. It lies in $L$. The odd group $O$ is generated by the three centralizers $C_O(e)$ for $1\ne e\in E$ by [CA5](../FT/finite-reasoning/Coprime.md) with $p=2$ and $d=2$, allowing a kernel on $O$. Each is in $M$ by the initial normalizer test, so $O\le M\cap L$. The group $B=(M\cap L)/O$ is strongly embedded in $Y$. It contains the image of $E$ and is proper by the outside involutions. For a lift $g\in L$ outside $M\cap L$ the intersection of the two images lifts precisely to $(M\cap L)\cap(M\cap L)^g$, since both subgroups contain $O$. Its order is odd by strong embedding in $X$.

If $|Y|<|X|$, the preceding rows give $T(Y,B)$. Because $Y$ is simple with a four-group, $L(Y)=Y$ and $O_{2'}(Y)=1$. Its large-rank answer thus supplies exactly $R(Y)$ and the required solvable normalizer for $B$. If $|Y|=|X|$, then $L=X$ and $O=1$ and we use D, N and S on this simple input. Every required proper pair has smaller order and is in $\mathcal D$. The index in D says $B$ is transitive on the other points with stabilizer $B\cap B^t$ at $t\alpha$. Use the **same** $t$ as in N. Its two equations imply that $Q$ is transitive there with trivial point stabilizer. Now S yields $R(Y)$.

In the recognized model let $U$ be the displayed normal 2-subgroup in the point stabilizer $D_0$. Its regular action on the other points makes $[Y:D_0]=|U|+1$ odd. Since $D_0/U$ has odd order, $U$ is Sylow. It fixes exactly its base point, so $D_0=N_Y(U)$. The stabilizer is solvable by the 2-group and abelian quotient, and is maximal since it is transitive on the other points. A strongly embedded subgroup contains the normalizer of its Sylow 2-subgroup by the initial test. Conjugating that Sylow to $U$ forces the subgroup to be conjugate to $D_0$. This gives the required normalizer for the **specified** marking. It works for every such marking using the same model isomorphism. This completes the local implication.

For a fixed input the class $\mathcal D$ of its sections is covered by at most $3^n$ nested pairs of masks before the normality test. Add at most $2^n$ subgroup markings per pair. Take rank the section order. Conditions of I3a hold by the transport above, so the induction gives every $T$ row. At any simple section $Y$ all needed rows for its proper subgroups have order at most $|Y|/2$. I2 puts their answers in a joint row before invoking N or S. If one isomorphism per simple table and Sylow witnesses for every marking are required, choose the former first and then use the preceding stabilizer proof on all the markings. No independent choices of incompatible coordinate maps are needed. The model degrees in [B2, Models](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/models.md) are $q+1,q^2+1,q^3+1$ respectively for the three rows of the table above. Hence $q\le |Y|$ and the fields can even be chosen on at most $|Y|^2$ labels.

For a nonabelian simple input an exclusion of rank one is separately needed to force the large-rank answer. Then [the model identifications](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/models.md) supply tag 1 at $\mathrm{PSL}_2(4)$ and the appropriate tag 2 indices otherwise. The general catalogue hypothesis on proper simple sections by itself says neither that these particular models occur nor that the marked subgroup becomes their solvable Sylow normalizer. This calculation gives the additional induction under the displayed D, N, S and model premises. Their group-theoretic proofs remain separate from the transfer rule.

## I9. From a finite incidence argument to actual word derivations

Here is a second way to handle unbounded words. The problem is that an argument valid in every finite image of a presentation need not provide the derivation paths required by I6. In the two-parabolic case we can construct them using local multiplication, intersections and a bounded set of polygon lengths. This strengthens the finite-image use of the graph in [B7, Recognition §§3–5](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B7/Recognition.md).

### Geometry and presentation

Let a finite group $K$ act transitively on the edges of a connected bipartite incidence graph with types points and lines, preserving the types. Write $P_1,P_2$ for the stabilizers of one incident point and line. The vertices of the two types are then $K/P_i$ in left-coset notation, with incidence given by nonempty intersection. Suppose two distinct collinear points have exactly one joining line. Read an edge of the collinearity graph as two incidence edges through that line. Suppose also that

* any two points are joined by at most two collinearity edges,
* in every chordless pentagon $a,b,c,d,e$ there is a point $z$ on the line $cd$ collinear with $a$, distinct from $c,d$, and
* each triangle off a single line and each chordless quadrangle is a translate of a listed reference polygon, allowing cyclic shifts and reversal.

Each reference polygon begins at $P_1$. Its successive points and intermediate lines are
$$
              w^jP_1,\quad w^jP_2 \qquad(0\le j<m),
              \qquad w=sv,\quad s\in P_2,\quad v\in P_1,\quad w^m=1,
$$
with $m=3$ or $4$ as applicable. There can be several choices of $(s,v,m)$.

Use positive letters $[p]_i$ for every $p\in P_i$ with signed inverses. Give the local multiplication relations $[p]_i[q]_i=[pq]_i$ and $[1]_i=1$, the intersection relations $[c]_1=[c]_2$ for $c\in P_1\cap P_2$, and for every listed polygon the relation
$$
                         ([s]_2[v]_1)^m=1.                           \tag{9.1}
$$
Each equality $l=r$ stands for the signed relator $lr^{-1}$. Hence a substitution $l\sim r$ in either direction has an actual path by insertion of inverse pairs and the relator. In particular $[p]_i^{-1}\sim[p^{-1}]_i$. Evaluation in $K$ is denoted by a bar.

**Theorem.** Evaluation is onto $K$, and $\bar U=\bar V$ implies $U\sim V$ by the stated finite moves. Consequently this presentation has a three-list certificate on $K$. All the polygon calculations needed for this conclusion can be confined to point walks of length at most $\nu-1$, where $\nu=[K:P_1]+[K:P_2]$.

### Transport along one edge

Generation follows by following a chain of incident edges from the base edge to its translate by $g$. Choose a representative in $K$ of each edge. Successive representatives differ by right multiplication by a member of the stabilizer of the shared type at the base. The last representative differs from $g$ by the intersection, proving generation by $P_1,P_2$. A chain can be chosen in the finite graph on edges joined by a common vertex, with repetitions removed.

For a word $U$ define a symbolic vertex of type $i$ above $\bar U P_i$. Equality of two such vertices means
$$
             U\sim V[c]_i \quad\text{for some } c\in P_i .            \tag{9.2}
$$
This is a positive assertion. Local multiplication and inverse relations prove reflexivity, symmetry and transitivity with paths. We never have to form the set of all symbolic vertices.

For a specified incident next vertex $hP_j$ of the opposite type, choose $p\in P_i$ with $\bar U p\in hP_j$. The new symbolic vertex is represented by $U[p]_i$ at type $j$. To check independence, suppose $U\sim V[c]_i$ and that $q$ is the choice for $V$. Then $d=q^{-1}cp$ lies in $P_i\cap P_j$ because the next cosets agree. The local relations give
$$
                      U[p]_i\sim V[q]_i[d]_i\sim V[q]_i[d]_j .
$$
This is exactly (9.2) at the next type. For a reverse traversal one can choose the identity at that next type, returning to the original symbolic vertex. Thus transport is reversible. All these statements give derivations, including when choices are supplied in another order. Along a supplied finite path use I2 on prefixes. In particular identical starts in the sense of (9.2) have identical transported endpoints with a path witnessing the equality.

At the start of a translated reference polygon with first point $gP_1$, change the representing word by a final letter of type 1 to make its evaluation exactly $g$. This is allowed by (9.2). For the next two incidence edges choose the identity and then $s$. At the resulting point append $[v]_1$ without changing its symbolic vertex. Repetition gives the initial word followed by $([s]_2[v]_1)^m$, which returns to the same symbolic vertex by (9.1). Reversal and cyclic changes of starting vertex preserve this property by reversible transport. Triangles on a single line close by immediate reversals.

### Bounded reduction of walks

We show that every closed point walk of $\ell$ steps returns any supplied symbolic start to itself. The construction gives a path in (9.2). An immediate reversal can be erased, equal consecutive points can be removed, and repetitions split a walk into shorter closed walks. A joining path used to split a walk gives the desired conclusion from the two smaller closed walks by cancelling transport along the path and its reverse.

Triangles have just been treated. A quadrangle with a chord splits into two triangles. A chordless one is covered by (9.1). A pentagon with a chord gives one triangle and one quadrangle. For a chordless pentagon replace $c,d$ by $c,z,d$ through the same line, inserting only an immediate reversal in the incidence walk. Split at the joining edge $a,z$. The two resulting quadrangles are $a,b,c,z,a$ and $a,z,d,e,a$. This treats every walk of length at most five after erasing repetitions and reversals.

For $\ell\ge6$, join the first and fourth points by a path of length $s\le2$. The two walks have lengths $3+s\le5$ and $\ell-3+s\le\ell-1$. Both are shorter than $\ell$. This is a legitimate recursion even though the number of edges in the two walks together may have increased. One may take at most two child polygons for any split, with budget $1+2+\cdots+2^\ell$ by I4. The short cases can be handled directly. If the second start depends on a transport along the first part, the same budget still applies. The invariant contains the current words and the pending endpoint equalities. In fact at most $3\ell$ uses of reference polygon relations suffice for the subdivisions, excluding local multiplication and intersection moves. Walks of length at most five use at most three such relations. Splitting at a repeated point has total child length $\ell$. In the long case the first child costs at most three and the other costs at most $3(\ell-1)$. This gives the stated bound by the same induction.

Choose for each base vertex $x$ of the incidence graph a simple path $\lambda_x$ from $P_1$ to $x$, with $\lambda_{P_1}$ empty. Transport the initial empty word along each $\lambda_x$ once. For every directed incidence edge $x\to y$ consider the loop
$$
                         \lambda_x\,(x\to y)\,\lambda_y^{-1}.
$$
It has at most $2\nu-1$ incidence edges and, being even, at most $\nu-1$ point steps. The reduction just proved supplies a path identifying its endpoint with the initial symbolic vertex. By reversing the last segment this identifies transport across $x\to y$ from the chosen representative over $x$ with the chosen representative over $y$. Collect these finitely many paths by I2. This is where the bound independent of any target group enters.

### Returning to the presentation

For an arbitrary word $U$, begin with the empty word at type 1. Process a signed local letter of type $i$ as follows. If the current type differs, traverse the edge from $\bar W P_j$ to $\bar W P_i$ for the current prefix $W$, using the identity. Append the signed letter. At type $i$ this last operation preserves the symbolic vertex by (9.2). After the last letter return to type 1 by the same rule if needed. Induction on prefixes, using the stored edge comparisons, proves that the current word represents the chosen symbolic vertex over its current coset. The induction witness consists of the current comparison in (9.2) and its path. This step adds no new polygon questions.

If $\bar U=1$, the final base coset is $P_1$, with empty chosen word. Equation (9.2) gives $U\sim[c]_1$ for $c\in P_1$. Evaluation forces $c=1$, so $U\sim1$. Apply this to $UV^{-1}$ to deduce the theorem for equal evaluations. Choose words for each element by generation, taking the identity word empty. Equal evaluations now give all transition paths by I2. This establishes the full presentation assertion, using no assumption of finiteness for a universal completion.

For the [B7 classical configurations](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B7/Recognition.md) the linear case has all point pairs collinear. In the polar cases a nonorthogonal pair has a common perpendicular singular point from a remaining hyperbolic pair. For a chordless pentagon the pairing of $a$ on the span of $c,d$ is nonzero on both points. Its kernel on that line gives exactly the required $z$. The orbit and stabilizer calculations in §§1–3 there give the triangle from $st$ in linear or polar rank at least three and the quadrangle from $su$ in the polar cases. In rank two every triangle is on one line. These are precisely the listed relators (9.1) in that application.

Consequently two homomorphisms $a_i:P_i\to G$ agreeing on the intersection and satisfying those polygon relations define a homomorphism $K\to G$ by evaluation on representative words. The proved paths give independence of that evaluation. If the images generate $G$, the map is onto. If the point action of $K$ is faithful and primitive and $a_1(P_1)<G$, the kernel is trivial. Indeed its orbits give an invariant equivalence, and a nontrivial kernel would have to act transitively. That would give $K=(\ker a)P_1$ for the induced map $a$, contradicting properness of $a_1(P_1)$. Thus we recover the isomorphism criterion in the cited note. The new local presentation here is auxiliary. It is not one of the sporadic presentations. The [classical identification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B7/Classical.md) is still the route to the catalogue, and one must still produce the local homomorphisms for a proposed input.

## Scope

I1–I5 are general inference rules proved over the arithmetic coding lemma. I6, I7 and I9 give direct finite derivation theorems. I8 proves the additional marked induction conditional on the displayed local inputs. No branch of the classification follows from these rules alone. In particular no general termination theorem for coset enumeration, global decision procedure for presentation equality, or implication from the list of imports in a proof assistant to an arithmetic proof has been used.
