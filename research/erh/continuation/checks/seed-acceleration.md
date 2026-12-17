# The acceleration inside the modular plane argument

## ER-ACC01. Scope, versions and use

I checked the middle of the construction singled out in [ER-09 and ER-F07](../../CHECKS.md) and [ERPR-A4–A5](../../notes/prices.md). The sources are [the ERH manuscript of December 16](../../erh.tex) (ER), [the released Schanuel paper v1.23.0](../../../../releases/v1.23.0/schanuel.tex) (PS), [PS-P11–21](../../../../verification/schanuel/record-price.md) and [PS-P34–37](../../../../verification/schanuel/final-price.md). The corresponding construction in [Arithmetic tensor geometry §§11–14](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3857-L5101) (AT) supplies provenance and a comparison for the implementations. I use the one-dimensional reduction in PS. Except where identified as ER or AT, line numbers below are PS source lines.

| Text checked | SHA-256 |
| --- | --- |
| PS, release source | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` |
| PS, §21, 21327–23815 | `9c999c66ec36076377e760d43438a6ef6211f30c08511c38c5449807e00413ad` |
| PS, 22150–23345 | `6989a9172865b24687b522c048355f9f37aa539a214e1a137d174d554370d8aa` |
| ER, `erh.tex` | `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd` |
| ER, 19118–20303 | `42530953af7b409b032634f8ff929ac9271c2f45d4ee9526a0522da7f7de52e3` |
| ER, `notes/prices.md` | `6f113caeb1829dc9d8411d09f956e9fd5e0d9d9b2c3f0a1c9e41e67cf06793ae` |
| PS, `record-price.md` | `8c0dc25115395e4ee0357a5fb046bafcfcda5aa2734811a4bfbec7cb66b49e08` |
| PS, `final-price.md` | `ac9bb8a373deee665ce41e7c01513c62d640176e121ed5270050c80c6ab0633c` |
| AT, `build/main.tex` | `e2535996d9b9d318fd527f56fff8e0480a20027220c37a196bc02f98a44dee23` |
| [Continuation price module, first pass](../drafts/prices/prices-02.tex) | `88d7a7b576620f526c8ece4609e6cfb16dc586b08986da0b400c5f1cbd1bb3a0` |

I compared complete line intervals with one final newline. A direct difference of the four consecutive subsections gives the following.

| Subsection | PS | ER | Result |
| --- | --- | --- | --- |
| Short computations and exact permutations | 22150–22354 | 19118–19322 | Identical |
| Displacements forced by short links | 22357–22591 | 19325–19559 | Identical |
| One layer of shorter permutation calls | 22594–23091 | 19562–20059 | Identical |
| Assembling the accelerated tensor | 23094–23345 | 20062–20303 | PS 23109–20 expands ER 20077–78 on ceilings |

The explicit application in the first reviewed price module, lines 247–313, is through existence of the plane used to get a single geometric $H_E$, the height obstruction (P.4), (P.7) and the shared-bit gain. The acceleration is used under the **negation** of the modular-plane assertion. It has to work on a universal bounded computation before fixing the program pins. After fixing all nonrail pins its error matrix must have a uniform bound in log rank, a controlled common dyadic denominator and two separate entrywise error bounds. These are the inputs to (F.10), 23429–47. The contradiction from (F.10)–(F.11) is checked in [ER-D02–10](seed-diagonal.md). The geometric and height interfaces are checked in [ER-PC-S02–15](seed-plane.md). Here the incoming results are (F.1) with its work, interval and descriptor assertions, the modular comparison with two errors, the metric midpoint and four-point rules, and the modular line. I recheck their required forms and the implications through the accelerator. This check alone would not establish the height inequality or ERH.

## ER-ACC02. What is fixed in a stage

Use binary logarithms and read $\operatorname{polylog}x$ as a fixed power of $1+\log x$ up to a constant. Lines 21345–21418 and 22152–90 have $h$ a power of two tending to infinity, $V=2^h$, $T=2^{(\log h)^4}$, $H=h^K$, $P=V/h^A$, $p=P/128$, $e=TP$, $E=e/128$. For (F.6) require $\log b=O((\log h)^2)$. A stage has $T/b$ identical blocks of $b$ elementary slots, $b\mid T$, exposing $P$ original pins per slot and setting pins. The descriptor picks settings, permutes elementary labels and supplies an exponent of magnitude at most $V^3$. Its length, public checking and settings together cost $V^{o(1)}$. Different accepting descriptors give separate terms even at coincident settings. The large hardware has fixed topology across all of them. In particular a very large address list computed inside a block cannot be sent to the public descriptor.

At each of the $p$ rail positions use two independent pins until an equality is explicitly inserted. A ternary contraction counts signed assignments. A tag of height $g$ has $n=2^g$ inputs and outputs of width $w(g)=\lceil g^{1+\kappa}\rceil$ and an address of $g$ bits **at each output**. The volume $R=nw$ controls its total number of incidences since $g\le w$. A switchable call at zero has zero data and identity addresses. It still counts towards physical volume.

For compression use the aligned convention 21517–21, PS-P35, stronger than an assertion about intervals starting anywhere. With $U_0=2^{\lfloor .05\log h\rfloor}$ and $Q=H/U_0$, a port interval is one whole low slice, starting at a multiple of $Q$. In (F.6) all $H$ bits at each open base pin are available. The $U_0$ slices per leg are precisely the allowed ones. This also applies to old settings treated as pins. Uniform initial **tables** do not require equal prescribed values on those pins.

## ER-ACC03. Exact sorting and trace multiplicities

For 22192–22250 I checked the lifting recurrence at each binary threshold. With a bottom size $B$ a power of two at least 16, pad to a power of two at least $B$. At a lifting step write the padded length as $L=ku$. The $k$ columns have $u$ entries. After sorting, a cyclic distribution from a single column contributes counts differing by at most one to any two new columns. On sorting the new columns and reading by rows, only the rows between the minimum and maximum counts can be disordered. There are at most $k$ such rows, hence at most $k^2$ positions. Sorting aligned $u$-blocks cannot extend the window. If the window crosses an aligned boundary, $k^2\le u/2$ puts it in a single shifted block, which the next pass sorts. Otherwise the first pass already sorted this threshold. This proves order at all cuts.

For $u=2^v$, $v\ge4$, the next size $2^{\lfloor5v/4\rfloor}$ gives $k\le u^{1/4}$ and $\lfloor5v/4\rfloor/v\ge8/7$. Thus recursion from bottom length $B$ to any larger power of two costs at most a fixed factor per generation and has depth $O(1+\log(1+\log L/\log B))$. The resulting volume bound $O(L(1+\log L/\log B)^C)$ has an absolute exponent $C$. Distinct original positions break ties. Fresh inserted sentinels have distinct labels, ordered beyond the old real or padded positions as appropriate. Position labels need only $O(\log(2L))$ bits. In each short sort, common addresses move **all** fields. Adjacency in the strict total order forces the unique output and all the addresses, including those of equal-valued input words.

Take $g_0=h-(A+10)\log h$ and $n_0=2^{g_0}=P/h^{10}$. There are boundedly many $g_0$-bit fields per $O(h)$-bit record and $\log(2+L)/g_0$ is bounded for $L\le V^3$. This permits $O((L+n_0)h\operatorname{polylog} h)$ size including all tags and fixed permutations. Initial writes of inputs and advice meet prescribed values. Put every access, including instruction reads, in the chronological check with new and old value, and order accesses to a common address by time, subdividing a step with several accesses. The first access takes the prescribed initial value. Each successive old value equals the preceding new one. This reconstructs memory by induction on the trace length. Check processor state, guesses and signs in time order, force all unused guesses and tails, and require acceptance within the cap. Given one computation path, all extra choices are forced. Variable shifts take a controlled shift per offset bit, with out-of-range offsets handled separately. Products on a bounded number of $h/5$-bit chunks use $O(2^{2h/5}\operatorname{poly}(h))$ bits of advice plus boundedly many shifts and additions. Initialization is charged.

## ER-ACC04. Packets and balancing in (F.6)

In 22252–87 the small verifier has $O(L')$ records, each $O(\log h)$ bits for $L'\le h^{O(1)}$. A dictionary query first assembles its key, then reads the key by checked memory operations between a marker with length and an answer. Charge the reread once to key production. The chronological state enforces the remaining scan length and addresses. Take a power of two $t'\asymp h/\log h$ small enough for at most $h/100$ bits in a packet. A length at most $h^{.8}$ plus its delimiters is eventually shorter than $t'$, hence any query starting in the first of two neighboring packets can be fully checked. The packet pair and corresponding packed initialization bits, plus indices of $O(\log h)$ bits, fit a key of length $h/4$. This checks even a query crossing the boundary. The memory order check catches a fabricated key or read.

In each bitonic layer partners differ in one fixed index bit. Hence one packet is processed alone or with precisely one other packet. Layer and packet indices determine the comparison directions. The cost over $O((\log h)^2)$ layers on a padded length at least $t'$ is $O((1+L'/h)\operatorname{polylog} h)$ word operations. Tables for all these predicates and packet outputs cost at most $2^{h/4}\operatorname{poly}(h)\le V^{1/2}$ bits eventually. The $O(h)$-bit answer can be split into boundedly many words. The trace guess is the only extra nondeterminism, with sign parity accumulated deterministically. This is the packing mechanism in AT 3954–86.

For 22289–22354 use $I=T/(bH)$ graph blocks of $H$ old blocks apiece and $s_i=\lceil Y/(IH)\rceil$, $S_i=Hs_i$. As $e\le Y\le V^{1.1}$, one has $s_i\ge bP\ge V^{.9}$, $S=\sum S_i=Y+O(T)\le V^{1.2}$ and $\sum F_i\le e+V^{o(1)}$. The old exterior action picks a single entry and $V^3\le V^4$ for its exponent bound. With $X_0=C_S S$ and $N=\max(1,\min(\lfloor a\log h\rfloor,\lfloor\log(X_0/e)\rfloor))$, the first cutoff gives $X_*\asymp Yh^{-a}$ when dominant, the other $X_*\asymp e$ when dominant. Rounding up to one changes only a fixed factor. Thus $X_*\asymp D=Yh^{-a}+e$, $z=2048E$ lies in the permitted interval for a fixed $c_z$, and $\sum W_i\le X_*+S h^{-.01}=O(D)$.

Append the global report $\xi$ to the descriptor. The local report $\tau_i$ stays a checked guess. Message strings are guessed once and copied to both endpoints. The aligned pieces can be packed by shifts and masks with cost $O((F_i+W_i)/h)$ plus fixed work per endpoint. The independent bound on endpoints and startups by $s_i$ times a basic power of $h$ is needed here. Take $K$ larger than that exponent plus $1.04$. This absorbs that cost and the $O(V^{.6})$ table initialization in $S_i h^{-1-.04}$. Packet verification and public planning then fit the rounded caps
$$
 L_i=O((F_i+W_i+S_i h^{-.04})h^{-1}\operatorname{polylog}h),\qquad
 \sum_i L_i\le L_{\rm tot}=(D/h)\operatorname{polylog}h.
$$
The inequalities use $.04>a$ and the identical-table work bound, even when the settings differ. Round using the public reports. No local witness gets to enlarge its own cap.

Since $S_i=S/I$ and $W_i\le S_i h^{O(1)}$, $\max_i L_i\le h^{O(1)} L_{\rm tot}/I$. Choose a common power of two $b'$ dominating this ratio and dividing $I$ eventually. Sorting by decreasing cap and dealing cyclically to $I/b'$ blocks gives total at most $\max L_i+b'L_{\rm tot}/I$ per block, by bounding every later entry by the preceding cycle mean. Use a fixed tie rule. The sorted summaries, settings and factor labels have subexponential public size. Blocks run the assigned programs consecutively with disjoint address ranges, common total cap and forced tails. The resulting size before expanding the word width is $O((L_{\rm tot}+Tn_0)h\operatorname{polylog}h)=D\operatorname{polylog}h$. Padding every data field by zeros on both sides gives the $O(h^\kappa)$ factor of (F.6). The new slot count is $bHb'$, and $|j'|\le Sh\le V^3$.

## ER-ACC05. Fixed lists and linear planning time

For 22359–22433 set $1<p_0<1+\kappa/2$, $t=2^{-W}$ with $W$ sufficiently large and $Wp_0$ integral. Write $d_1=1/t$, $D_1=2^{\lfloor g/(9d_1)\rfloor}$, $L=D_1^9$. At each split at most $D_1/4$ colors are full at either endpoint block since the capacity per color is $4D_1^8$. A permitted common color therefore exists, even for the padded partial matchings in later splits. Slots are allocated in fixed order. The entering move routes into a color slot at the input block and the exiting move routes from the chosen color slot at the output block. The map between the slot numbering and the list for that color is fixed independently of the matched pairs. Unused positions can stay unmatched. Each real record has one tile at each move and no two use the same input or the same output there.

The next length $4D_1^8\lceil m/L\rceil$ is between $4m/D_1$ and $8m/D_1$ for $m\ge L$. Initially $D_1^{9d_1}\le n<2^{9d_1}D_1^{9d_1}$. Through $q=9(d_1-1)$ splits, induction gives lengths comparable to $D_1^{9d_1-j}$ after split $j$, with constants depending only on $W$. The sum of the new list lengths is at most eight times the preceding sum at any split. Use one central matching, with the entering and exiting moves in nested order. Hence there are $N=2q+1=18(1/t-1)+1$ moves, group lengths $2^{tg+O_W(1)}$ and at most $C_W n$ positions per side per move. These constants can be extremely large. They precede $g$.

A scan over all colors per record would lose the desired bound. With $\ell=\lceil Cg\rceil$, a random list of colors has probability at most $(3/(2\sqrt3))^\ell$ of at least half its entries in a given forbidden quarter, by the exponential moment at $3$. The probability that some such set is bad for at least $D_1$ strings among $D_1^4$ independent strings is at most
$$
 2^{D_1}\binom{D_1^4}{D_1}(3/(2\sqrt3))^{\ell D_1}<1
$$
for large fixed $C$, since $\log D_1\le g$. Maintain occurrence lists so a color becoming full marks its occurrences once. Total updates per block are $O(D_1^4\ell)=O(L)$. With the two position residues modulo $D_1^2$ fixing a string, a failed mask search charges a fallback scan of $D_1$ colors to an endpoint forbidding at least half that string. The forbidden sets are monotone. At each block fewer than $D_1$ strings are chargeable by its final set, each tried at most $L/D_1^2$ times there by the fixed endpoint residue and distinct matching positions. Thus fallback work is also $O(L)$. Masks of $\ell$ bits use boundedly many chunks of at most $g/2$ bits, scanned by a table with $O(2^{g/2})$ words. Array initialization fits. This proves $O_W(n)$ work on $O(g)$-bit words with linear advice, including computation of the tiles. It supplies the layout property used at AT 4113–60.

## ER-ACC06. Local geometry and the readout at distance $M$

Lines 22435–22507 use three layers per position at $0,\pm M$. Give the columns edges of length $M$, require their opposite ends to have distance $2M$, and constrain tile, identification and join distances in all layers by $1,0,0$ respectively. At each group of length $l_G$ fixed perfect matchings can meet every pair of opposite subsets of size at least $\delta l_G$. With $d'$ independent matchings, the union bound is $4^{l_G}\exp(-d'\delta^2 l_G)<1$ for a fixed sufficiently large degree. This is bounded degree independently of $g$. Probe links connect centers. Give tile links and probes padding $t^{p_0}/n$ per link in units of $R=nw$. Initial padding is $3Nt^{p_0}\le1$ since $p_0>1$.

Take $T_0=t^2$, $H_0=\lceil32/T_0\rceil$, $\eta=T_0/100$, then $\delta>0$ with $4H_0\delta C_W<T_0^2/8$. A fixed core hop radius then contains every required column along a path of $N$ moves or a joined chain of $H_0$ tiles from its first center. This choice precedes $M$. Paths include the exterior identifications. Tests use equality for demand and catalyst distances and an upper bound for each included link, testing pairs when both endpoints are in the ball. The maximum error minimized over feasible modular diagrams is 1-Lipschitz in the max norm of the local demand vector. There are $O(n)$ roots and bounded overlap for any demand. Cauchy–Schwarz gives a uniform Lipschitz bound for their summed discrepancies divided by $n$ in the norm $\|x\|^2=n^{-1}\sum_i x_i^2$.

Here is my check of the limit used at 2029–71. If exact tests failed the required readout for arbitrarily large $M$, retain the offending finite pattern, normalize the first center and keep all bounded rational segment parameters of its columns. The centers on the path or chain stay bounded by its number of links. Convexity makes distance between synchronous points on successive oriented lines bounded by the endpoint upper bounds. This also bounds all pairwise synchronous distances in the connected list. For lines $\alpha,\beta$, convexity and boundedness on the entire line make $d(\alpha(u),\beta(u+s))=F(s)$ independent of $u$. The four-point inequality gives
$$
 F(s-h)^2+F(s+h)^2\le 2F(s)^2+2h^2.
$$
Squared midpoint convexity gives the reverse inequality. Thus $F(s)^2-s^2$ is affine and $F(s)^2=(s-s_0)^2+l^2$, $l\ge0$. A positive $l$ gives a square by taking two matched pairs separated along the lines by $l$, contradicting normalized square exclusion. The oriented lines therefore coincide up to translation. Real parameters can be read by rational approximation. One axis gives common center coordinates for the entire individual path or chain. Zero bounds identify the requisite coordinates.

For a center $q$ and the tested ray from $p_0$, put $D=d(q,p_0)$, $E_r=d(q,p_r)-r$. The triangle inequality gives $E_r\ge E_M$ and $|E_M|\le D$. Squared interpolation gives
$$
 2r(E_r-E_M)\le(1-r/M)D^2+(r/M)E_M^2-E_r^2\le D^2 .
$$
For each tile $D\le1$. First keep $r$ fixed during passage to the limit, then take it large. The readout from the center of $b$ to the end of $c$ of sign $\alpha$ approaches $\alpha(z_c-z_b)$ after subtracting $M$. Taking the positive part preserves the tolerance. The data endpoint distance and the probe cap involve only centers. Consequently choose a fixed $M$ with slack in the target $\eta$, then a fixed positive discrepancy tolerance by compactness on each bounded format. Only finitely many patterns are involved. Coordinates can be chosen separately on different tests. No global embedding is inferred.

## ER-ACC07. Counting forced displacements, (F.7)

In 22509–91 choose $c_0>0$ with $c_0\|x\|^2\le W^{-4}$ on the box, possible since there are $n$ data pairs capped by $N$ and $2nN$ signed pairs capped by $M+1$. Write $v_i=(x_i-M)_+$ on the signed pairs. For $s<t^8$,
$$
 f(x)\le W^{-4}(1+2/T_0^2)<W^{-2}t^{-8}=j(s).
$$
For $s\ge t^8$, failure of $s\sum(v_i/T_0)^2\ge nN$ would give $sf(x)\le2W^{-4}<W^{-2}=sj(s)$. At $s=1$ it also bounds the mean data distance. On a good path each absolute tile displacement is at most the two-reading Euclidean norm plus $\sqrt2\eta$. Sum over paths using distinct tiles, then Cauchy–Schwarz over at most $nN$ occurrences, to get at most $\eta+N(T_0+\sqrt2\eta)$ plus $N$ times the bad first-center fraction. The first term tends to zero with $t$ since $N=O(1/t)$. After fixing $W$, a sufficiently small mean core discrepancy makes the other term less than $1/2$. Thus small core discrepancy and excess $>1/4$ imply the claimed lower bound on the signed sum in every case.

Mark one eligible sign per tile when $s(v_i/T_0)^2\ge1/4$. Unmarked tiles account for at most $nN/2$ and any tile at most $2/T_0^2$, giving at least $T_0^2nN/4$ marked tiles. A maximal collection of disjoint chains of $H_0$ tiles of the same sign in one group leaves fewer than $2H_0\lceil\delta l_G\rceil$ tiles of that sign. Otherwise partition this many into $H_0$ successive sets of size $2\lceil\delta l_G\rceil$. From at least $\lceil\delta l_G\rceil$ reachable tiles in one set, fewer than $\lceil\delta l_G\rceil$ inputs of the next can be missed by joins. This supplies another chain. Across both signs, moves and groups the leftovers are at most $4H_0\delta C_W nN+o(n)$ because the minimum group size diverges. Hence there are at least $\Delta n$ chains for a structural $\Delta>0$. Enumeration from each starting tile, with fixed length and bounded degree, suffices for a deterministic greedy rule. Put a probe across each chosen chain. These form a matching in each group.

The first centers are distinct. Thus a fixed sufficiently small mean discrepancy for the new tests makes at least three quarters of these chains good. A marked old reading was $\ge T_0/(2\sqrt s)$. If none fell by half along a good chain, its same-sign displacements would telescope to more than $H_0(T_0/4-\eta)>1+\eta$, violating the probe bound. For $\psi(u)=(u-M)_+^2$ the difference above the tangent at $u$ is at least the square of the change in $(u-M)_+$. This follows by separating the two cases where the segment crosses $M$ from those where it remains on one side. Consequently each good chain contributes at least $W^{-4}/(32nN)$ to $(s/2)\mathcal D_f$. The ratio to $t^{p_0}/n$ tends to infinity with $W$ since $N=O(1/t)$ and $p_0>1$. Taking this ratio greater than two, even three quarters good leaves at least $\Delta t^{p_0}/2$ beyond the padding of **all** chains. This gives (F.7) with $2\xi$ on the right for a fixed sufficiently small $\xi>0$. I use the actual selected probes throughout an installation. Recomputing their discrete marks after perturbing $x$ would have no continuity justification.

## ER-ACC08. Which local substitutions are available

For 2073–97 and 22643–79 compare AT 4447–95. Fix a ball with discrepancy bounded below. Demand one bit per positive proposed distance and per catalyst. Include **all** demand pairs among possible supplies, even those of proposed distance zero, all catalysts, and all tested links. Use slightly raised positive rational lengths $l_e$ on the supply side. The sum of required lengths $L_*$ is positive, since otherwise the zero metric passes. The core tree contains a route for the binary diagonal and bounds its normalized value one by the sum of its wire lengths. Thus $\max d_e/l_e$ stays bounded below on normalized diagrams. A failure of strict comparison for all slacks as $L_-\uparrow L_*$ would permit rescaling witnesses to maximum ratio one. Their scale is bounded by the tree. The limit meets every upper bound and attains all positive demanded distances since their sum reaches $L_*$. The initially zero ones vanish by their supply bounds. This contradicts positive discrepancy.

Compactness gives strict slack to take $q$ bits on each demanded pair and supply $\lfloor qL_-/l_e\rfloor$ bits on one alternative pair. This is a spectral comparison against the maximum of a finite menu. One common winning alternative at all spectral points is unnecessary. Each alternative has strictly smaller total assigned length than the $q$ demands. The same demand list works in a neighborhood, with the selected distances bounded away from zero and every weighted saving strict. A formerly zero distance becoming positive can stay off the removal list. Finitely many neighborhoods suffice above a fixed threshold. A supplied demand pair becomes outstanding again, a supplied catalyst costs a route of length $2M$, and a supplied link uses its actual bound.

Choose a common width $b$ a multiple of the finitely many $q$'s, giving template power $b/q$. In this paragraph $b$ denotes the template width. The ordinary term code rate can be taken small compared with the strict savings divided by the largest tree cost. The extra fixed number of indicator bits per block is then absorbed for large $b$. A correction has no supplied wires and at most $O(b)$ additional code bits with a constant fixed independently of the accuracy, by 1862–94. Keep that last cost separate. Thus the first-order saving holds for **each** histogram before the extra correction code cost. The fixed number of possible terms depends on the later accuracy. The width and code rate bounds do not require that number to be small.

## ER-ACC09. Potential, grids and termination

For 22681–22832 let $wz_i$ count outstanding demand bits and normalize cost by $R=nw$. Use the stated inner product with factor $1/n$. The normalized gradient is
$$
 \nabla_i f=2c_0 x_i+
   \mathbf 1_{\rm signed}(i)\,\frac{2 W^{-4}}{NT_0^2}(x_i-M)_+ .
$$
It has bounded norm and a uniform Lipschitz constant. The box maximizer of $\langle z,x\rangle-sf(x)$ is obtained by solving the one-variable derivative equation on its linear pieces and clipping. At a lower endpoint the derivative of $f$ vanishes and $z_i\ge0$. At an upper endpoint the inequality has the sign $z_i\ge s\nabla_i f$. Hence $z_i\ge 2s c_0 x_i$ throughout. For $z_i$ above a fixed integer larger than all gradient coordinates the optimizer equals $a_i$. Routing the excess by the core adds exactly the amount by which $F_s$ decreases. This proves the clipping assertion even with repeated clips.

For $s,s'\ge s_0/2>0$, add the two box optimality inequalities, use strong convexity with $\mu=2c_0$ and apply Cauchy–Schwarz. This gives
$$
 \mu\min(s,s')\|x-x'\|\le\|z-z'\|+C|s-s'|.
$$
Substituting each maximizer at the other argument bounds the change in $F_s$ between the two corresponding linear forms in $(z'-z,s'-s)$. Their difference is $O((\|z-z'\|+|s-s'|)^2)$. Thus the first variation $(x,-f(x))$ has the required uniform quadratic remainder, also at a clipping transition. At each scheduled rational $s$ the rational coordinate optimizers on the bounded $1/w$ grid need only polynomially many entries in $g$. Rounding to mesh $g^{-2}$ costs $O(g^{-2})$ in normalized norm. Fixed rational net tests with two nested tolerances allow either a valid pass or a definite failure, by the Lipschitz estimate. No decision at an unknown real equality is needed.

For a failed mean test, bounded discrepancy and bounded overlap give $\Omega(n)$ disjoint balls above a smaller fixed threshold. In a ball, $z_i\ge s_0 c_0 x_i$ and the selected distances have a common positive lower bound. Thus $\lfloor\alpha w/b\rfloor$ copies of a substitution fit, for a fixed small $\alpha>0$ and then large $g$. On disjoint balls their net linear change in $S_0+F_s$ is at most $-c'\alpha+o(1)$ for fixed $c'>0$, by ER-ACC08, counting ordinary codes and subtracting $2M/R$ for every fresh catalyst bit taken. Each affected coordinate changes by $O(\alpha)$, so the quadratic cost is $O(\alpha^2)$. Integer rounding costs $O(b/w)$ in normalized units at fixed $b$. This gives a uniform positive drop $\gamma_1$ for small $\alpha$, then sufficiently large $g$.

For a probe installation, use the old grid list from ER-ACC07. The bounded Lipschitz gradient permits replacing its rounded $x$ by $x_s(z)$ at cost $o(1)$ in the divergence, leaving $\xi$ from the $2\xi$ margin. Every new passing $y$ therefore satisfies
$$
 \langle z/s,y\rangle-f(y)
 \le F_s(z)/s-\mathcal D_f(y,x)
 \le (F_s(z)-2(P_{\rm new}+\xi))/s.
$$
The first inequality uses $\langle z/s-\nabla f(x),y-x\rangle\le0$. Hold back half the old demands, use $F_{s/2}(z/2)=F_s(z)/2$, and add demands back at rate **old** $z/s$ while raising the parameter from $s/2$ to $s$. The left side is exactly the directional derivative at a current passing maximizer. Local reductions and clipping between increments can only help. The total derivative allowance over length $s/2$ is $F_s(z)/2-P_{\rm new}-\xi$. Quadratic remainders sum to $O(\text{mesh size})$ since the rate is bounded. Round cumulative restored counts to bits with exact final totals. At a fixed number of mesh points this costs $O(1/w)$, including half-bit rounding. These choices give a net drop at least $\xi/2$ after paying the new padding. If local reductions continue, $L\gamma_1>\max P_{\rm new}+B_{\rm clip}+2\xi$ pays for all restoration by the crude bound on the clipped old vector. Increasing $s$ alone cannot increase $F_s$.

Start at $s=1$ with core padding at most one. Before each data increment reduce until the true excess is at most $1/2$, using the $1/4$ test with rounding slack. Unit injection on all data pairs costs at most $3/2$ by the mean data derivative, plus mesh error. During decrease of $s$ to $s_0$ the derivative is at most $j(s)+1/2$ per unit decrease. Splitting at $t^8$ gives $\int_0^1 j(s)\,ds=W^{-2}(1+8W\ln2)\le1$. Each phase costs at most two. At the end $\langle z,a\rangle\le F_{s_0}(z)+s_0 f(a)$ with $s_0 f(a)<1$. The crude bound for direct completion at any earlier stop is initial padding plus $N+f(a)+B_{\rm clip}$ and rounding slack. Cap the number of outer drops by dividing this bound by the minimum drop and rounding up with slack. This argument works even if $S_0$ becomes negative. Combining with the inner cap gives a structural bound $D_0$ on simultaneous substitution steps. The caps precede the numerical rates and the final large template widths. Widths per link are structural $O(w)$ by bounded incidence and the fixed steps. Unused reserve bits cancel their subtractions by a route through the center. Taking the same $N_c=O(R)$ reserve for every permutation gives (F.9), with $10R$ allowing slack beyond $1+2+2+1$ in normalized cost.

## ER-ACC10. Substituting simultaneously, (F.8)

Lines 22596–22641 and 22835–22929, compared with AT 4639–93, need a single estimate at volume $U=rmR$, $r\le T$, $V^{.9}\le U\le V^2$. The precise input is $(\operatorname{Tag}(g,w)\otimes I_c)^{\otimes rm}$ with $N_c$ identity bits per parent. First fix the addresses and pin them on the output side. A marker array rejects repetitions and missing addresses. Given an accepted permutation, the parent data requirement is exactly the product of $n$ width-$w$ equalities. A failed address assignment has weight zero. The $r$ cells each have $m$ parents.

In one parent the next substitutions are functions of the addresses and earlier histograms. Rules for ties, mesh choices, caps, null steps and reserve allocation are fixed. List every occurrence of a term, including repeated equal terms with different indices. A histogram fixes the total width of each output bundle and the scalar increment. Each endpoint uses the same consecutive slices for aggregate bundles. Their internal orders are obtained locally from one shared word of term choices on a spanning tree. Later operations can take subintervals of the aggregate using the same offsets at both ends irrespective of the order within it. Thus no addressing control needs to recover an ordered history by scanning the $w$ individual bits. Equality along the tree and checks of counts and padding give one encoding per ordered word. The sum over these words stays in the contraction. In particular there is no second factor counting permutations of the histogram. See also [the coefficient check](seed-compression.md).

There are $O(n)$ bounded-incidence sites. Histograms have fixed menus after the templates are chosen and counts $O(w)$, hence $O_c(\log g)$ bits each. With all addresses these use $O_c(rmn(g+\log g))=o(U)$ bits since $w\ge g^{1+\kappa}$. The local digit maps have structural $O(w)$ total boundary, code, reserve and routed bits per site over the fixed schedule. In particular one width-$b$ block uses $O(b)$ bits of these kinds, independently of the size of its decoder, and the number of blocks per site is $O(w/b)$ per step. Include both ends of the currently cut demand wires. This bounds the log of the pre-scalar absolute path count and the sum of template multiplicities by structural $O(U)$. It also covers earlier tags, histograms and selectors. Earlier errors are compared on the very same parent product.

Here is the numerical application of 21420–63. Let $\beta$ dominate the two structural constants and enlarge it to at least $c+1$. Put $z=(c+1)U$. At each step first restrict the **old** exponent to $[-z-(\beta+2)U,z)$. The old lower tail costs at most $2^{-z-2U}$ and the upper is divisible by $2^z$. Use independent low and high cutoffs $\delta_1 U$ weighted in bits per demand, so the weight of power $b/q$ is $b$. Choose $\delta_1$ before the numerical rates with $2D_0 C_{\rm extra}\delta_1\le1$, where $C_{\rm extra}$ bounds additional weighted code length per corrected bit. This is possible by ER-ACC08–09.

Let $q_*$ bound the base widths and $M_{\rm dig}$ bound the digit constants in the finite menus. For excessive low width, group by the exact set of low factors, with the others still combined as $X_i^{m_i}-L_i$ of magnitude at most two. Path count, subsets and these other factors cost at most $2^{3\beta U}$ altogether. With $c_L\delta_1/q_*\ge5\beta+1$ the bound is
$$
 2^{3\beta U+z-c_L\delta_1 U/q_*}\le2^{-z-1}.
$$
Only then expand for the high cutoff. With $c_H\delta_1/q_*\ge(c_L+M_{\rm dig})\beta+3\beta+2$, the guaranteed divisibility exponent after all denominators and the worst retained scalar is at least
$$
 (c_H\delta_1/q_*-(c_L+M_{\rm dig})\beta)U-z-(\beta+2)U\ge z.
$$
The two cutoffs operate on whole histograms. Choose the common large block powers after the rates. Fixed $D_0$ gives $D_0 2^{-(c+1)U}\le2^{-cU}$ eventually, by summing the differences on the original product. The extra code cost over the product is at most $U$. The retained scalar exponent has magnitude $O_c(U)$.

The descriptor $\zeta$ includes **per-cell** contributions to each step's exponent increment and low and high widths, total weighted and cross-layer lengths, padded scale-$t$ length, and enabled count. Step totals can be recomputed in order using cumulative sums. These quantities have fixed denominators in unnormalized units, since $Wp_0$ is integral. Each record has $O_c(h)$ bits by $U\le V^2$. The public check can therefore use $V^{o(1)}$ gates. Once all coupled tests are on these summaries, the remaining history choices are independent across cells and sum to integral $D_i(\zeta)$. A record without a local realization has zero weight. Each history has precisely one record and contributes once. Only $2^{a(\zeta)}$ is extracted. There is no real length weight in the tensor identity.

## ER-ACC11. Length separation and physical batches

For 22913–61 the set-aside class has $C_{\rm cross}<2MrmN_c-U$. Place ordinary ports at the center, catalyst ends at offsets $\pm1$. For a fixed address and histogram history, all same-layer operations are local and the other wires, including selectors, cost at most the length between layers divided by $M$. The log count of histories in each cell is $O_c(mn(g+\log g))=o(mR)$, charged with diameter two. The ordered selector words have already been communicated inside the fixed history. Thus the sum of cell values is at most $2rmN_c-U/(2M)$ for large $g$. This estimate holds on **any** translated triple of the prescribed distances on the chosen spectral line. Only the wire, local and sum bounds are used. These descriptors remain tensor summands and have no role in either numerical tail.

The complementary class has total length at most $2MrmN_c+11U$ by (F.9) and the extra-code cutoff, of which at least $2MrmN_c-U$ is between layers. Scale-$t$ links lie within layers and have length one. Their total bits including padding cost are therefore at most $12U$. For $g'=\lfloor tg\rfloor-b_0$ and $w'=w(g')$,
$$
 w'/w\longrightarrow t^{1+\kappa},\qquad
 t^{1+\kappa}/2\le w'/w\le t^{p_0}
$$
eventually at any fixed $b_0$, since $p_0<1+\kappa$. Concatenate uses of each link **before** padding and pad only the final partial word with zeros at both ends. Its cost is at most $w'\le t^{p_0}w=R t^{p_0}/n$, the allowance already paid. Splitting at $w'$ needs a bounded duplication factor by the lower bound.

The endpoint lists, layers, moves and possible probe rounds are fixed. Pack whole lists consecutively in groups of capacity a sufficiently large multiple of $2^{tg}$ so that every list takes at most half a group. Thus there are at most $C_2(1+n/2^{tg})$ groups per parent, for $C_2$ fixed before $b_0$. Set $K'=2^{g'}$. Batch at most $K'/2$ actual transports at a time in each group, full except possibly the last. Each full child has volume twice its transported bits, so the sum over full batches is at most $24U$. Even charging one more child per group would add at most
$$
 C_2 rm(1+n/2^{tg})2^{\lfloor tg\rfloor-b_0}w'
 \le 2 C_2\,2^{-b_0} U .
$$
Choose $b_0$ large enough to make this at most $U$. Hence the relaxed $100U$ enabled bound has slack. The hardware includes every possible batch, including disabled ones. Each group has $O(2^{tg})=O_{b_0}(K')$ candidate slots and only boundedly many batches. The total physical volume remains structural $O(mR)$ per cell. Check the prescribed enabled count directly against flags in the surviving ternary circuit. Its validity must persist even when a child call has been removed.

## ER-ACC12. Sparse compaction and local gates

For 22963–23006 take $m'\le C'K'$ slots, at most $K'/2$ active. Reserve $R'=\lfloor K'/4\rfloor$ targets. In either part of the target list, partition slots into padded blocks of the target-list length, using an independent permutation per block and layer. This keeps right degrees bounded and sampling without replacement only decreases the probability that specified slots all land in a given set. For each set of $j\le\Delta K'$ slots the union bound for at most $4j$ neighbors in the eight reserve layers is
$$
 \binom{m'}j\binom{R'}{4j}(4j/R')^{8j}
 \le (C''(j/K')^3)^j .
$$
Choose $\Delta$ small after $C'$. The sum to $\sqrt{K'}$ is bounded by a geometric sum of ratio $C''/(K')^{3/2}$ and the remaining tail by a geometric sum starting at $\sqrt{K'}$ of ratio $C''\Delta^3<1/2$. In the other part choose enough layers that $2^{(C'+1)K'}(4/5)^{d'\Delta K'}$ is small. This supplies a fixed graph for both properties. A greedy assignment there leaves at least $K'/5$ free targets throughout, so fewer than $\Delta K'$ active slots can remain. On every nonempty remaining set of $j$ slots, $8j$ reserve incidences meet more than $4j$ targets, so some target has degree one. Assign its slot and delete that slot. The assigned target has no remaining incident slot. A fixed-order queue with stale entries skipped has linear work because degrees are bounded. Bounded small orders admit complete graphs with deterministic tie rules.

Use separate assignments for sources and destinations, deriving tags from the actual pairs. Pair unused targets in order and set their words to zero. Empty batches have the prescribed disabled setting, including identity addresses. The chosen sparse edges are fixed before activity is known. Scale-zero links have fixed endpoints and use local bounded switches. Bounded duplication, shifts, masks and sorting of $O_c(w)$ bit records with $O_c(\log g)$-bit local offsets give $O_c(w\operatorname{polylog}g)$ ternary operations per site. Local tables may have large finite decoders. They contribute only deterministic operations on already counted buffers, with unused fields forced and invalid choices rejected.

## ER-ACC13. Delayed sorting and the bound after cutting every call

For 23008–91 compare AT 4724–77. The route control has $O_c(n\operatorname{polylog}g)$ operations on $O(g)$-bit words. The layout time is from ER-ACC05. Ball scans and enumeration of chains have bounded incidence and depth. Concatenations, reserve slices and the fixed number of steps use bounded lists of offsets. Counters sum $O(g)$-bit quantities with fixed or $O_c(\log g)$-bit multipliers, implementable by shifts and additions. Including advice initialization and a final scan retaining the previous real record through gaps, the non-sort checks use $O_c(ng\operatorname{polylog}g)=o(R)$ gates. Extra $O(h)$ gates per parent and first child for aggregate summaries are negligible since $g\ge(\log h)^2$ and $h/2^{g'}\to0$ uniformly.

Use the absolute lifting exponent $C$ of ER-ACC03 and take $0<d<1/10$ rational with $d(C+3+\kappa)<\kappa$. For any allowed delayed height $l\asymp g^{1-d}$ the pack size $b'\asymp g^{d(C+2)}$ rounded to a power of two fits because
$$
 b'\,O_c(g)=o(w(l)),\qquad 1+d(C+2)<(1+\kappa)(1-d).
$$
This includes full keys, input positions for the current sort and padding indicators. At length $2^l$ a single ordinary tag and the adjacent comparison force the stable sort. Radix passes on $\lfloor l/3\rfloor$ bits proceed from the least significant digit.

In each block of $2^{l-1}$ slots first do a stable digit sort with dummies last. Enlarge runs to multiples of $b'$ with dummies, charging at most $O(b'2^{l/3})$ extra slots for all runs including dummies. Give all blocks the same padded length below $2^l$. A scan computes each old slot's new location **including old dummies**. In the reverse call put the old slots on its output side with these distinct addresses. Set all other outputs to canonical dummies with increasing addresses. Bijectivity forces the unique complementary address sequence. The real records of a pack now have just one digit. A stable lifted sort of packs across all blocks, by this digit and current pack position with empty packs last, preserves the real order at equal digits, including equal digits in different blocks. Thus each pass is stable on the real list even with gaps. Treating all equal data or dummy words as interchangeable would give the wrong multiplicity.

There are $O(g/l)$ passes. The per-pass multiplicative excess $O(b'2^{-2l/3})$ times this count tends to zero, and the cumulative additive end padding $O((g/l)2^l)$ is $o(n)$. Hence $n\le L=O_c(n\operatorname{polylog}g)$ throughout, with $L/b'>2^l$ eventually. The bottom slot count per pass is
$$
 O\big(L+(L/b')(1+\log L/l)^C\big)=O(L)
$$
because $(1+\log L/l)^C/b'=O(g^{-2d})$. Comparisons, scans and packing are linear in the bit volume. A pack key can be selected from its real records by a scan carrying a seen-bit and a key, with linear cost in the field lengths. Total delayed physical volume per parent is
$$
 O_c(n\operatorname{polylog}g\,w(l)g/l)
 = O_c(R g^{-d\kappa}\operatorname{polylog}g)=o(R).
$$
All small-order terms here are uniform for the stated range of $g,l$ after fixing $c$.

With calls present the trace and sort checks force the correct extension given the intended choices. With calls removed a false memory trace could pass. Charge **every bit** of the control and delayed sorting circuits to $o(mR)$, including all such traces. Free external ports and child incidences cost structural $O(mR)$ bits. In the wider data circuits include all boundary, selector and other free buffers of structural width $O(mR)$ and implement the rest by forced Boolean operations or rejection, even for malformed controls. Pin all unused fields. Arbitrary precision-dependent decoder gates cannot contribute an independent choice apiece. This proves the structural bound $2^{BmR}$ required in (F.8). Counting only valid executions with all calls in place would leave this estimate unproved.

## ER-ACC14. Height scheduling and common cell capacities

For 23096–23179 take $0<\kappa<\min(a/10,\epsilon/8)$, and $W$ in ER-ACC05 large enough that $13/W<\kappa$. The conditions on $W$ are compatible since $p_0$ is fixed rational $>1$ before choosing a sufficiently large multiple of its denominator. At size $e\le Y\le TV$ put
$$
 D=Yh^{-a}+e,\quad g_{i+1}=\lfloor tg_i\rfloor-b_0,\quad
 J=\min\{i:g_i<(\log h)^2\},\quad
 R_i=2^{g_i}w(g_i),\quad
 \mathcal W_i=2^{13i}\lceil Dh^{2\kappa}\rceil .
$$
Only the ceiling of the **sum** needs care in the comparison with ER 20077–78. With a common denominator $q$ compare an integer to this quantity by a polynomial evaluated at the positive root of $X^q-h$, clearing negative powers by a positive factor. The gcd with $X^q-h$ has that positive root precisely in the equality case. One may test its signs at zero and a rational point beyond the positive root, since it divides a square-free polynomial with just one positive root. Otherwise bisect until interval evaluation decides the sign. This is a size calculation before timing. It is the repair in PS-PF02 and 23109–20. It introduces at most one unit of rounding in the initial volume.

While $i<J$, $|g_{i+1}/g_i-t|\le(1+b_0)/(\log h)^2$. Thus $g_J$ stays positive and tends to infinity. Delayed calls at height $g_i$ can be assigned to the first later $g_j\le g_i^{1-d}$. The immediately preceding term exceeds this threshold, so the chosen height is at least $(t/2)g_i^{1-d}$ eventually. If there is no such term then $g_i^{1-d}<g_J<(\log h)^2$ and one can use its integer part and finish it exactly. Both choices meet (F.8). Also
$$
 J\le1+\log h/W,\quad
 e\le\mathcal W_i=O(Dh^{3\kappa}),\quad
 TR_i\le (e/h^{10})w(g_0)=o(e).
$$
The first bound follows from $g_{i+1}\le tg_i$, the second from $2^{13J}\le2^{13}h^{13/W}$, the last from monotonicity and $g_0\sim h$.

Keep separate physical and enabled bounds $C\mathcal W_i$ and $\mathcal W_i/16$ at height $g_i$, with equal physical capacities and publicly prescribed enabled counts checked within each block. The first stage (F.6) has total size $o(\mathcal W_0)$. Merge $d_b$ blocks per cell, $d_b\ge16C$ a fixed power of two. If there are $r$ cells, descending cyclic dealing by enabled count gives every cell volume at most
$$
 \mathcal W_i/(16r)+C\mathcal W_i/(rd_b)\le\mathcal W_i/(8r).
$$
The second term bounds the largest one-block contribution by **physical** capacity. Set $m=\lceil\mathcal W_i/(rR_i)\rceil$. Then $\mathcal W_i\le U_i=rmR_i\le2\mathcal W_i$ by $rR_i=o(e)$, so $V^{.9}\le U_i\le V^2$ eventually. There are at most $m/8$ enabled among at most $Cm$ candidates per cell. Apply ER-ACC12 to compact to $m$ ordinary parents. Preserve addresses and data on enabled calls. Check the disabled convention on all others and require identity tags with zero words on spare ordinary parents. Exactly one extension results. Planning and trace verification including bitonic memory checks need $m h^{O(1)}=o(mR_i)$ gates, since $R_i\ge 2^{(\log h)^2}$. The switches themselves need $O(mR_i)$.

By (F.8) the next enabled contribution from first children is at most $100U_i\le200\mathcal W_i$. The sum from earlier delayed children due at that height is $o(\mathcal W_i)$ by the uniform estimate ER-ACC13 and $\sum_{j\le i}\mathcal W_j\le(1-2^{-13})^{-1}\mathcal W_i$. Since $2^{13}/16=512>200$, the enabled allowance propagates. The physical bound on first children depends only on $U_i$ and structural constants from ER-ACC11. Thus $C$ can be chosen before $d_b$ without circularity. Counts of ordinary calls are always included. Mergers add checked counts and permute whole blocks by summary data. No individual flag or word has to become public. This preserves a common hardware layout.

## ER-ACC15. Rank charge on the full rail matrix

For 23181–23233 and the common-dimension question in [the trace audit](../../notes/principia-f1-trace-audit.md), every cell has $E/r$ original rail pairs. Write $N_c\le C_3 R_i$. Choose a power of two $q$ at least $1+2C_3\mathcal W_i/E$ and bounded by $C_4\mathcal W_i/E$ for a fixed $C_4$, enlarging to order $\mathcal W_i/E$ if necessary. This gives $(q-1)E/r\ge mN_c$. Group $q$ cells. For each cell independently select $mN_c$ distinct rails of other cells in the group using a fixed rule in slot order. Distinct cells can reuse a rail. Join the events on each rail in cell order. At its original cell are the old two independent open pins. Every new event is an identity pair before substitution. Given both exterior pins, all intervening bits are forced up to the old pins separately from the two sides. This is an entrywise identity, including unequal pins. It neither traces the rail nor duplicates an exterior variable. After the substitution the whole group becomes one block with exactly the old number of pairs in it.

The number $q$ is polynomial in $h$ by $\mathcal W_i/E=O((Yh^{-a}/e+1)h^{3\kappa})$ and $Y/e\le h^A$. Each layer multiplies the occupancy by $d_b q$. With the factor $Hb'$ of (F.6) and $O(\log h)$ layers, the log of the occupancy increases by $O((\log h)^2)$ per descent. A fixed number of descents preserves this order. All group sizes and the initial number of blocks are powers of two. Since $\log T=(\log h)^4$, every listed division is available, including room for $H$-fold replication at the end.

For a set-aside descriptor fix **all** nonrail pins. Center each group at zero, with its cells three apart. Place the two terminals at $\pm L$ for $L=3q$, all old hardware including preceding splices at its new cell center, and each new catalyst end at its own center shifted by the corresponding $\pm1$. Multiple groups can use the same positions. On each rail the new length-two intervals for different cells are disjoint, and the old pair occupies one point. Monotone connection thus has length $2L$ minus two per new event. The total outside wire charge is exactly $2LE-2rmN_c$. By ER-ACC11, the new factors together cost at most $2rmN_c-U_i/(2M)$. All old factors are local at their cell centers, including pending calls from earlier steps. There is no perpendicular displacement in this specialization of AT 4888–4986. The two-point formula at distance $2L$ therefore gives
$$
 2L\log\operatorname{rank}\le 2LE-U_i/(2M),\qquad
 2\log\operatorname{rank}\le
 2E-\frac{U_i}{6Mq}\le (2-1/(6MC_4))E .
$$
This avoids any assumption of translation invariance of arbitrary tensor values. Only the terminal rank changes by the known factor $L$ and the estimates on translated triples use the same wire distances. The matrix has precisely $2^E$ rows and $2^E$ columns throughout. Relabeling the elementary slots induces separate row and column permutations. The result does not apply to an arbitrary permutation of matrix entries.

## ER-ACC16. Precision through the descent

For 23235–81, first cut the current parent calls, newly attached identities and **all** pending calls, including delayed ones. Include exterior pins and all old descriptors. Initially the number of incidences is $o(\mathcal W_0)$ by (F.6). Compaction, new wiring and freed ends at layer $j$ use structural $O(\mathcal W_j)$ bits. Retained (F.8) hardware contributes at most structural $O(\mathcal W_j)$ to log count by ER-ACC13. Gluing ports imposes equalities and cannot increase the product of the independent counts. The geometric sum applies, and the public descriptions of $O(T)$ records per layer over $O(\log h)$ layers need $V^{o(1)}=o(e)$ bits. Thus there is a structural $C_1$ with pre-scalar absolute path count at most $2^{C_1\mathcal W_i}$. The quantifiers matter. A precision-dependent $o(\mathcal W_j)$ term was bounded by $\mathcal W_j$ eventually, with the **threshold** allowed to depend on precision. No precision-dependent multiplier on the leading order of the log count is used.

Now take one $c>C_1+5000$ in (F.8). For the outside exponent $j$ from the old descriptor keep
$$
 -2048E-(C_1+2)\mathcal W_i\ \le j<2048E .
$$
At the upper tail all old unscaled tensors are integral. At the lower tail the total absolute contribution is at most $2^{-2048E-2\mathcal W_i}$. For retained exponents the new high and low errors satisfy
$$
 \begin{aligned}
 cU_i+j &\ge (c-C_1-2)\mathcal W_i-2048E \ge2048E,\\
 C_1\mathcal W_i+2048E-cU_i
   &\le2048E-(c-C_1)\mathcal W_i\le-2048E .
 \end{aligned}
$$
Here $U_i\ge\mathcal W_i\ge e\ge E$. The new exponent is $j+a(\zeta)$, since (F.8) is a replacement of the **unscaled** product. In (F.6) the resulting $j'$ already includes the old exponent. For either class after a layer, $|j+a(\zeta)|=O_c(\mathcal W_i)\le e h^{O(1)}\le V^3$. Thus all set-aside denominators divide one dyadic power with exponent the largest needed. The differences at all steps are on the same exterior tensor. Telescoping adds their errors with no subsequent gate acting on an earlier error. Including (F.6), the low bound is $O(\log h)2^{-2048E}\le2^{-1800E}$ and the high bound has at least the required divisibility.

## ER-ACC17. Finishing on a common graph

For 23283–23345 the hardware and remaining physical calls have total size $O_c(\mathcal W_{J-1}\operatorname{polylog}h)$ by geometric summation. Each unresolved height is below $(\log h)^2$. Sorting the outputs by tag, comparing the sorted tags against the positions and the sorted words against the inputs is an exact deterministic realization with a $\operatorname{polylog}h$ loss. The disabled case separately fixes every field. The result fits $Dh^{4\kappa}$ by ER-ACC14. Starting at $Y_0=TV$, the inequality $Y_{j+1}\le h^{-(a-4\kappa)}Y_j+eh^{4\kappa}$ gives
$$
 Y_j/e\le h^{A-j(a-4\kappa)}
      +\frac{h^{4\kappa}}{1-h^{-(a-4\kappa)}}.
$$
Stop immediately if the target is already met. Otherwise the bound decreases until it reaches $eh^{\epsilon/2}$ for large $h$, since $4\kappa<\epsilon/2$. A fixed $j>A/(a-4\kappa)$ suffices and caps can stay in $[e,TV]$. All the set-aside terms across the descents number at most $2^{V^{o(1)}}$ since only the public histories index these tensors. Their log-rank sum cost in value is $\le2V^{o(1)}=o(E)$ by the matrix rank inequality. ER-ACC15 leaves a fixed $d_*>0$ after this loss. Their common dyadic denominator exponent is $\le eh^{O(1)}$. The fixed number of descents leaves both errors at level $1000E$.

Group the final blocks in bundles of $H$. Internally order the elementary labels by bundle, slot within block, then replica. The low bits on the exterior list also specify the replica. For the required permutation, pair inputs and outputs along the same chosen bit and form the bipartite multigraph between these pairs. Its degrees are two, and even cycles, including double edges, admit alternating colors. Fix a rule for starting each cycle, giving one edge per pair to each of the two half-size networks. Recurrence with the same bit order has $O(\log T)$ layers and deterministic public settings of cost $T^{O(1)}$. This realization has a fixed graph for every permutation. On a replica bit use the XOR displacement, on a base bit use the same lane at another base. A setting can be supplied on pins on both members of a pair with its value prescribed by the common descriptor and copied locally to all $P$ bits. Thus the table at a vertex need not encode an arbitrary lane pattern. The number of setting pins is $O(T\log T)=V^{o(1)}$, and the added ternary size $O(e\log T)$ fits the available margin up to $eh^\epsilon$. Paired labels and every other original pin move together, preserving the two exterior alphabets.

## ER-ACC18. Arithmetic scope, downstream recheck and verdict

The construction uses the compact calculation at 1098–1150 for the metric inputs. On each format the tree bounds the scale once the discrepancy is bounded. Closed tests of rational levels, with auxiliary coordinates retained, give the discrepancy cut by a fixed arithmetic rule. In the limiting argument one can test for configurations at arbitrarily large indices on successively smaller named boxes, selecting a single limiting diagram. This uses a number predicate uniform in the format. The exclusion of exact coordinates within a prescribed strict tolerance can be checked as the closed condition of failing every rational approximation with slack. This suffices by first decreasing the target tolerance. The selection of a finite list of local substitutions uses strict comparison on normalized diagrams, rational neighborhoods and a finite cover of the bounded region of definite discrepancy. A strict uniform inequality on that compact set can be recognized from failure of the corresponding closed counterexample test. The fixed positive margins permit finite rational tables. This supplies finite advice for all formats together, even when the format bound is an internal integer.

Once these data and the fixed menus are given, the large permutation graphs, samplers and compactors use finite counting. One can choose the first suitable list by testing every required finite subset. Such advice is initialized and counted where needed, with its construction outside the timed run. The schedule and trace checks use numerical induction on lengths, registers, entry values, integer counters, fixed-denominator charges, and bounded paths with the same tables as parameters. For instance the bound after freeing calls is an inequality on the number of bit assignments to an explicit circuit. The layer induction has no step of selecting a new real optimizer over spectral points. Unbounded internal $h$, $g$, the number of descents allowed by the constants, and the lengths of the advice lists do not demand a succession of more powerful arithmetic tables. Eventual estimates assert a size threshold after fixing the constants, with a single proof of each bound in the number parameters.

I rechecked the application after the following continuation changes.

| Additional passage | SHA-256 |
| --- | --- |
| [Earlier price module](../drafts/prices/prices-02.tex), 247–313 | `88d7a7b576620f526c8ece4609e6cfb16dc586b08986da0b400c5f1cbd1bb3a0` |
| [Revised price module](../drafts/prices/prices-03.tex), 247–312 | `9b0a5c4c4c26a7a64ca04bac9ef723a5a313f056f1e7b509bcc4a2566ff5b105` |
| [Plane appendix](../drafts/plane/plane-01.tex), 1–156 | `9c4a606b79a9cd2139c9ac8b5228033400f0cd120d5ecfcf7369d29750fb3425` |
| [Trace audit](../../notes/principia-f1-trace-audit.md), revision `d7efac95ed44e7b3d1ea57ad5ecda593cd3d77bf` | `0219b2f4dc61685f130dc11bb8c462d4b425daae1acd6b7f38b1aed51b2f6a67` |

The three module digests here are for whole files. The linked [price lemma](../modules/prices.tex) and [plane appendix](../modules/plane.tex) refer to the continuing versions. The revision routes the price lemma through the new appendix. The latter specifies the aligned convention, exact $p/P$, independent rails and fixed gap, cuts all pending calls, uses the correct exponent window and tests the mixed-power ceiling by the positive root. These match ER-ACC02–17. For each permitted controller choice $d,w$ the separate relabelings of the two terminals preserve the log-rank estimate exactly. Scaling by $2^{j_d}$ with $|j_d|\le100E$ preserves rank, adds at most $100E$ to the denominator exponent and leaves the high and low errors at least at level $900E$. With $m=o(E)$ and $2\lambda<d_*E/4$, the $<2^{m+1+\lambda}$ choices cost $2(m+1+\lambda)$ in value, leaving at least $d_*E/2$ of deficit eventually. The low bound is $2^{-900E+m+1+\lambda}\le2^{-100E}$ since $\lambda<E/100$. Thus (F.10) follows on the same full matrix. This answers the common dimension and acceleration question in the trace audit.

**Assessment.** I found no remaining mathematical gap in this implication using PS v1.23.0 with the stated incoming results. The ceiling explanation in ER 20077–78 should be read with PS 23109–20. The earlier aligned-interval and exact rail-count qualifications are also needed at the interfaces. This is a mathematical review of a paper proof. It gives no execution certificate for the asymptotic circuits, formal derivation file or independent verification of the rest of the paper.

