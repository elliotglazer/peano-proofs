# From a generic counterexample to a PA-provably terminating search

Original mathematical note, 17 December 2026 Pacific, extending [the conservative extension draft](03-conservative-version.tex).

## The extra uniformity question

A PA proof of ∀u∃b∀x R(u,b,x), even with monotonicity in b and a decidable predicate, need not furnish a computable b. For example b could have to bound the running time of machine u if it ever halts. Ordinary compactness can yield an external search for fixed standard inputs in our problem. A claim that PA proves correctness of a search through PA proofs would also require addressing reflection. The finite data of Vojta give a better route.

View the proof as ruling out a *pair* (M,N) of PA models, where M is an initial submodel with induction in M for the full two-sorted language. Ground data need to be valid in M only. A counterexample in N must avoid every M polynomial which is certified by an off-point. We use neither elementarity nor definability of N-traces in the original language of M. We use induction and bounded collection with those traces. A deterministic program halting in M has its computation unchanged in N. A monic integral irreducible polynomial over M remains irreducible by the integer factor bound.

Inconsistency of the pair theory uses only finitely many N axioms Γ. One can specify Γ as the axioms on the N sort used by the first finite contradiction in a syntactic enumeration. This is a constant independent of every geometric input. No feasible time estimate is suggested.

## A search with sound finite tests

Name the elements of M by constants and put in the ground atomic diagram for order and arithmetic. Include on all ground terms t the clauses t < c_m implies t equals one of c_0,…,c_{m−1}. These disjunctions can be nonstandard in length. They are crucial to the end condition. Use equality and congruence clauses, the fixed Skolemized Γ, failure at one common new point a, and the single-cut avoidance clauses for each code j with the same a. No premise of validity of the input in N occurs. Take increasing finite parts by bounding all indices and term codes. Test propositional unsatisfiability by a truth table, returning the product of witnessed cut polynomials with codes through that stage.
If M has a counterexample to the output, use it for a and choose least Skolem witnesses in M for each of the finitely many fixed formulas. Terms and finite disjunctions of arbitrary internal length can be evaluated by PA induction with these definable functions. This supplies a truth assignment, impossible.

If all stages have assignments in M, the predicate on an initial Boolean string that it extends to assignments at arbitrarily large stages is arithmetic. Choose successive first extendible bits, all in M by induction. The resulting definable sequence satisfies every listed clause. Quotient the M-coded terms by the assignment to equality. Every element is named by an internal term. Congruence makes the standard symbols well defined and the disjunctions ensure the embedding is initial. All mixed induction instances on M hold by translating quantified elements of this term structure into their codes in M. This gives the forbidden pair for Γ. In particular the term model need not satisfy the entire PA scheme on the N sort.

The only correctness argument for Γ is for one fixed finite fragment. The initial search for a contradiction of the pair theory halts at a standard finite proof by ordinary completeness. Its actual trace with that constant output is verifiable in PA, irrespective of whether the trace is ever expanded in a file. No uniform implication from PA provability to truth in PA is used.

## Checks on hypotheses

* The point witness includes a field and location on the chart. Its having no sufficient contact list is an arithmetic formula, not a decidable test. Skolemization uses a fixed formula, with no appeal to a program deciding list nonexistence.
* Code j consists of a polynomial and a checkable finite off-point. Every nonzero chart polynomial admits such a code in M. The witness permits primitive verification of properness of the eventual cut. Products of nonzero elements of an integral domain are nonzero by induction.
* All quantifiers of the N-side PA scheme are in the unexpanded arithmetic language. The M-side induction scheme has the pair language, with parameters in both sorts. A requirement of mixed induction in N would be inconsistent with a proper initial M.
* The pair may allow M=N. In positive dimension no point of M of bounded degree escapes all M cuts. The unbounded scale is derived from the common failure, not postulated as an extra axiom.
