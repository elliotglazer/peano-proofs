# Integer descent and occurrence counts in the assembled graph algorithm

## 1. Scope and result

I checked [R1–R3](../FINDINGS.md) at the junction of the actual hierarchy construction, the two inductions on runs and the costed procedure. The claim is the following. Starting at the ordered-pair instance, every generated recursive edge decreases the integer tuple in G4. Given the local bounds of G4 and G5 and the hereditary estimate in G4, the sum of charged work in the completed run is at most $E_{4c}(n)$ for a fixed integer $c$, uniformly in $I\Sigma_1$. Here $L(t)$ is the least integer $l$ with $t+2\le2^l$, and $E_i(t)=2^{iL(t)^2}$.

**Verdict.** The strengthened construction suffices. I found a column tie at which the bare abstract recursive rule allows a rank increase. The generated program excludes it. I give an independent count by addresses at a single point, including an explicit allowance for calls having no such address. No change to the bound is needed.

The mathematical texts used in this reading have the following SHA-256 digests. Line numbers refer to these versions.

| Source | Passages | SHA-256 |
|---|---|---|
| [Wrapper](../graph.tex) | 47–72, 108–149, 174–194 | `583bf1e66dc6c146327f86c89b22aa12d9fc17bf698b1eb1dd06453cd0cffd81` |
| [G2](../Sections/G2.tex) | 281–332 | `7802e452bf793c5efd49376277d64f2ae31e5f1e00bfc6d39fed182984de82f5` |
| [G3](../Sections/G3.tex) | 42–141, 208–289, 608–689, 712–738, 795–939, 943–1085 | `753f317aed7017c3631727892a1e9beadf2f9cc3935e5041d45e412653d459d2` |
| [G4](../Sections/G4.tex) | 10–70, 191–493, with the conclusion of 72–189 | `6a79b938d5104197d29a1f6f77b842f7105f27cd6ad3d1fd1df915769b8dab7d` |
| [G5](../Sections/G5.tex) | 357–511, 516–520 | `28fdbe010ae8d5682525eab04a382275f28cfaf765be7784cefd9a5446fd7c63` |

