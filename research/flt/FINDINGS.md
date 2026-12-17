# Fermat's Last Theorem · Findings

These are mathematical and source objections and their effect on the manuscript. The headings give the state at the cited assembly. See the [version ledger](VERIFICATION.md) and later entries for follow-up.

## FL-O01. A count or an exponent bound alone does not imply a box

The initial approach in [C1](history/c1/flt.tex) needed an upper bound on all primitive solutions. The separated-scale argument and the asymptotic Fermat result considered in [FL-SR07](notes/source-route.md) and [FL-SR02](notes/alpoge-ferm.md) leave either the last scale or the bases unbounded. An exceptional scale could be a singleton at an arbitrary index. Even finitely many ordinary exponents still leave unbounded number variables in the target. C1 therefore required a genuine cutoff in PA. [C3 §9](drafts/flt/c3/conclusion.tex) uses the explicit maximum from the arithmetic abc proof. [FL-A06](checks/applications.md) verifies the resulting two numerical bounds.

## FL-O02. Closed terms, generalization and the source of the ordinary result

An existential constant in PA need not take a standard value in the chosen model. Nor can one generalize a collection of numeral proofs to a universal PA sentence on proof codes. The expansion in [§8](drafts/flt/c3/expansion.tex) uses ordinary values of two specified closed terms. The Wiles citation certifies the success of that finite generator in ordinary mathematics. There is no internal reflection. The published statement's OCR and a retyped statement differ at the prime qualification. [FL-W01–02](checks/wiles.md) records visual inspection of the journal printing, the corrected proof history and the correction search. The application uses primes at least five and is insensitive to the discrepancy at three. [FL-W03–06](checks/wiles.md) records consumers in the three assemblies.

## FL-O03. A general power comparison with a single rational mark

The [original proposal](notes/one-mark.md) identified that a result requiring spanning conjugates or a nonrational mark cannot be invoked on $(A,B)$. The [single-packet calculation](notes/one-packet.md) instead uses a degree-one block, one leading row, order two and equal shares. The needed arithmetic comparison must permit a single nonspanning row and the specified determinant-one metric. Auxiliary rows at order zero may not incur a positive new frame charge. [FL-R04](checks/rational.md) and [FL-A04](checks/applications.md) check the algebra conditional on that precise comparison. C3 leaves the final match to the companion article to its assembly check. This is a pending linkage in the direct argument. It is independent of FL-O02.

## FL-O04. Ramification and the sign of the archimedean term

Counting distinct frequencies alone misses the different when the same row is present at both embeddings over a ramified prime. [FL-R03–04](checks/rational.md) and [FL-A03–04](checks/applications.md) check the contribution $D_v/e=D_p^0+\delta_v$, including $\delta_v=\log 2$ above two, and its cancellation with the discriminant part of the energy. The remaining sign depends on the signed interaction of conjugate labels and on the normalization of $A_\Gamma$. Both were retained in [C2](history/c2/flt.tex) and [C3](history/c3/flt.tex). The direct proof needs the same normalization in the companion comparison. No assertion of vanishing discriminant on rational entries is used.

## FL-O05. Contact loss at five

The factor $6/7$ in §6 requires $m\ge7$. At order five replacing it by $4/5$ loses the logarithmic margin for the chosen $r$ as shown in [FL-C01](checks/diagnostics.md). The direct argument uses the separate [fifth-power descent](drafts/five/descent.tex) instead. Its preservation of the enlarged class with unit multipliers and the strict decrease above five are checked in [FL-F01–03](checks/small.md). An earlier ambiguity between external integer orders and orders computed on number lists was addressed in the [intermediate](drafts/small/orders.tex) and [revised](drafts/small/clarified.tex) small-exponent modules. [FL-SM01–05](checks/small.md) checks the smaller descents and their uses, including the signed cubic minimum. [FL-A02](checks/applications.md) rechecks both consumers at C3.

## FL-O06. Index two and the order of reductions

A comparison in [C2 §7](drafts/flt/c2/bound.tex) used a radical exponent of two for $n\ge7$. Reducing to an arbitrary prime divisor first could leave five, for instance from $n=25$, where the argument $Z^5>Z^6$ is false. [C3 §7](drafts/flt/c3/bound.tex) specifies minimization at the original exponent before reduction for that comparison. Each powered base after reduction remains bounded by the original upper bound on $Z^n$. The actual second proof uses radical exponent $3/2$ at index three and is valid after prime reduction. The strict and non-strict conventions, threshold versus multiplicative constants and the distinct iterated-log statement in the other source are recorded in [FL-SR04](notes/alpoge-ferm.md) and [FL-SR08](notes/source-route.md).


## FL-O07. Which modules give the C1 text

A byte comparison while preparing the handoff identified a provenance discrepancy. The files under `drafts/flt/c1` are precisely the first modules reviewed at FL-W04. Their script produces [pre-C1](history/pre-c1/flt.tex) with SHA-256 `9916ae636ba05a1850d569cc565fef77e1155278c6848b7c314a0ae837f4496a`, reconstructed here from that preserved input. The archived [C1](history/c1/flt.tex) at `8c908de1` already included the revised `small.tex` at `6bfa0268` and three changes of wording or typesetting in `front.tex`. Run `python3 -I -B drafts/flt/before-c2/combine.py --verify history/c1/flt.tex` from the project directory for the exact C1 check. It uses the same eight-file order, ignoring the early fifth descent and rational comparison present in that directory. The later assemblies C2 and C3 use their namesake module sets. [FL-SM01](checks/small.md) and [FL-W05](checks/wiles.md) retain their early descriptions of this provenance, corrected here. The arithmetic version with explicit prime orders is reviewed in FL-SM02–05. The code-generation and Wiles application sections at this step are byte-identical, so no change to their mathematical check is needed.


## FL-O08. From the provisional comparison to a one-row theorem

The requirement in FL-O03–04 was tested against the assembled companion text, including the proof of the metric step. [FL-V03](checks/final.md) identifies the inputs, their exact versions, their locations under stable names and the signs and normalizations used in [C4 §5](drafts/flt/c4/rational.tex). [FL-R07](checks/rational.md) covers the [intermediate revision](drafts/rational/pre-c4.tex). C4 states the singular residual explicitly, proves the Gaussian basis assertion by traces and includes the integral argument for the numerical lower bound on $\pi$. Only the readings **per active slot** are fixed. The prime list can vary over arbitrary finite lists of the model. The identified comparison permits these parameters. Adding order-zero rows at the frame stage has no packet penalty, and the different survives extension of the local volume exactly as required to cancel the global discriminant. The conjugate interaction is subtracted, so omitting it gives the required upper bound. This resolves the open application questions at C3. The proof of the comparison itself is tracked by the companion project.

## FL-O09. The endpoint and the minimum

[C3 §2](drafts/flt/c3/notation.tex) described the elementary integrals as all having positive endpoints. The integral used in the $\pi/4$ comparison is continuous and bounded starting at zero. [C4 §2](drafts/flt/c4/notation.tex) makes positivity specific to logarithmic integrals. In [§7](drafts/flt/c4/bound.tex) C4 identifies the minimum as one of the largest base $Z$ after prime reduction in the actual proof. The earlier shorthand could suggest minimizing the smaller summand. In the separate, unused index-two proposal the reduction is in the other order for the reason recorded at FL-O06. C4 repeats the exclusion of divisibility by three or four before that proposal chooses an odd prime at least five. [FL-V02–04](checks/final.md) and [FL-C4G01–06](checks/c4-grid.md) cover both changes and their consequences. The closed cutoff, numeral generator and actual Wiles application are unchanged.

