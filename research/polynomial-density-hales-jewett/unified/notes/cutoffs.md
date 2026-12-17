# Obtaining a physical square from a bounded-rank proof

[Theorem 86.1](../../../../releases/v1.39.0/density.pdf#page=411) · [Original calculations](../../finite-uniform/notes/cutoffs.md) · [Costs of the interpretations](../../finite-uniform/notes/meter.md) · [Original proof review](../../finite-uniform/LEDGER.md) · [New consequences](../consequences.tex)

## The witness that must be small

For $u\ge1$ the assertion $P(u,n)$ requires $n\ge1$ and concerns the *symmetric* cube on $n$ sites, loops included, with the density test $u|A|\ge2^{n(n+1)/2}$. In a family of that density one wants **some** two members and **some** nonzero mask. The membership and agreement tests have bounded syntax. The convention for $P(0,n)$ is $n=1$. A witness at $u=2p$ is positive.

An estimate for the general density theorem cannot be read off just from the fact that PA proves it. Use instead the proof in Appendix H, with one input $u$. The contradiction starts under the closed-in-$n$ antecedent $\forall n\,\neg P(u,n)$. It does not need the reduction from the ordered model. The only information to export from the arithmetic interpretation is a witness $n<a_2$ **on the homogeneous set itself**. A numerical consequence $n\le N_0$ alone would lose the room needed for the physical lists.

## The bits in one color

Use $B=2^{40}$, $r=512$. At a fixed minimum $x$, put $h_x=\lfloor x^{1/4}\rfloor$. The truth payload takes fewer than $h_x$ as its possible numerical value. There are at most $(h_x+2)^2$ choices for the two auxiliary coordinates. Since $(h_x+2)^2\le h_x^3$ for $h_x\ge4$, this color is strictly below $x$. Small minima can be ignored.

For $x<y<z$ consecutive, the untruncated highest differing bit cannot be the same on three pairwise distinct integers. The clipped value therefore has to be the large value, unless the inputs coincide. For the **length indices** a common equality would make all of the next four integers have the length index $\ell(y)$. Change the minimum to $y$. On the three remaining integers all bit differences are now below $h_y$, because $h_y>\ell(y)$ once the initial segment has been removed. The same three-pair contradiction applies to actual integers. Using only their difference coordinate at $x$ could not exclude a long run with the same length index. We have proved $z\ge2^{2^{h_x}}$.

Check the size comparison at the floor. Write $j=\lfloor\log_2 x\rfloor$. At each of the first four indices $j\ge64B$, $2^{\lfloor j/4\rfloor}-2$ dominates $2^{2B+4}+B(j+1)$. An additional four indices double the leading power and add $4B$ on the other side. The fourth root of $2^{2^{h_x}}$ is integral. Thus $\log_2 h_z\ge 2^{h_x-2}\ge 2^{2^{2B+4}} x^B$. This pays for all assignments below $x$ at the later minimum $z$, including the simultaneous closure tests.

With $T=2B+r+8$ the indices $4i,4i+2$ for $0\le i\le T$ use at most $8B+5r+38$ positions including the needed tail. The discarded segment ensures $p,h<a_1$. Stability at $b_1$ treats all original inputs simultaneously. At $b_0$ compare the closure read first with cutoff $a_1$ and then $a_i$, putting every other slot beyond $a_i$. This extends validity to all assignments below $a_i$. Stability on each **old** assignment in isolation would not do this. Instantiation additionally needs the bit for the formula after substitution, since its bound may exceed $a_1$. For induction one fixes the entire common tail and performs ordinary finite induction on the single resulting table.

## Descriptions and numerical inputs

A bound on oracle depth is compatible with a program containing an arbitrarily large constant. The [objection and proposed restriction](../reviews/binary.md) led to separate checks for syntax and execution. First specify one closed description $\sigma$. Pair the fields in each row in a balanced tree and do the same for the rows. Given a candidate prefix, the guard checks every indicated row and its predecessors against this one tree. In particular a bit loaded from a field is prescribed. Merely requiring successive bits to be zero or one leaves a choice which need not be respected by the transfer.

On this reading a fixed Boolean formula must be paid for in the inventory. A variable formula, word or array is a number argument handled by loops. Sharing routines for the six families of constructions in §89 gives fewer than $2^{24}\sum_{i=0}^{32}2^{16i}<2^{537}$ rows, below $2^H$ for $H=2^{20}$. The balanced description has term height at most $5H+20<2^{23}$. Reading it does not prove that any desired execution halts. That is the job of the trace implications and of the two totality arguments below.

## Why the subtotals do not add

One can first apply the numerical sampler implication without access to a limiting sampler law outside its proof. At fixed finite parameters, success can be sought by a finite rational test. In the edit calculation the constraints on all challenges to a rule are imposed on the same distribution. The distribution is given before the rule. For each list, realizability means joint realizability of its whole vector of edits, with matching words for that list. One cannot simply take independent couplings for different entries. Failure has rational witnesses by linear elimination, giving the numerical decision procedure at fixed sizes. These two total search implications can be invoked by first search in subsequent calculations. Passing an auxiliary infinite table instead would invalidate the restart.

| Proof | Entries at eight levels each | Nested random interpretations at 32 | Assertions | Subtotal |
| --- | ---: | ---: | ---: | ---: |
| Sampler | 18 | 0 | 96 | 240 |
| Edit | 30 | 4 | 96 | 464 |
| Remaining alternatives | 30 | 1 | 96 | 368 |

The rule in Lemma 88.1 allows test levels up to 480. The highest is 464. Allow 32 for the local verification of implications, induction, graph and trace constructions. This gives 496. A further unaccounted nested random interpretation would give 528 and fail the check. In particular the estimate depends on conditioning all samples from one disintegration at each layer, and on taking all required finite cuts by one choice of a subsequence. See [the three application checks](../../../../verification/density.md) and the [proof locations](../../../../verification/r43/crosswalk.tsv). The extra two vertices of each 514-tuple are the minimum and the additional closure slot.

## Return to the original product measures

Put $p=\lceil1/\delta\rceil$ and $h=M\lceil K_0/M\rceil$. In one homogeneous set for the input bound $2p+h$ we have $L=hn<a_2^2$. Therefore

$$
 L(4p^2\,2^{L^2}+1)\le2^{2a_2^4}<a_4\le N_0.
$$

Indeed $4p^2+1$ times $L$ is at most $5a_2^4$, which is at most $2^{a_2^4}$ in this range. The other factor costs at most $2^{a_2^4}$. The next two cutoffs suffice. Use disjoint lists of length $L$ and split each into $n$ parts of size $h$. The logical diagonal is spread over a full $h$ by $h$ square. Each off-diagonal logical bit prescribes **both** orientations between two parts.

For fixed logical word $y$, let $q$ be the number of assignments inside one list. The normalized indicator $r_i=q\,1_{\text{prescription on list }i}$ has mean one and second moment $q$. For $\ell$ disjoint lists, the squared error of their mean from one is exactly $(q-1)/\ell$. The two cubes have $q=2^{L^2}$ and $2^{L(L+1)/2}$ respectively. In both, $\ell\ge4p^2 2^{L^2}+1$ gives a strict error below $1/(2p)$. One may average over the logical word only after fixing the uniform law of the exterior for each list. The result is a single list **and** a single exterior whose logical family has density at least $1/(2p)$. Taking the union of selected parts maintains the required divisibility.

## Further bounds with the same estimate

For a reserved square of $v_i$ sites a fraction at least $\delta_i/2$ of exteriors leaves density at least $\delta_i/2$. Given such an exterior, at least one choice of internal outside bits succeeds at both values on some $I^2$. That choice has probability at least $2^{-v_i^2}$. Sum over $I$, integrate, then divide by at most $2^{v_i}$ choices. A fixed $I$ works for a fraction at least $\delta_i 2^{-v_i^2-v_i-1}$ of settings. The mixed bits can now be fixed by averaging. Require both completions on the new family before repeating. Fixing the mixed bits separately for the two completions could produce incompatible choices.

For two given triples on sites, unordered pairs and ordered pairs, a fixed symmetric logical word prescribes exactly one pattern of probability $1/Q$ on a list, where $Q=|D|^m|E|^{\binom m2}|F|^{m(m-1)}$. Distinct logical words may prescribe the same pattern. Independence is required across lists for a **fixed** word only. The preceding variance calculation applies with $q=Q$ and $\ell=1+\lceil4Q/\delta^2\rceil$. If two triples differ only in a pair coordinate, a side of one would not distinguish them. This accounts for $\max(2,K_0)$ in Corollary 90.2.
