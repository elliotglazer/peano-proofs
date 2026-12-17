# DG-A. Direct consumer checks

Author checks on 17 December 2026 against DG-V1 and DG-V2. The following pin the files inspected and the local scope. A later assembly should compare changed uses by their labels. The checks do not certify every later argument.

| ID | Source read | SHA-256 |
| --- | --- | --- |
| DG-A1 | [transport.tex](../../matches/transport.tex) | `66344b2cd9ae119064a9efe2e7a55c2e683ddde1a31e25fb5c6b5557617f254a` |
| DG-A2 | [packets.tex](../../matches/packets.tex) | `e4a368e2901fc018c2e5aa96f3cdcdfd912c6f2d3bfcff291a0b193a381f938c` |
| DG-A3 | [unit-lines.tex](../../unit-lines/unit-lines.tex) | `c6c804d97b365aafad682f77eda840cecb8ae4cd43a9f79eea27b8dd2e637c0c` |
| DG-A4 | [split.tex](../../leaves/split.tex) | `4375d746ce65bb312e78138177e69fe446a3ec773bb1c64c7e7c1c72682e8c26` |
| DG-A5 | [amplify.tex](../../leaves/amplify.tex) | `f28c9e89709f464581edf028e96dcb1a885d2eeddf03b9060b764a407b36d968` |

## DG-A1. Common incoming lines and transport

The first projection at lines 19–73 needs the intrinsic $M$ on the smaller inputs to agree as an ambient output. The output range assertion of `dg:leaves` gives this. The original argument tests the ambient $R_l\overline{e_l}$ against intrinsic products, so there is no claim that the whole reverse map preserves all smaller fields. A nonzero simple tensor in the matched span is a single match because $m-1\ge2$. The positive-slice argument at 75–109 uses conjugated reverse parameters, exactly as `dg:line` permits. The tensor intertwining follows by applying the mixed identity twice. The range of the adjoint contains every matched tensor since its own coefficient is nonzero, even if its range is not closed.

At 121–164 the two successive incident lists are independent given the incoming environment by `dg:disjoint`. Equality of root lines and their products as operators is measurable by the lists in `dg:meas`. The positive squared norm of $(1-P_0)Q_0P_0f$ gives the required nonzero old pairing for `dg:repeat`. Bound the representatives on a positive event first, then use a bounded cylinder. The product spaces for the two axes at the fixed root coincide. The conjugations of the projections, complements and vectors must all use the same sign for a fixed leaf, as specified. The dense right gap at $c$ and free positions before the first axis give the moves after omitting the other fixed axis.

At 202–266 the two compositions at an omitted vertex multiply its vector by $\overline{s_l}\prod_{h\ne j}r_h$ and $\overline{r_j}\prod_{k\ne l}s_k$. The opposite axis supplies the conjugate because the first projection returns the conjugate partner. With $W=|c|^{-2/(m-2)}$, multiplying $m-1$ inputs by $\sqrt W$ yields precisely $\kappa\overline{F_l}$, and $\sqrt W/|c|=W^{(m-1)/2}$. At 276–353, `dg:repeat` applies to a bounded cylinder projected onto the initially selected line of the first axis of a finite ordered list. Its surviving branch products have fixed signs across earlier assignments. Only the branch at the original root omits that letter throughout the remaining slots. Thus iterating at that same root produces the stated proper Cartesian collection. Adding a gap uses both directions of `dg:move` with the unwanted axes first fixed, ensuring persistence of each tuple. The numerical cube test can be performed at all vertices using the original lists of lines.

## DG-A2. Packet products

At 40–82, each proper-cut family or proper group of columns has intrinsic tensor law. Holding the other axes common allows the free left reserve for `dg:leaves` on each axis. Tensor multiplication of the intrinsic equations gives precisely the product phases and weights. The nonzero projection of any ambient contributor follows from DG-A1. At 194–242 the single probe may first be fixed at $r$, because it then belongs to the common exterior. Reinstating probes and gaps in the $B$-axis identity uses the reservoir at the later cut. Retaining a particular probe $i$ instead permits moving the others to the respective sides of $i$. Projecting the inputs $1,\ldots,m-1$ to output $0$ therefore gives $\overline F$ under the chosen phase. Keeping those inputs in distinct roles is essential.

## DG-A3. Conditioning on successful probes

At 1–121 the older axes $b,d$ can be held fixed in observations while ranging in the environments in `dg:probejoined`. The later cut is separated from $v$ by a dense reserve on the left and has another on the right. At each base and matched cube, success is a mark event detected on the individual probe restriction, so finite simultaneous conditioning preserves independence of the marks given the base, with their individual success-conditioned law. The old observations have their conditional law already determined by the base before adding probes. The testing identities of `dg:probejoined` therefore persist. For the comparison the two factors in property 2 are conjugate functions with separate states. The kernel is $\int\overline{u_a(Y)}u_b(Y)\,dP(Y\mid\xi,D)$, positive in the convention linear in the second argument. In the graph operations one approximates bounded input tests by finite products on their actual state laws, using property 2 and equality of the respective state laws for every order. No permutation invariance of the full probes is used.

## DG-A4 and DG-A5. Splitting and trial amplification

The splitting test at DG-A4 lines 144–176, 292–335 uses only proper independence for the perfect-tuple enumeration. It can inspect a line by its selected representative since multiplication by any constant of modulus one preserves the splitting test and nonzero pairing. Intersecting cylinder expansions with endpoint product fields uses the arithmetic Gram projection, and testing all flattening minors is numerical. At the old leaves the finite bound from `dg:actions` is conditional on the chosen system and suffices there. Removing fixed axes can discard the auxiliary choice of a representative, because one tests existence in the smaller law by the original countable perfect lists.

DG-A5 lines 126–178 use the one-sided version of `dg:disjoint` with $P^+$ supplying matching defaults. A fixed extra interval at common defaults is omitted for this calculation. If $u_l=a_l h_l$ are the projected partners, testing the reverse projection on old partners gives $\overline{a_l}\overline{c_0}=\overline{\zeta}\prod_{j\ne l}a_j$. Thus $|c_0||a_l|^2=\prod_j|a_j|$ for every $l$. At 245–301 the two insertion types differ, but independent successive blocks are explicitly allowed. The old event persists because the added observations at $v=1$ are sampled from the restricted environment. Here applying the unrestricted line theorem subsequently requires a separate proof of stationarity and proper-column independence for the new bundled law. Lines 245–260 invoke the latter as `leaf:restrict` and identify ordered placements including the conditioning list for the former. These are precisely the required hypotheses. When used on the old and new stationary laws `dg:diag` and `dg:perfect` coincide on perfect lines. No assertion of diagonal form in every trial law intervenes.


## DG-A6. Assembled scope

[Arity assembly 02](../../arity-join/drafts/02/arity-pa.tex), SHA-256 `c32efcb64cf0cf0efd3f437f06ebbef443b9180d8f3f996e37a7eb1da12dcf98`, lines 2883–3330 and 3332–4087. The [input list](../../arity-join/drafts/02/MODULES.sha256) matches DG-VP, DG-VD, DG-S2–5 (second compact version), and DG-A1–5 above. Searching the joined text for each source after trimming exterior whitespace found one exact occurrence of each proof module and of those inputs and applications. The downstream `dg:` references belong to lines 4089–6398, the consumers DG-A1–5. This check is confined to the interfaces recorded here.

