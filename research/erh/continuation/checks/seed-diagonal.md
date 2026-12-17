# The finite diagonal computation in the modular plane argument

## ER-D01. Scope and version

This is a mathematical check of ER-09 and the program part of ER-F07 in the December 16 ERH candidate at Peano proofs revision `8fdd3e5`. It addresses the first outstanding question of ER-PX1, from the signed program estimates to the two errors on one matrix. References to the candidate are to the TeX source. Logarithms in the computation are binary.

Source | SHA-256 | Passages used
---|---|---
`seed/erh.tex` | `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd` | §P1 lines 4093–4115, 4264–4365 and §F1 lines 18298–20773
`seed/CHECKS.md` | `f3ba47d65f0f3b024d91e4c1969f3baa2f65021124982dfcc7b55b53d037c744` | ER-09, ER-F07 and remaining review item 1
`seed/notes/prices.md` | `6f113caeb1829dc9d8411d09f956e9fd5e0d9d9b2c3f0a1c9e41e67cf06793ae` | Origin of the plane and square arguments
`seed/notes/endpoints.md` | `a4cba13d9a6202f47f91138ea44836af8fca30e6f76d01b9530fbd29484428a3` | ER-PX1 and its outstanding question
`PS.tex`, Primitive Recursive Schanuel v1.23.0 | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` | §§4.4–4.7, §21, especially lines 2291–2409 and 23348–23815
`AT.tex`, Arithmetic tensor geometry, OpenAI revision `d8a83e95f2784780115951f4e26343f0de305676` | `e2535996d9b9d318fd527f56fff8e0480a20027220c37a196bc02f98a44dee23` | §10 compression statement at 2935–2989, §15 at 5102–5527 for comparison
`prices.tex` | `88d7a7b576620f526c8ece4609e6cfb16dc586b08986da0b400c5f1cbd1bb3a0` | `pc:finite`, `pc:bit`, `pc:force`, lines 247–366

I checked the two copies of *The diagonal computation* against each other. Candidate lines 20306–20773 and PS lines 23348–23815, including the last newline, both have digest `e35fc53d4dc107cb8a1aa40f8912006a8e23f799980343d70fa3aae555c1ec45`. The earlier version named in the candidate notes is v1.22.0. The differences relevant here with v1.23.0 are recorded below. No mathematical premise rests on the digest comparison.

I use the earlier proof of the width reduction and the permutation descent in §F1, taking their geometric inputs as hypotheses. I checked the interfaces, the relevant precision and counting steps, and the application of both conclusions below. This check does not establish the six-point, probe, local-distance or hidden-square inequalities, or the ERH conclusion. The reduction at issue is entirely finite once the parameters, tables and menus from the plane argument have been supplied.

## ER-D02. The two inputs and the order of choices

In §F1 take $h=2^b$, $V=2^h$, $T=2^{b^4}$, $H=h^K$, $P=V/h^A$, $e=TP$, $p=P/128$, $E=pT=e/128$. A rail has **two independent pins**. There are $E$ pins at $-1$ and $E$ at $+1$, so both the row set and the column set have size $n=2^E$. For a matrix $M$ at these terminals the value is $2\log\operatorname{rank}M$, taken as $-\infty$ at zero. The identity tests the equality of the two words of length $E$. No equality is imposed before testing it. See 18318–18389.

1. The accelerator of 19132–19158, 20062–20303, applied to $T$ copies of **one** universal factor, gives a common graph with a permutation implemented by settings, a descriptor test and settings circuits of size $V^{o(1)}$, and a sum of integer contractions weighted by $2^{j(\theta)}$, $|j(\theta)|\le V^3$. Its trivalent size is at most $eh^\epsilon$. With all nonrail pins fixed, the original minus the accelerated matrix is a dyadic matrix of value $\le(2-d_*)E$ and denominator exponent $\le e h^{O(1)}$, plus a multiple of $2^{1000E}$ and an error bounded by $2^{-1000E}$ in each entry. Negating the entire decomposition changes none of these bounds.
2. The compressor of 18477–18535, 18871–19115 takes one or several replicated blocks, an old exterior setting with $V^{o(1)}$ bits, exponent of magnitude at most $V^4$, and a linear map with at most $2^{o(X_*)}$ signed input entries per output. It produces, **after those exterior sums**, a level-$z$ approximation by settings with the same exterior maps and new scalar exponents. The path bound $2^{X_*+o(X_*)}$ counts surviving paths before scaling, together over settings, at a fixed output. The shared string bound (F.1), public plan bounds and intact interval property are separate requirements. The last application uses the general work bound, so lane-dependent tables are allowed.

For input 1, at each step $U_i\ge\mathcal W_i\ge e\ge E$. The wire and inserted identity charges at 20167–20191 give the saving $U_i/(2ML)$ on dividing by $L=3q$. Indeed the gaps of length two occupied by new catalysts have already been subtracted in the rail lengths. Since $q=O(\mathcal W_i/E)$ this gives a fixed positive multiple of $E$. For the precision at 20193–20239 the path bound is taken after cutting outstanding calls, over all old descriptors. Multiplying by an old exponent in the retained window gives high exponent at least
$$
 cU_i-2048E-(C_1+2)\mathcal W_i\ge2048E .
$$
The new low sum is bounded by $2^{C_1\mathcal W_i+2048E-cU_i}\le2^{-2048E}$. The old lower tail already has bound $2^{-2048E-2\mathcal W_i}$ and the upper tail is integral at level $2048E$. Thus even allowing both low contributions at every step, $O(\log h)$ steps meet level $1800E$. The fixed number of whole descents in 20258–20277 gives level $1000E$. Individual old scalar shifts at each descent are polynomial multiples of $e$, and the dyadic denominator of a sum divides the largest required power of two. The logarithm of the count of all terms set aside is $V^{o(1)}=o(E)$. Subadditivity of rank costs twice this quantity in value. Taking a smaller positive $d_*$ covers that sum.

The constant $a$ of input 2 is below $.001$. Choose rational $0<\epsilon<a/10$, then $c$ above the basic overhead exponents and their fixed combined costs, then $K>100c$ large enough for both inputs, and $A>10c$ sufficiently large. This $c$ is local to the controller, distinct from the precision rate in the preceding paragraph. The load-compression structural factors at 18896–18919 and the powers in the plan bounds at 19092–19115 are independent of the precision constants. The order at 18945–18965 permits the rate, block length and size threshold to depend on the final precision multiple. This matters because only **after** the accelerator gap is available do we choose a fixed negative power of two $\sigma$ with
$$
 \lambda=\sigma e<E/100,\qquad 2\lambda<d_*E/4,\qquad
 p_w=16\lambda/T,\qquad 2p+p_w<P.
$$
One may shrink the gap to a positive rational first. Write
$$
 D=e h^{-K+c},\qquad B_0=e h^{-K+10c},\qquad m=e h^{-K+20c}.
$$
These are the advice, total auxiliary output and step limits, respectively. Here $B_0$ is unrelated to the dyadic denominator exponent below. We have $m=o(E)$ and $2p+p_w+B_0/T<P$ eventually. All requisite lengths and per-factor lengths of the form $2^{h+O(b^4+(K+A+c)b+1)}$ are divisible by $H$, hence by $Q=H/U_0$ where $U_0=2^{\lfloor .05 b\rfloor}$. Also $H\mid T$ eventually. In particular no power-of-two rounding of a rail fraction is needed.

## ER-D03. The first error estimate and the allocation of multiplicities

Use the memory convention in 18334–18363 and 20316–20339. Decompose instructions into accesses, including the reads of program and input data. Each record contains address, chronological index, old and new data. Require the result of a read to equal the old value, fix all unused fields, and force the initial value at first access to an address. Adjacent records in address-time order then determine every old value. The transition check in chronological order enforces the processor semantics with those values. This is an induction on the ordered records, followed by an induction on processor steps. Distinct times resolve ties in sorting. Halt tails, unused guesses and deterministic internal Boolean gates have exactly one completion. Each accepting guess history contributes its sign once. A rejected history contributes zero. At an instruction which guesses there is one history per value of the guessed fields, including if the result is later erased.

A universal factor can read $h^2$ program bits among its $P$ pins. Arithmetic on $128h$-bit words and a bounded interpreter need only $h^{O(1)}$ gates per step, including the bitonic memory check amortized over all steps, since the trace clock and addresses have $O(h)$ bits. To see the sorting claim in 4104–4112, test at any threshold. A bitonic list has its ones in a cyclic interval. Comparing across the half-period places all ones in the upper half if they number at most half, and all zeros in the lower half otherwise. The remaining mixed half again has the interval property. Merge recursively on both halves. Sorting by merging oppositely sorted halves therefore uses $O(\log^2 L)$ layers for power-of-two length $L$. Each layer pairs indices by XOR with one bit. The extension to a padded length fixes the sentinel records. Taking $L_{\rm fac}=\lfloor V/h^{c_1}\rfloor$ with $c_1<c$ above these fixed overhead powers gives size at most $V$, including all inputs because $P=V/h^A$ with $A>10c$. These gates and the acceleration of this universal factor are fixed before the program pins are supplied.

Let $\mathcal U$ be the product of the $T$ identical universal factors, and $\widehat{\mathcal U}$ its acceleration including the descriptor sum. For $r=(r^-,r^+)$ and a controller $u$ with advice $Y$ independent of $u$, let $D_u$ consist of all selectors $d$ of length $\le m$ passing the deterministic capped run and the output format checks of 20357–20376. The selector length is part of the input. The output supplies $j_d$, its $B_0$ auxiliary bits, two lists of interval destinations and $\ell_d$. Check all counts and the assignment of every interval exactly once. Let $\pi_d$ denote the resulting rail permutation, acting separately at each terminal, and $b(u,d,w)$ the remaining pins after inserting two copies of $w$ padded to $\lambda$, then zeros, and routing them. Thus
$$
 Z(u)(r)=\sum_{d\in D_u}\ \sum_{w\in\{0,1\}^{\ell_d}}
          2^{j_d}\mathcal U(\pi_dr,b(u,d,w)).
$$
Replace $\mathcal U$ by $\widehat{\mathcal U}$ in this formula for $\widehat Z$. Rerouting is independent of $r$ for fixed $d$ and commutes with taking rank at the two terminals. Multiplying by the dyadic scalar preserves rank. This calculation requires the acceleration estimate separately for each fixing of **all** nonrail pins, including the program and $w$.

The number of choices in the displayed sum is at most $(2^{m+1}-1)2^\lambda$. The following estimates give (F.10) directly from input 1.
* Since $|j_d|\le100E$, each high term after scaling belongs to $2^{900E}\mathbb Z$. Every sum of such terms has the same divisibility.
* Each low term is at most $2^{-900E}$ in absolute value. The sum is at most $2^{-900E+m+1+\lambda}\le2^{-100E}$.
* If $C$ denotes the sum of the scaled and permuted dyadic matrices, then
$$
 2\log\operatorname{rank} C
 \le (2-d_*)E+2(m+1+\lambda)
 \le (2-d_*/2)E .
$$
Here $2(m+1)\le d_*E/4$ eventually. A common denominator exponent $B_1$ is at most the old uniform bound plus $100E$, still $e h^{O(1)}$. The same inequalities apply when the selector sum is empty.

In particular $Z(u)-\widehat Z(u)=C+G_1+L_1$ with $G_1$ integral at level $100E$ and $|L_1|\le2^{-100E}$ entrywise, for **every** program of the prescribed length. The descriptor multiplicity is already in input 1 and must not be counted a second time as a choice in this rank estimate.

## ER-D04. A single graph, aligned intervals and the controls

At 18488–18490 read the interval of a base leg as the lanes with fixed upper $\log U_0$ bits, numbered starting at zero. This is explicit at PS 21518–21522. All applications have this property. Grouping the low $w=2^{\lfloor .25\log h\rfloor}$ replicas first leaves exactly one low coset per such interval with its high index fixed. Shearing the low bits by a translation depending on the high bits preserves that coset as a whole. The final port rule at 19052–19063 therefore sends the two external ends of an interval on one base to the same task. An arbitrary sliding interval could overlap two cosets. The first application at 19257–19284 lays out entire arrays of lanes. The last one uses the same aligned subdivision on both ends of every rail.

Here is a direct check of the placement in 20407–20470.

* For a power-of-two order $n_0>1$, a union of $d'$ matchings hits every pair of opposite sets of size $\lceil n_0/8\rceil$ for an absolute $d'$. Sampling without replacement bounds the probability of missing a fixed pair by $(7/8)^{d'n_0/8}$. The union bound has factor at most $4^{n_0}$. A greedy maximal matching on the chosen inputs and outputs leaves equal numbers, each strictly below $\lceil n_0/8\rceil$. At $K'=n_0/2$ the compaction at 19931–19964 has $m'=2K'$ candidates and allows $K'/2$ active slots, enough for both leftover sets. In its reserve the union bound for $j\le\Delta K'$ is $(C''(j/K')^3)^j$ since two binomial factors of orders $j,4j$ cost $(K'/j)^{5j}$ up to a constant to the $j$, and eight choices gain $(j/K')^{8j}$. Take $\Delta$ small enough that the sum is below $1/2$. Degree one in the remaining incidence list follows from $8j$ incidences at more than $4j$ targets. Fixed-order deletion gives a deterministic assignment. Small orders use complete graphs. Recursing on $n_0/2$ and reversing the output assignment costs linear total size and planning time given the chosen graphs. The freedom of the matching is used here. All unselected signals have prescribed masks, and selected data have one extension.
* At a binary split with $N$ incoming bundles, each destination half requires $N U_0/2$ intervals and $N/2$ is integral. Consecutive selected ranks in one bundle have distinct residues modulo $U_0$, so moving to those residues is a partial permutation extendible in order. The two-regular bipartite graph at 20283–20293 decomposes into even cycles, including doubled edges. Alternating colors sends one edge per pair to each half network. Recursion yields the desired permutation of intervals in $O(1+\log U_0)$ layers of one-bit partner switches. At every residue there are now exactly $N/2$ selected bundles for that half. Use one fixed across-bundle topology at every residue with settings varying by residue to connect to the $N/2$ output bundles. An interval ends at its destination, with its final order computed by following its label. The two terminal directions use identical switches. The first input fanout and erasure of the unselected copy are deterministic, so they add no summation multiplicity.
* In a **sparse control bundle** reserve the lane of low offset zero in **each** aligned $Q$-interval, and prescribe all other lanes to be zero. This allows $U_0$ independent switch settings per bundle. To broadcast a bit, take OR with its translate by each of the $\log Q$ low coordinate vectors in turn. After $i$ steps its possible support is precisely the first $2^i$ slots in that interval. Translation of a high bit switches intervals. In the final transpose, if the chosen row bit and lane bit agree take the old slot. Otherwise take the slot with both bits flipped. This swaps the two address bits, leaving all others unchanged. Iteration yields the transpose on every $H$ by $H$ block, with the selection computable from the row and lane. The split depth is $\log T=(\log h)^4$. This gives $O(e\operatorname{polylog}h)$ gates and $O((e/Q)\operatorname{polylog}h)$ actual controls, with $(e/H)h^{O(1)}$ basic planning work.

The packing convention matters at 20483–20486 and PS 23525–23528. Reserving an entire $H$-bundle for **each** independent interval control would incur an extra factor of $U_0$, which need not fit the available $h^{2\epsilon}$ since $2\epsilon<.05$. The per-interval convention follows from 20449–20454. For clarity one can write “In every control bundle, retain one designated bit in each aligned interval and prescribe every other position to be zero locally.” At the compressor interface expose full bundles with these zero positions specified on input. At evaluation supply the prescribed zeros locally also on the **compressed** network. This avoids relying on any approximation to implement an exact pin constraint and costs no extra communication.

## ER-D05. Which choices remain exterior and the second error bound

Use $\delta_{a,x}\delta_{b,y}$ on each rail at its single four-leg base. This leaves $a$ and $b$ independent while copying them to their separate continuations. The $p_wT=16\lambda$ shared positions have an activity mask by interval, determined by $\ell_d$. Sum an active bit once, require each inactive bit to be zero, and copy the result at offset $\lambda$. Thus even the assignment with all active bits zero occurs once. Every other shared position is fixed at zero. In particular no selector chooses a value of this string as part of the exterior map.

At a fixed exponent $|j_0|\le V^4$ define
$$
 \mathcal D_{u,j_0}=\{(d,\theta):d\in D_u,\,
 \theta\text{ accepted},\ j_d+j(\theta)=j_0\},\qquad
 (\mathcal L_{u,j_0}A)(r)=
 \sum_{(d,\theta)\in\mathcal D_{u,j_0}} A(r,b_{u,d,\theta}).
$$
Here $b_{u,d,\theta}$ is the auxiliary program data, accelerator settings, routing and activity controls, including the specified zero slots. The side computation computes this list from the accepted pair. Its validity is independent of the rail values. The bound on $j_0$ follows from $V^3+100E\le V^4$. Coincident pin lists contribute once per **pair**, including repeated copies of the same entry in a linear map. Writing $A_0$ for the unweighted main graph, direct expansion of its deterministic routing, masked shared bits and accelerated contraction gives
$$
 \widehat Z(u)=\sum_{|j_0|\le V^4} 2^{j_0}\mathcal L_{u,j_0} A_0 .
$$
The exponent setting itself has $O(h)$ bits. Each map sums at most $2^{m+1+V^{o(1)}}$ terms. Including $w$ outside would add up to $\lambda$ to the logarithm, too large for the following use of compression.

The graph size bound is $S=H\lceil e h^{2\epsilon}/H\rceil$, $s=S/H$. Indeed the accelerator fits $e h^\epsilon$, and the router, transpose, masks, copying and four-leg bases take only $e\operatorname{polylog}h$. All displacements are binary translations. The initial tables are uniform or basic computable from lane and base. The auxiliary and descriptor settings have full bundle order, padding if needed, and total nonzero-slot capacity $B_0+V^{o(1)}$ before the sparse controls. The advice $Y$ consists of graph description, router advice, bundle orders and control locations, descriptor circuits and compressor data. This costs $s h^{O(1)}+V^{o(1)}\le D$ bits because $s=O(e h^{-K+2\epsilon})$ and $c$ dominates the combined basic overheads with slack. The universal program pins were open when forming this graph. The compressor uses the old exponent, the graph and a **bound** on the size of the exterior sums. It requires no advice containing accepted pairs or evaluating $\mathcal L_{u,j_0}$ as a function of $u$.

Set
$$
 N=\lceil\log(256 C_S S/\lambda)\rceil,\qquad
 X_*=2^{-N}C_S S,\qquad z=20E .
$$
Since $\log(S/\lambda)=2\epsilon\log h+O_\sigma(1)$ and $2\epsilon<a$, eventually $1\le N\le a\log h$. We have
$$
 \lambda/512<X_*\le\lambda/256,\quad
 s\ge V^{.9},\quad S\le V^{1.2},\quad
 h\le z\le(10240/(128\sigma))X_* .
$$
The last constant follows from $E=e/128$ and $\lambda=\sigma e$. In particular $m+1+V^{o(1)}=o(X_*)$. The old exterior maps therefore meet the hypotheses of input 2.

The accounting behind the unsigned path bound at 18929–18975 and 18977–19115 deserves care. Each retained histogram fixes the output widths and the scalar shift. An ordered sequence of template terms occurs once in its local sum, including its index when two terms coincide. The deterministic equality checks and padding at 18445–18461 introduce no multinomial factor. The integer entry $t$ of a resulting local table equals
$$
 \sum_i 2^i\operatorname{sgn}(t)\operatorname{bit}_i(|t|).
$$
Choose one level for the table, and add $i$ just once to the exterior exponent. The dictionary evaluates that ternary entry, with every local sum underneath it already taken. A nonzero answer contributes exactly one sign. Given the histogram and level choices, all reports at a phase are checked against reconstructed data, including every alternative tested before the selected layout. Induction over the phases forces each report, copy, order and unused slot. Thus the active fields cost at most $X_*$ free bits, the cuts at most $S h^{-.03}$ and the history choices $O((S/2^{\lfloor .25\log h\rfloor})\log^2 h)$ bits, with constants depending on the fixed menu. Both latter bounds are $o(X_*)$. The exterior choices still cost $o(X_*)$. This is a bound on surviving signed paths counted **without cancellation**, irrespective of the scalar. Metadata communication in (F.1) does not make its deterministic copies into fresh guesses. There is no additional factor from unscaled powers of two.

With $v=(j_0,\xi,\tau_1)$ as in 20556–20560, let $N'_v$ be the resulting unweighted task network. Its weights are integral. Before the final truncation, the compressor gives a sum of $2^{j'_v}\mathcal L_{u,j_0}N'_v$ within level $20E$ of $\widehat Z(u)$. Here $j'_v$ **already includes** the old exponent and digit shifts. The sum over $j'_v\ge20E$ is an integral multiple of $2^{20E}$. The sum over $j'_v<-30E$ has absolute value at most
$$
 2^{-30E+X_*+o(X_*)}\le2^{-21E}
$$
because $X_*/E\le1/25600$. Consequently
$$
 F(u)=\sum_{v:\,-30E\le j'_v<20E}2^{j'_v}\mathcal L_{u,j_0}N'_v,\qquad
 F(u)-\widehat Z(u)=G_2+L_2 ,
$$
where $G_2\in2^{20E}\mathbb Z$ and $|L_2|\le2^{-20E}+2^{-21E}\le2^{-19E}$ entrywise. This proves (F.11) with the required lower exponent and divisibility. There is no extra multiplication by $2^{j_0}$ after the compression.

## ER-D06. Side computation and public plan

At 20520–20530 and 20555–20624 the side computation guesses one old pair, with lengths and prescribed zero tails, and verifies acceptance, legality, descriptor settings, assignments, and the exponent equality. Use a deterministic verifier of the acceptance predicate which emits a positive sign. Program execution in the predicate is capped at $m$ steps. This verifier can take $m h^{O(1)}$ steps. In particular $B_0+V^{o(1)}+(e/Q)\operatorname{polylog}h=o(m)$ and dense nonrail outputs and sparse control outputs have such lengths. Zero positions are known locally. This verifier does not scan the length-$\lambda$ string. It constructs controls from the interval counts and labels.

Fix one public power of two of order $m h^{O(1)}$ for the trace length, including initialization and trailing reads, with enough slack to cover the fixed interpreter. Write $Y,u,j_0$ and the parameters into prescribed rows from a zero initial memory. Allocate guess rows for the canonical old $d,\theta$, accepting only valid codes and forcing all unused slots. Reserve the final prescribed rows for output, one bit per row. Both acceptance and all delivered bits are checked. By ER-D03, one valid pair gives one such trace. If two pairs produce the same $b$ they still differ in their guess rows.

Split into tiles of $t'=2^{\lfloor .4h\rfloor}$ rows. An XOR partner displacement in the sort operates inside a tile or takes every row in a tile to the same offset in one partner tile. In the latter case send the ordered input records in both directions. Require each outgoing copy to equal its transmitter's data and compute each compared output by the fixed comparator rule. The adjacent chronological checks and final adjacent sorted checks at tile ends use the same convention. Induct over the layers. There is exactly one completion on the tile messages per consistent trace. The instructions for initial constants list only the rows that write them, so they occupy $D h^{O(1)}$ bits **in total** and $t'h^{O(1)}$ per tile. No copy of the whole input is required at each tile. There are $V^{.6+o(1)}\le V^{.7}$ tiles and $O(h^2)$ sort layers. Work, temporary descriptions and incident traffic per tile cost $t'h^{O(1)}$.

Each dense output is sent once in interval order. A break in its transmission is an interval boundary or a tile boundary. Thus the number of pieces is bounded by the sum of the two counts. Designated control bits can be sent individually. The dense interval count is at most $4S/Q=O(e h^{-K+2\epsilon+.05})$, and the sparse count is at most $(e/Q)\operatorname{polylog}h$. Each is within $D h^{O(1)}$. For $v$ use the global reports $\xi$ and one block's description $\tau_1$ of 19005–19020. These specify a plan with fixed headers and port **lengths**, even though some task checks can later fail. The total code and generation work for the two kinds of tasks is $D h^{O(1)}$, and the compressed setting itself fits $D$. The bounds on ports, lengths, public sums, exponents, and work caps can all be checked before issuing a plan. Scan lengths and reject out-of-range records before allocating or following them. An inconsistent guessed report cannot create additional successful paths, by the phase check in ER-D05.

Main message lengths counted once sum to at most
$$
 X_*+S h^{-.01}<\lambda/128 ,
$$
since $2\epsilon<.01$ and $\sigma$ is fixed. Side messages including deliveries cost $m h^{O(1)}=o(\lambda)$, giving at most $\lambda/64$ in all. Total work is $S h^{O(1)}$. Individual work caps of types $H h^{O(1)}$ and $t'h^{O(1)}$ fit $V^{.5}$. All these tests may be imposed on issued plans. Subsequent failed task checks contribute zero, so the public bounds apply even on paths where local checks fail. In particular they cannot be justified merely by the work of accepting traces.

## ER-D07. Exact rail capacity, shared strings and timing

At 20626–20707 each task is given four coordinates, for work, **pairs** of rail pins, incident message bits and auxiliary instructions. Count both ends of a self-message. The description includes at least one unit per task and $O(h)$ bits for each message or rail-interval port. Every individual coordinate fits $O(V^{.6})$. For each coordinate distinguish zero and bins $[(1+\rho)^j,(1+\rho)^{j+1})$ with $j\ge0$ and fixed rational $0<\rho<1$. Positive integers at most $O(V^{.6})$ need $O_\rho(h)$ bins and rational endpoints of $O_\rho(h)$ bits. There are only $h^{O(1)}$ joint bins since there are four coordinates. Cycling assignments within a bin gives two factors counts differing by at most one task. Pair their tasks within that bin. Each paired coordinate differs by at most $\rho$ times its smaller value, and the unpaired task costs $O(V^{.6})$. For a fixed factor compare to each other factor, bounding each paired difference by $\rho$ times the other factor's coordinate. Average over that second factor, then sum over bins. The resulting deviation of each coordinate from its own average $\bar z$ is at most $\rho\bar z+V^{.7}$.

The average rail count is $p$. Each count and $p$ are multiples of $Q$. Reassign one whole interval from a factor with surplus to one with deficit until all counts are $p$. Keep the original task where it is. Both bits of a moved rail are now supplied by messages from their new location to this task, checked against its new factor's input pins. A factor need only send or receive in this reassignment, and the number of additional incident bits at any factor is at most $2(\rho p+V^{.7})$. For example choose $0<\rho<\min(1,2\sigma)$. Then $2\rho p<\sigma P/32=\lambda/(32T)$ and $2V^{.7}<\lambda/(32T)$ eventually. Prior incident message bits averaged at most $\lambda/(32T)$ by ER-D06. Thus even their maximum after reassignment is at most
$$
 (1+\rho)\lambda/(32T)+V^{.7}+\lambda/(16T)\le\lambda/T.
$$
This accounts for both ends of moved pairs without moving the tasks again.

Order all actual strings by ordered pair of factors, including self-pairs. Concatenate within each such pair with fixed boundaries and a checked zero tail of length less than $Q$. Every original message was counted twice in incidence, so the resulting total length $\ell$ and each new incident count satisfy
$$
 \ell\le\lambda/2+T^2Q\le\lambda,\qquad
 \lambda/T+2TQ\le2\lambda/T<p_w .
$$
Both inequalities follow from $T^2 Q/\lambda=o(1)$. Send the first copy of each slice of $w$ to the first factor and the second to the second. Give the remaining zero intervals to fill each count exactly, possible because both the available and residual positions number $Tp_w-2\ell$ and every count is a multiple of $Q$. Padding **inside** $\ell$ must be checked by the factors, since such positions are included in the summation over $w$. Padding **outside** $\ell$ is fixed by the controller interface. This yields exactly one $w$ per shared message assignment.

The controller tracks the router's final order for the plan, writing offsets and lengths. Intersecting a message partition with the interval partition introduces at most their combined number of pieces, and extra rail transfers need only $O(P/Q)$ ports per factor. The descriptor and work cap comparisons can be made concrete by enlarging $c$ initially to absorb fixed sums of basic exponents with room for the displayed small powers. The instruction-to-cap ratios, up to fixed factors, then satisfy
$$
 \frac{(D/T)h^c}{B_0/T}=h^{-8c},\qquad
 \frac{(P/Q)h^c}{B_0/T}\le h^{.05-9c},\qquad
 \frac{V^{.8}}{B_0/T}=V^{-.2}h^{A+K-10c}.
$$
All go to zero. The common code and dictionary of size $V^{o(1)}$ can be copied once to each factor and accessed read-only there. The aggregate $T V^{o(1)}$ still fits the controller budget. Using $S/T=O(P h^{2\epsilon})$, the ratio of $((S/T)+P)h^c$ to $L_{\rm fac}$ is $O(h^{2\epsilon+c+c_1-A})=o(1)$, and $V^{.8}/L_{\rm fac}=o(1)$. This includes gathering, transfer checks, padding, sign multiplication and interpretation. Thus no accepting computation is lost to the individual clock. For the controller, $e/Q\le D$, $T^2=o(D)$ and
$$
 (D h^c+B_0h^c)/m=h^{-18c}+h^{-9c}=o(1).
$$
Scanning headers, sorting records, checking counts, determining destinations and writing pins all have basic costs per record. The length of a selector is available as input, so a selector too long for either canonical branch can be rejected without scanning $m$ bits. The side verifier has its own larger public cap $m h^{O(1)}$. There is no demand for the controller to execute that verifier in $m$ steps.

## ER-D08. Exact simulation and signs

For a fixed kept setting $v$, give the controller one branch bit followed by the unique encoding of $v$. The length including the branch is at most $D+1\le m$. Reject alternative encodings, noncanonical padding, wrong lengths and public plan failures. The allowed controller output exponent is $j'_v$, in $[-30E,20E)\subset[-100E,100E]$.

At fixed $r$, expand the sum over $w$ and the product of the $T$ universal signed counts. There is a weight-preserving bijection between surviving histories and the following finite data.

1. Choose an old $(d,\theta)\in\mathcal D_{u,j_0}$, using its canonical rows in the side trace. Here $d$ need not equal the selector requesting $v$.
2. At the prescribed pins $r,b_{u,d,\theta}$ choose a surviving history of the **unscaled** main task network $N'_v$, including its own shared field choices.
3. Use the uniquely determined side messages, pin deliveries, rail transfers and prescribed zero slots. Concatenate in the fixed order of ER-D07 to obtain $w$. For each factor, the local histories with these inputs determine exactly one universal trace after deterministic checking and padding.

Conversely, a surviving collection of universal traces decodes by the header and port checks to the same data. The two copies supplied from one $w$ enforce agreement even for self-pairs, the sorted trace recovers the old guess rows, and all public and private checks force the corresponding main history. Distinct old pairs giving the same pins remain distinct. The side verifier, equality and padding checks contribute $+1$, and all remaining signs multiply exactly as in $N'_v$. The exponent is attached only once, outside the factor product. Thus this branch contributes
$$
 2^{j'_v}\sum_{(d,\theta)\in\mathcal D_{u,j_0}}
       N'_v(r,b_{u,d,\theta})
 =2^{j'_v}(\mathcal L_{u,j_0}N'_v)(r).
$$
Vanishing terms from failed local checks require no extra branch decision.

For the identity branch give exactly one selector legal assignments, zero exponent and $\ell=0$. Each programmed factor compares its own paired rail bits. The two ends were permuted together, so this gives $I_n$ with sign $+1$. Every symbol needed to build the plan can be produced by a fixed finite program with its own code as an **input** parameter. To obtain the initialization checks for that code, copy the supplied $h^2$ bits to the instructions for their rows. Generating the plan never simulates the program whose behavior the rows will verify. Complete the program first, pad it and supply the same padded code as its read-only argument $u$. This costs $O(h^2)$ extra steps. There is no infinite descent through interpreters and no test for the correctness of arbitrary programs.

Summing the branches proves $Z(u)=I_n+F(u)$ exactly for this one $u$. Both error inequalities apply to it since their bounds and the choice of $Y$ were independent of its bits. This verifies the multiplicities and sign at 20709–20758.

## ER-D09. Determinant and variable lengths

From ER-D03, ER-D05 and ER-D08, with the order of subtraction fixed,
$$
 I_n=(Z-\widehat Z)-(F-\widehat Z)
     =C+(G_1-G_2)+(L_1-L_2)=C+G+L .
$$
The matrix $C$ is unchanged. We have
$$
 2^{B_1}C\text{ integral},\quad B_1\le e h^{O(1)},\quad
 G\in 2^{20E}\mathbb Z^{n\times n},\quad
 |L_{ij}|\le2^{-100E}+2^{-19E}\le2^{-18E}.
$$
This recovers §P1 lines 4337–4344. Even if one had used real names for the small errors, $L=I_n-C-G$ is dyadic. The absolute row sums of $L$ are bounded by $2^{-17E}$. Choosing a largest coordinate of a nonzero kernel vector would contradict this bound, so $I_n-L$ is invertible. The product of its absolute row sums dominates the sum of the absolute values of its permutation terms. In particular
$$
 0<|\det(C+G)|\le(1+2^{-17E})^n<2^n .
$$
Expand by rows, and write $r=\operatorname{rank}_{\mathbb Q} C$. A choice of more than $r$ rows from $C$ gives a zero determinant. A choice of $i\le r$ such rows gives a member of $2^{20E(n-i)-B_1i}\mathbb Z$, also when that exponent is negative. These dyadic subgroups are nested. Thus
$$
 20E(n-r)-B_1 r<n,\qquad
 r>\frac{20E-1}{20E+B_1}\,2^E .
$$
In particular $r>0$, and $B_1/E\le128h^{O(1)}$ implies $\log r>E-O(\log h)$. But (F.10) gives $\log r\le(1-d_*/4)E$. This contradiction uses $d_*$ fixed and $E=2^{h+o(h)}$. It uses no limit operation on growing matrices.

The following gives an arithmetic reading of these implications for arbitrary internal integers in §2, including the uniformity concern of ER-F07.

* Fix the prior arithmetic tables and their finite parameters. A program, advice list, descriptor, trace, task, assignment and matrix is a number code of a finite array with dimensions or bit lengths in its header. Codes representing variable-length binary strings distinguish length explicitly, including the empty string. Use bounded decoding and specify a single format predicate, with rejection on malformed data. All tables needed by a timed operation are pre-existing finite data. In particular $Y$ and the dictionary are chosen before the self-application. A program does not query an arbitrary set for truth.
* Expand any sum over bounded strings into a loop over lengths and the corresponding integer intervals, with all-zero padding in unused fixed capacity. For instance all selectors of length at most $m$ may be indexed by $1,\ldots,2^{m+1}-1$ after prefixing their leading one. Existence of a list of choices for the entries of a finite matrix follows by induction on its length with a fixed arithmetic witness predicate. Dyadic sums may be cleared by the maximum denominator exponent in the finite list. Equalities of contractions, product expansion, signed path counts and the bounds on exponents are then identities or inequalities of integers.
* The induction assertions for traces state correctness and uniqueness of the prefix through a numbered access or sorting layer for every input code of the given length. Those for the router state the destination prefix, the exact counts and the permutation of interval labels after the current split. Those for the public plans assert correctness of the accumulated report list up to the current phase, conditional on the earlier successful comparisons. These are numerical predicates relative to the same input tables. Recursion on half-sizes, deletion of slots, number of phases, layers and assignment moves has a numerical decreasing argument. The inductions on determinant rows and row choices quantify only over finite matrix codes. None of these predicates quantifies over a tower of new tables of height given by a length parameter.
* Choice of a bounded-degree graph from a finite probability argument can be by first successful list of permutations. The claimed properties are checked by bounded enumeration of subsets. Choosing the graph need not run within the router's planning time. Choosing a fixed cap or rational slack from a strict inequality precedes the timed computations. For $h=2^b$, every comparison of a fixed power of $b$ with $2^{\eta b}$ for rational $\eta>0$ is eventual by the ratio of consecutive terms, bounded strictly below one for $b$ sufficiently large. This proves $b^4=o(h)$ and all the absorptions of fixed basic powers used above, with the constants as numerical parameters. Where $2^{\eta E}$ occurs, one can clear the denominator of $\eta$ first. The resulting statements hold uniformly above arithmetically chosen thresholds.
* The recursion depth in the earlier descent may depend on $A,a,\kappa$. Its loop tests, term and descriptor bounds and message rules are the same finite predicates at every stage. To justify a variable number of steps it suffices to record the successive stage codes with the estimates on their sizes, precision, and accumulated rank deficit. No assertion of reflection for an arbitrary formula code occurs. This is consistent with the fixed table order in PS lines 3720 onward. The rank and determinant contradiction above uses no external totality or recursion theorem.

## ER-D10. Source corrections, downstream use and verdict

For the earlier input calculations I recommend the following readings of the candidate in accordance with PS v1.23.0.

1. At 4286–4287 specify $p=P/128$ as in 18321 and PS 2297. There is no strictly intermediate power of two between $1/128$ and $1/64$.
2. At 18488–18490 impose the aligned interval convention of PS 21518–21522. Use one control bit per such interval at 20483–20486 as proved in ER-D04.
3. At 18789–18790 write the natural exponential as $\exp$ to distinguish it from $e=TP$.
4. At 20077–20078 a comparison of a **sum** of fractional powers with an integer requires more than clearing one exponent. Use PS 23109–23120. For a common denominator $q$ clear negative powers and evaluate an integer polynomial at the unique positive root of $X^q-h$. Equality follows by checking whether the polynomial gcd with $X^q-h$ has that positive root. A real-root isolation test suffices. Alternatively, the divisor is square-free, has no zero root and has at most one positive root, so its signs at zero and a sufficiently large positive integer detect that root. In the unequal case interval bisection decides the sign by continuity and positive separation. This occurs before the timed computation. The ceiling of a single power in the last graph size has a direct integer test.

The application in `prices.tex` uses the intermediate conclusions of PS §§4 and 21. The diagonal contradiction supplies existence of the rational modular plane (PS 2367–2374). The blocked extension, shrinking and minimization at 2376–2392 give the common $H_E$. The further height obstruction (P.4), attainment after (P.6), inequality (P.7), shared-bit improvement and cut formula (P.8) are additional inputs to `pc:finite`. At charge one, multiplying by $m$ copies of a menu of $k$ binary labels contributes $mk(\log 2)/2$ at infinity after the normalized degrees are summed, canceling the right side of `pc:bit` exactly. No unscaled factor of two from the rail argument enters this application. I see no need to duplicate the controller in `prices.tex` when citing the indicated version of PS. The hidden-square derivation of (P.4) and the underlying geometric estimates remain separate proof obligations from this check.

**Verdict.** With the stated aligned-interval and power-comparison conventions, the signed calculation yields (F.10), (F.11) and $Z=I+F$ at one common controller. The low exponents, high divisibility, rank deficit, matrix dimensions, public caps and arithmetic inductions suffice for the contradiction. I found no remaining gap in this implication given the preceding compressor and acceleration estimates. This is a paper check of that application alone.

## ER-D11. Coincidence tests and the inverse witness map

This supplement responds to [the F1 trace audit](../../notes/principia-f1-trace-audit.md), revision `d7efac95ed44e7b3d1ea57ad5ecda593cd3d77bf`, SHA-256 `0219b2f4dc61685f130dc11bb8c462d4b425daae1acd6b7f38b1aed51b2f6a67`. ER-D01–10 above had digest `0112f373fb12396b2407db2ec20f63ea1f68a033c728225b02a15d3f82544caf` before this supplement. The companion [compression calculation](seed-compression.md) addresses the pre-scalar integrality and unsigned count from the wire substitutions through canonical plans. Here I make explicit the witness restrictions and dimension checks at its two uses.

Fix $u,v=(j_0,\xi,\tau_1),r$. Let $Q_v(r,b;\alpha)\in\{-1,0,1\}$ be the product of local output signs with rejection giving zero, for one assignment $\alpha$ of **all** internal choices in the unweighted task network with its canonical unused slots. Then the coefficient of $2^{j'_v}$ actually implemented at this selector is
$$
 \sum_b \underbrace{\#\{(d,\theta)\in\mathcal D_{u,j_0}:
                              b_{u,d,\theta}=b\}}_{\mu_{u,j_0}(b)}
               \sum_\alpha Q_v(r,b;\alpha).
$$
This is an integer. The braces count a **list of preimages** before projection to $b$. Neither the coefficient nor its absolute path count uses the cardinality of the image of the map to $b$. In particular two old pairs with identical outputs in the same bucket and one main assignment of sign $-1$ yield $-2$. Two assignments of opposite sign at those pins yield zero with four unsigned paths. Two pairs at different buckets never contribute together at that fixed $v$. A guessed exponent unequal to the sum verified in the trace gives zero even if its pins would otherwise agree. Two different selectors such as the strings $1$ and $10$ may have identical padded bits. Their stored lengths differ. Conversely one unused unconstrained guess in a single valid trace would double its contribution. Every guessed bit belongs either to $d,\theta,\alpha$ and a prescribed transmission, or to a checked deterministic value or forced tail.

For completeness an inverse to the forgetful map can be specified locally. The old pair fixes the initial rows, the deterministic run and its terminal register. Model an attempt outside the address or clock range as rejection. Alternatively represent each accessed $128h$-bit address by a sparse trie path, allocating at most $128h$ nodes per access with the zero value on absent keys, as in AT 5158–5159. This preserves valid histories within the basic verifier overhead. Each chronological read and write now has a unique tuple (address, row number, old value, new value). A bitonic layer sends the old tuple at each port, and retains either that tuple or its partner according to the comparison prescribed at the layer and position. On crossing a tile boundary both transmissions are ordered by the common within-tile index. Every continuation tuple is therefore determined. Conversely the chronological and sorted equalities force precisely these tuples by induction over the rows, independently at each address and then in processor order. At the end, check the final reads, including the predetermined list of sparse positions. The selected $b$ is therefore forced. The main history $\alpha$ fixes the shared fields in the task network. These, the forced tile transmissions, the fixed pin deliveries and the moved rail coordinates at $r$ fill disjoint known segments of the new string $w$, with zero padding checked also within its length. An endpoint at the same factor as its other endpoint uses its own segment occurrence, with both copies forced. At a sender-to-receiver segment both endpoints see that same field. This argument determines a unique complete witness including sign, and restriction recovers the old triple $(d,\theta,\alpha)$.

The old shared word summed inside $A_0$ and the new string encoding transmissions for the simulation of $N'_v$ play different roles. The former has been included in the graph before compression. There is no independent choice of that former word when reconstructing the witness from $\alpha$. The latter runs over a fixed cube for the **current** selector. A moved rail can force part of this latter string for each entry. For (F.10) the sum still runs over the entire fixed cube at every entry. The check forcing the moved bit is inside the elementary program, so one does not multiply a low-rank error matrix by an arbitrary entry-dependent mask after the rank estimate.

## ER-D12. The rail dimension through all interfaces

Use as common exterior labels
$$
  \mathcal R=[T]\times[p],\qquad
  \mathcal R^-\sqcup\mathcal R^+,\qquad
  r^\pm\in\{0,1\}^{\mathcal R}.
$$
The two lists are read in the same lexicographic order, and $|\mathcal R|=E$. The following checks are needed in addition to the total number of pins.

* Each old stage at 19132–19145 has one slot of $P$ pins per elementary factor. The setting permutes slots and initializes nonrail pins. The grouping and lifting at 19257–19322 renumber whole blocks, and the common switches at 20279–20303 act on all $P$ coordinates of a slot. Thus both rail signs of a label participate in the same elementary permutation. The initial compressor preserves the labeled open bits. Tag calls compare only the designated internal data and addresses.
* In the insertion at 20139–20191 each cell starts with exactly $E/r_{\rm cell}$ rail labels, where $r_{\rm cell}$ is the number of cells. A receiving cell assigns its $mN_c$ events injectively to labels belonging to other cells in its group. Several cells may choose one label. In that case one chain in cell order has exactly one occurrence of the two original open bits and one inserted identity per chosen event. Its left exterior bit propagates uniquely to one original pin and its right bit to the other. The original pins are independent. The chain is **open at the original occurrence**, so it does not enforce equality of the two exterior bits at this stage. No additional terminal bit survives. For a chain with $j$ inserted events, its cost is $2L-2j$ by the monotone coordinate order and spacing three. Summing over the $E$ labels subtracts exactly $2r_{\rm cell}mN_c$, even if many chains have multiple events. The $U_i/(2M)$ saving therefore applies to value at separation $2L$ for this same two-terminal matrix. Division by $L$ gives $2\log\operatorname{rank}$ and a deficit of $U_i/(2ML)=\Omega(E)$ as in ER-D02.
* The common main graph at 20472–20496 has two exterior legs at the **same base**, coupled by $\delta_{a,x}\delta_{b,y}$, with their separate internal continuations. Compression treats the open bits as arguments and keeps both copies of any aligned interval together. Under reassignment a whole interval of pairs moves, preserving its within-interval order, and a message returns both coordinates of each moved pair. Thus every rail at every stage is represented exactly once on each side of the same exterior alphabet.
* For a fixed accepted selector the routing is determined by interval destinations and fixed scan orders, independently of $r$ and of the values of $w$. A bit slot destination for a given label is distinct from every other such destination on its side. The router has exactly $p$ pairs per factor and acts by the same permutation on both lists. In particular the relabeling of a matrix has the form $P_- M P_+^{\mathsf T}$ with permutation matrices, which preserves rank. An arbitrary permutation of the $n^2$ **entries** would not suffice. For example, swapping the two entries in the second column of $\left(\begin{smallmatrix}1&1\\0&0\end{smallmatrix}\right)$ gives $I_2$ and changes rank. The router does not permit such separate choices conditional on a bit value. The common ordering on the two terminal lists ensures that testing paired equality gives $I_n$ in the first branch, without needing to permute the second branch afterwards.

These checks identify both errors and the exact identity on the same pair of alphabets. The compression calculation below the graph interface has its own hypotheses, including the finite geometric templates. The field, square and general transfer questions in the trace audit have separate scopes.