Source locations below are relative to [GraphIsomorphismLog2, Workspace, revision e8619b6f6d1ec3be87b79aa1de09359e856e51aa](https://github.com/mahdi-jfri/GraphIsomorphismLog2/tree/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace). A file name without suffix denotes its `.lean` file. These are locations of mathematical definitions and constructions. The changes of parameters and integer estimates are those in the manuscripts. See also [the original phase analysis](G4.md), [the constructor review](Review4.md) and [the independent valuation and resource estimates](ResourceCheck.md).

## 2. A local certificate for every split

Index the old list by **positions**. During a single transition annotate every surviving new interval by one parent position. A permutation of the new list transports this map. A second transition composes maps. The product of ratios in the fibre of a composite is at most the product in the first fibre, and each cap remains bounded by that of its ancestor. An empty fibre contributes product one. The data needed are per transition and per occurrence of a child. Intervals in different children of the same parent need no joint product bound.

Here is the check on the actual maps.

* Exposure at a maximal proper relation replaces one position by a ratio $b$ and possibly a second ratio $v>1$. Transitivity gives $vb\le d$ at this position. Prefix and suffix retain their separate indices even if their origin labels coincide. The intervening bounds are clamped by the old cap. Renumbering blocks preserves the list decomposition. See `Algorithm/Expose` 483–535, `Impl/GenExposeCand` 307–357 and `Impl/GenExposeMath` 112–138.
* Product refinement replaces the exposed $b=e^r$ by $r\ge2$ copies of $e\ge2$ with clamped bounds, all assigned to that same top position. The map composes with exposure. See `Algorithm/Dispatch` 573–605 and `Impl/GenProdStep` 161–181. Single-factor normalization keeps the exposed list.
* In the column construction the old positions have row-local indices $e_i$ and one transition $J$ from classes in one row to classes meeting all rows. Thus $e_i q^{[i=J]}\le d_i$ and $q\le c_J$. The latter uses the surjection of the coarse-class stabilizer onto the action on rows, by correction inside a row, and the fact that the finer classes refine rows. If $A'\le A$ are the adjacent local stabilizers and $U$ is the normal variation subgroup, the two pieces have product
  $$
  [A\cap U:A'\cap U][UA:UA']=[A:A']=e_i.
  $$
  Indeed $A\cap UA'=(A\cap U)A'$. Assign both pieces to $i$ and the one interposed row factor to $J$. Its cap is $q$, the others are clamped, and units disappear. This works even when the new row factor moves across several other pieces. See `Impl/ColStep` 56–165 and `Algorithm/RowSteps` 446–453, 469–489, 521–528.
* For a continuation the selected index has a universal coarse end and fine-class kernel equal to the label kernel. Hence the constituent has the alternating quotient of degree $q$, forcing $q\le c\le d$. The continued group is the full preimage of the label subgroup with width at most $\lfloor9q/10\rfloor$. It keeps the other slots. A change of translating representative within the required coset changes none of these indices. See `Algorithm/LabelData` 42–70, `Algorithm/Aggregation` 77–105 and 674–709, `Impl/AggLiftMath` 115–173 and `Impl/AggLiftChild` 475–482. G5 394–409 retains the same choices through the successive portions of the script.

For a nontrivial parent let $A=u(d)$, $u=u_2$, and $a=\sum_j u(d'_j)$ over its $t$ nontrivial descendants. Here $u_b(x)=\max\{j:b^j\le x\}$. Multiplication of powers of two gives $a\le A$. Write $V(c)=u_{10/9}(\max(2,c))$. In integers the losses of the two summands are exactly

$$
 \Delta\rho=2(A-a)+t-1,\qquad
 \Delta Q=(A-a)V(c)+\sum_j u(d'_j)\big(V(c)-V(c'_j)\big).
$$

Both are nonnegative. For $t=0$ the first is $2A-1>0$. A global tie in $\rho$ consequently forces $t=1$ and $A=a$ at **every** position. In particular the ordinary sum of retained caps cannot increase in a tie, even if some ratios changed inside a binary bin. Product refinement loses at least $r-1$. On a continuation $q>2064$ gives $10\max(2,c')\le9q\le9c$. Multiplying the defining inequality for $V(c')$ by $10/9$ proves $V(c)\ge V(c')+1$, including equality in the integer guard. This saves at least $u(d)\ge u(q)$ in $Q$ and strictly decreases the ordinary cap sum. Along any one descendant path in the same phase the sum of all these $u(q)$ charges is at most the initial $Q$, by telescoping. A common origin label alone cannot justify this argument, as G4 205–211 illustrates.

## 3. The tuple, including a genuine tie before the flag

Use the modes and premises of `Algorithm/Procedure` 135–261, `Algorithm/Existence` 277–305 and 405–422, and `Impl/Cases` 45–74. Write $s$ for active size. Above the base $N_0=2^{128}$ a fresh phase sets $N=s$ and lowers the Solve digit. At equality with the base the direct branch applies. At $s^{10}=N^9$ the threshold returns to Solve, even with a larger old ambient set. The major digit becomes $s<N$. Pair calls at $q^5\le N^2$ have size at most $q^2\le N^{4/5}$, including the boundary. The strict row case has $s/q<N^{3/5}$. These are the only other Solve children.

For completeness, the row parameter is available at the very first integer above the pair guard. Put $b_0=\lfloor N^{1/5}\rfloor\ge2^{25}$ and $z=\lfloor N^{2/5}\rfloor$. Then $l=L(N)\le6+5b_0$ and $z\ge b_0^2\ge24l+5$. Indeed $N+2\le 2(b_0+1)^5\le 2^{6+5b_0}$. Thus $q>z$ allows the odd candidate $12l+3$ for the largest odd $k\le\lfloor(q+1)/2\rfloor$. It already gives $2^k>f^{12}$ for the row size $f=s/q\le N$. In particular no missing row parameter creates an extra exit at the strict side of the guard.

For the phase digits use $s$, transitivity, $\sigma$, $\rho$, $3[\mathrm{floor}]+h$, cap sum and the final stage bit, in this order.

1. Either child in the orbit rule has strictly smaller active size. Enumeration, including equality in $|H|\le d^{24953u(d)}$, gives an intransitive block kernel since $d\ge2$. G2 excludes the extra enumeration exit. Product refinement lowers $\rho$ unless an earlier digit has already fallen.
2. Normalization gives an intransitive group or proceeds to GiantStep. In the latter case the preceding digits do not increase up to the first strict loss, by restriction, the slot calculation, and the preserved flag and counter. Thus a tie through the cap sum loses the final bit. A full-domain aggregation continuation preserves the bookkeeping and has the cap decrease above. An inherited call with unchanged size and transitivity loses at least $64$ in $\sigma$ by the orbit alternative proved below.
3. A retained carrier has degree $m\ge3$ and two distinct columns. The column kernel is transitive within each column by row transitivity and the cell condition. Restriction to a first orbit retaining two columns retains the entire row set. At $h=1$ one has $N<m^3$. On enlargement to $q>m$ the $mq$ cells have size at most $N/(mq)<q$, so the image has width at most $q$ by the extension argument of G3 214–224. At $h=0$ the width bound by the retained degree rules out the next enlargement, since the supplied quotient factors through that image. Thus every column step starts with $h\ge1$. Its new columns are proper on the same transitive domain. The actual child keeps the floor bit and subtracts one from $h$.
4. The separate floor guard requires the entire domain in one column. This contradicts the two-column condition in `Algorithm/State` 126–155, 184–187 and 239–244. Even if one counts the formal reset on its own premises it lowers a digit at least three to two, without changing earlier digits, and cannot immediately repeat.

**Negative test.** The equality of floor bits at the column step deserves its own check. Take $q=2^{130}$ and $N=s=2q$, constant strings, no retained rows, $h=2$, flag false. Let $C_2\times\operatorname{Alt}(q)$ act on $\{0,1\}\times[q]$ by simultaneous flip and natural row permutations. Take the hierarchy from points to rows to the whole set, with ratio-cap pairs $(2,2),(q,q)$. The selected upper quotient is the natural action, its kernel transitive in every row. Here $q^5>N^2$, and even the order guard fails since $q!/2\ge 2^{129q/2-1}>q^{24953u(q)}$.

The complement acts purely on rows. The block kernel acts diagonally, so the variation subgroup and its one-coordinate subgroup are trivial. The two columns have singleton cells. The local index two has lower piece one and upper piece two. After deletion of units the child has $(q,q),(2,2)$, with the columns at the end of the first interval. The group, domain, $\sigma$, $\rho$, $Q$ and cap sum tie. The counter becomes one, permitted since $N<q^3$. The two columns, row surjection and singleton cells satisfy the carrier conditions for either flag.

In `Algorithm/Procedure` 222–228 the displayed premises of `rowColumns` allow setting the new flag to true. In particular `SameCore` in `Algorithm/State` 204–214 does not constrain it. This would raise the digit from two to four. This example tests the local implication from the abstract premises, without assuming that an execution from a graph makes that choice. The actual child in `Impl/ColBrSpec` 296–305, 552–569 and `Algorithm/Existence` 637–658 copies the old flag. Thus the digit drops from two to one in the constructed step as required by G4 249–250. Alternatively, on keys satisfying the two-column condition the flag could be omitted from the measure together with the unreachable reset.

For $p=n^2$ all valid keys in G5 439–474 have the individual bounds needed for this induction. In particular `Impl/Canon` 85–96 and `Impl/SmallInv` 58–84 give at most $N$ nonunit slots because each contributes at least one to $\rho\le N$. Caps sum to at most $p^2$, and $\sigma\le32L(p)$ follows from G4 on the permutation image, with zero used on the empty set. Thus base $100(p+2)^3$ suffices for the nine digits, taking the unused Solve digits zero. This induction does not need $\prod d_i\le N$ on every key. The fresh phase has that stronger bound, which is used in the count below. The distinction also covers the old argument at `Impl/Threshold` 52–64.

## 4. Independent count by point and binary address

Fix a completed phase with $l=L(N)$. Count occurrences, including separate copies of equal calls as in G5 485–492. Retain each transitive dispatcher, incorporating its zero, one or two immediate transitive giant steps, and one terminal tag per nonempty orbit of a threshold call. In a given incoming Continue request follow the first-orbit and residual instructions until reaching these occurrences, ignoring a floor reset. A residual instruction acts by a subgroup on the complement of the first orbit. Consequently for a fixed point $x$ **at most one** retained successor in that request contains $x$. Failure may remove its route. A threshold call with several orbits still gives at most one tag containing $x$. The same assertion applies to phase entry. See `Algorithm/PhaseTree` 196–239 and 445–484.

For an occurrence containing $x$ define
$$
 P_x=l\big(u_{4/3}(s)+\rho+\sigma(G,x)\big)+Q,\qquad
 T_x=100000P_x+8h .
$$
Here $\sigma(G,x)$ is the maximum total weight in a chain of subgroup restrictions and visible alternating quotients at $x$ as in G4 58–70. On a threshold tag take $s$ and the point budget on the indicated orbit. On a transitive occurrence this budget equals the maximum used in G4 by conjugating chains. Subgroup restriction preserves the inequality at the **same point**, even after arbitrarily many residual restrictions.

Consider the requests leaving a retained dispatcher, with one class for a direct dispatch or intransitive normalization, or at most three classes per merged giant. The class number includes the giant index. The following bounds hold for successors containing $x$.

* Small and visible. In a test increment the subgroup is the stage kernel. If the point stabilizer has proper image, its index in the alternating image is at least $64$, so the kernel orbit has at most $s/64$ points. Otherwise in a visible increment the orbit is unchanged and its pointwise kernel killed, giving a marked step of weight $64$. Restrict to the stage group before prefixing this mark. The proof works on the ambient action by taking preimages. The masked comparisons use the same source kernel. The dominant-orbit item has orbits of size at most $s/2$ by the fixed intersection test, and the rectangles have size at most $3s/4$ by the fibre count. See G3 653–689, 729–737 and 886–913 and `Algorithm/Interfaces` 315–342. A retained successor of size $s'>3s/4$ lies in a query orbit at least that large. The marked case must apply there, so $P_x$ drops by at least $64l$. For $4s'\le3s$, including equality, multiplication by $4/3$ shows a drop of at least $l$. A normal intransitive restriction of a transitive group also fits the latter case by equal orbit sizes.
* Product and enumeration. Product has loss at least $(r-1)l$. Enumeration has $ds'\le s$, so $(4/3)^{u(d)}s'\le s$ and the loss is at least $u(d)l$. These classes take precedence over classification by orbit size.
* Continuation and columns. A continuation has loss at least $u(q)$ even if every earlier resource ties. A column step has $P_x$ nonincreasing with $h$ decreasing. No orbit chain, threshold or floor intervenes in this last transition, since the domain stays transitive, above threshold and split into at least two columns. See `Algorithm/PhaseTree` 835–879, 907–959 and 1164–1243.

Here the count of aggregation script positions is at most
$$
 A=2\binom q{64}s\,64!+4q^{128}s+3q^{65}\le9N^{129}\le N^{36000}.
$$
This counts fresh and inherited requests together. Each of the $q^{65}$ items contributes at most three inherited requests or one fresh request. This disjunction in G3 1007–1009 justifies the single bound of G5 369–376. The further at most $2q^{65}\le q^{36000}$ full-domain continuations are indexed separately. A row terminal has $5q^2$ fresh calls. These are counts of actual invocations along exact answers, including repeated arguments, with no branching over hypothetical answers.

For each of the first five classes of G4 411–421 let $j$ be the loss bound for $P_x$ just verified. In order, their counts of possible requests are bounded by $N^{36000},N^{36000},2^r r!,d^{24953u(d)},q^{36000}$. Each is at most $2^{72000j}$. Use $2^r\le d\le N$, $r(l+1)\le4(r-1)l$ and $q<2^{u(q)+1}\le2^{2u(q)}$. A single request may supply both small and visible successors across distinct points. For a fixed $x$ the disjointness above leaves at most one successor per request. The loss in $T_x$ is at least $100000j-16\ge72000j+4$ since $j\ge1$. The column class has at most two requests and loses at least eight in $T_x$.

Order the classes at the current occurrence using at most eight numbers. Write the class in three bits and the request index in $72000j$ bits, or one bit for columns. The class determines this length at that parent. For the chosen $x$ distinct outgoing edges have distinct codes. The code length is strictly smaller than the drop in $T_x$. This proves the half-weight assertion directly since each of the at most eight classes uses at most $2^{T_x}/16$ child weight at $x$, and summing over points gives G4's weight. It also gives an independent injection for the total count.

In fact the address of a retained occurrence at $x$ is the concatenation of its edge codes. In the fixed run the first occurrence at $x$ is unique if it exists. Each next class and request can be read from the current occurrence and the next bits. The orbit and residual choices for $x$ are unique once that request is specified. Distinct occurrences containing $x$ therefore have distinct addresses, even with coincident mathematical ancestors in several branches. No search through all possible executions is needed.

By fresh initialization $\sum_i u(d_i)\le l$, whence $\rho\le2l$ and $Q\le7l^2$. Also $u_{4/3}(N)\le3l$ and $\sigma(G,x)\le32l$. These inequalities survive the initial orbit expansion. All addresses have length at most $D=4400000l^2+16$ by telescoping. There are fewer than $2^{D+1}$ binary strings through length $D$, including the empty address. Every retained occurrence has a point, so their number is bounded by
$$
 N2^{D+1}\le E_{4400017}(N)=Z
$$
because $l+17\le17l^2$ for $l\ge129$. This argument allows different roots at different points, early failure of a first orbit, and repeated instances of an identical request.

## 5. Recovering original calls and iterating phases

Let $F=E_{72000}(N)$. Each retained dispatcher emits at most $8F$ Continue requests after incorporating its immediate giant steps. Here use the actual branch bounds, in particular $d^{24953u(d)}\le E_{24953}(N)$ and $2^rr!\le2^{l(l+1)}$. The bound counts even a request with no retained successor. Together with phase entry there are at most $1+8FZ$ places to start orbit expansion.

One expansion removes at most $N$ nonempty first orbits along the residual chain. Each first orbit is already transitive and at most one residue remains at the end. There are at most $N$ orbit decisions, $N+1$ possible threshold stops and $N+1$ possible floor resets before a dispatcher. Count the actual threshold stop just once, even if its many tags have already been charged, and include an empty stop with no tag. Thus $4(N+1)$ suffices for the hidden nodes per expansion. The raw non-Solve occurrences and the new Solve requests respectively have upper bounds
$$
 3Z+4(N+1)(1+8FZ),\qquad
 2FZ+4(N+1)(1+8FZ).
$$
The first expression includes at most two giant nodes per dispatcher. The second includes fresh scripts from both possible giants and one fresh request per actual threshold stop. Both expressions are at most $40(N+1)FZ\le E_{4472018}(N)$ since $40(N+1)\le2^{l^2}$. In particular no multiplicity of hidden ancestors gets multiplied down an entire address.

Use G4 267–362 for the bound $E_e(N)$ on one local charge. In the terminal recursion the least $j$ with $3^j\ge f^5$ counts recursive edges. Thus $j\le1+\lfloor\log_3(f^5)\rfloor$ as in G3 1067–1069. The base cost is included at exponent zero in G5 357–365. A path with $j$ edges may use $j+1$ frames. The outer enumeration by a list of length at most $B^2$ with $B=f^{u(f)}$ is local, distinct from the row script requests. At a threshold the child keeps its old ambient argument, so its setup is bounded using the **parent** phase. By G5 495–511 every immediate Solve setup is paid exactly once there or at its corresponding script parent. An outermost setup stays separate. This is essential when the active size drops much faster than the ambient size.

Take $b=e+4472018$ for both the total local work and the fresh request count. For $M=\lceil N^{9/10}\rceil$, $N>N_0$, one has $M<N$ and $(M+2)^{10}\le2^{10}N^9$. Since $2^{L(M)-1}<M+2$ we have $10L(M)<9l+20$, hence $20L(M)\le19l$. Every new Solve has active size at most $M$. For $c=16(b+1)$, $400(b+1)+361c\le400c$. Consequently
$$
 E_b(N)(1+E_c(M))\le E_c(N).
$$
The base contributes zero charged work, with direct search in setup. Induction through the completed run gives the result since $L(n^2)\le2L(n)$. The fixed polynomial simulation and root overhead are absorbed as in the wrapper, with the direct answers at $n=0,1$.

For the logical order, first use the rank on the finite key list of G5 439–493. Existence of one list of completed traces through the previous rank is existential with primitive recursive checks. Every actual next request uses such a record and its exact answer determines the next script instruction. The loop bounds hold along these exact answers. Concatenation copies each invoked record at each invocation. With that finite record given, parent positions, orbit tags, addresses and sums are finite scans with primitive recursive bounds. Subtree inequalities are checked by induction along the list of returns. In particular no completed-run count serves as a premise for existence of that run.

There is no outstanding arithmetic gap in this application. The argument assumes the group and local algorithm estimates explicitly indicated above. It does not independently establish the classification, the primitive recognition algorithms, each terminal polynomial or the tape simulation. The negative test and all numeric comparisons here are symbolic. No computational evidence is required.
