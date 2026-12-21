# Research notes on the fixed PA tower

The proofs are in `teams/11/tower-audit.tex`. The associated review (`teams/11/tower-audit-review.md`) records the assumptions that enter the logical conclusions.

## The issue with the prefix proof

The earlier proof labelled **b25:pxmax** cited VII 96.3 and II 24.21 directly. The former gives clamped generators dense in rank and degree on the original numerical expressions. The latter requires joint near witnesses on its inputs. Neither furnishes a dense list in the final unrestricted system. On a selected parent, number names can work after restricting to the appropriate hull, or by constructing a fresh maximizing name as a function of the specified references. The revised assembled proof uses **b11t:origin** and **b11t:jump** below.

There is an elementary diagonal obstruction. At stage s use a neutral direct sum with normalized rank one and coordinates all binary strings of length s + 1. For each bit, select the summands with bit one. The s + 1 cuts have pairwise rank distance 1/2. A list of s arbitrary cuts rules out at most s choices at strict distance less than 1/4. Take the first remaining bit on that row. The limit stays at distance at least 1/4 from each fixed entry of the proposed joint list, while attaining degree zero. The penalty with coefficient one against this limit separates it from the entire list. This argument works even in an externally countable ground model. Countability cannot produce a joint enumeration. It is given as **b11t:separation** in the paper.

The appropriate arithmetic object is the table that takes already specified references and returns pressure values and maximizing names. The fixed coefficient calls include all positive integral perturbation denominators k. For H the original supremum and H_k the supremum after adding rank/k, set v_k = k(H_k − H). Each v_k bounds every optimizing rank. The worst case is a jump. Always choosing the exact maximizer of a line with slope −1/s at strike zero gives the zero cut, although the limit has greatest rank one.

On a source system the near witness within k⁻² has rank at least v_k − 1/k. For two such witnesses at i,j ≥ l, their join loses at most 2(C + 1)/l in objective, where C bounds rank. Testing the join against denominator a shows that their distance is at most 2(v_a − inf v) + (4a(C + 1) + 2)/l. This proves the Cauchy construction even if only the perturbed witnesses have been supplied. In particular there is no need for an oracle answering the stronger question of how much rank can be attained at every strictly positive deficit. See **b11t:source**.

At a limit use the source values as a single paired table. For each input select the longest passing prefix through a cofinal numerical bound, testing both values with errors less than k⁻³. At its last k take the perturbed near optimizer with this error. The degree recovers by subtracting the passing observations from the limiting optimum. The rank lower bound v_k − 3/k² forces greatestness by the join rule. Inner choices can be computed with all outer perturbations free. This is **b11t:jump**. The argument is a direct version of the exact-jump calculation in CE §6.

## The one-window calculation

For the first-prime flag take a single window of duration b = Rw. Form M as the sum of the local images of all shifted steps. The precise input for **b11t:origin** is XIV 201.21, III 31.18–31.19 and LW 4.4, 4.9. In the modified objective the additional term is the length of the intersection with M minus b times rank. It uses one full local coefficient per component, independent of the mesh size. Adding one reward per step double counts the earlier shifts and can exceed the admissible coefficient. Saturating the whole image in the old target instead destroys the degree correction. Using the quotient by the addition kernel avoids that problem.

Every prospective center uses the same entered family with extra number arguments. There is no search over an independently defined cut at each width or at each prime. This is the crucial reason the argument needs only a fixed number of jump choices. After computing the origin prefixes, the support calculation takes saturations of the images of the full polynomial powers, without another prescribed optimization per exponent.

## A direct test in place of selecting detector witnesses

Put T = RW. Let Y be the maximizing prefix at the added strike 16σW, with depth σW on the origin flag. Put λ(C) equal to the directed local defect on the full duration. The shorter window loss is no larger. Therefore XIV 199.26 gives

    d(C) − λ(C) + σT rank(C) ≤ d'(C) + 2σT rank(C).

Testing C + Y at the strike of Y, and using the nonpositive degree of C ∩ Y, gives d'(C) ≤ −16σT rank(C modulo Y). Hence the detector objective is at most

    2σT rank(C ∩ Y) − 14σT rank(C modulo Y) ≤ 2σT rank(Y).

The proof of XIV 205.4 gives a lower bound of σβ₀TW/(4J₀) on the single-position call before it takes any witness. Even a quarter of that bound would give the required rank test. A fresh choice of a detector cut for each axis can therefore be dropped. This is **b11t:discard**.

In the remaining choices use the first nonzero signed word passing that rank test. XIII 184.1 controls every nonzero word and all of their mutual Gram entries. Search for a candidate with more than half the mass of T_n in the prescribed packet of depth 2e_n. The existence proof gives deficit at most 1/(256r). Two different packets have zero meet, so at most one point passes. Consequently this search returns the same rational point with the required deeper estimate on B. An arbitrary alternative test involving only a small loss on some lower-rank mixed kernel would require a new uniqueness proof.

## Failure modes considered

1. An upper table with a bit for whether the trace of each upper singleton is nonempty defines the lower cut in the upper model. II 14.22 does not furnish it. Trace whole tables only. Likewise upper bounded table choice fails in CE 6.2. Here the candidate index lists are ground lists, or the result is supplied by an explicit numerical evaluation on all arguments.
2. A code evaluating all first-order formulas by unbounded search on an earlier instruction would implement truth. At a source, execute child calls first, take their numerical outputs, and then perform the fixed search over the numbered candidates with those outputs held fixed. Pass to sections on the completed evaluator. The bisections, tests of success and adaptive update histories depend only on precomputed tables.
3. A measure-one event at sampled scales needs the specific filter of VII 95.1. It need not be large for an arbitrary pushforward of a tail filter. Keeping the law parameters free in the external recursion of that lemma supplies effective section formulas as needed by CE 6.1. A test selected after observing the sample does not get a concentration estimate by this argument.
4. A composite array of mass 1/(ij) at slope j and its remaining mass at zero has limiting positive tail 1/i on each row, but zero tail in the ordered product. For reference trials with only a first-moment bound on such a product, take the full product first. If row realizations are needed use II 24.22 to discard the two extreme intervals before trimming. Do not reinstate the original nonadmissible rows.
5. At a compact band, strict failure of the lower bound has a dense witness at some finite penalty. Failure of the upper bound at every penalty can move in the band. Taking the auxiliary net limit at the fixed coefficient index produces one arithmetic label failing weakly at each penalty. A comparison valid only on rational labels would fail on the functions max(0, 1 − n abs(z − α)) with an irrational α. The actual moving hypothesis includes the extra limit labels.
6. A fixed count of tower constructions allows an unbounded number of numerical positions, assignments and widths in their input tables. It would not allow one fresh unrestricted optimizing operation per update without a separate argument such as the interior-strike source construction. The collision proof uses finite lattice words in given input levels, and XII 177.4–177.5 makes the thresholds before the updates.

All results concern PA with the specified arithmetic presentations. No finite-rate realization or weak-induction conservation follows from this audit.
