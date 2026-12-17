# Dec 14, 2026: Effectivity of the claimed first-order Vaught counterexample

> **Dec 15 follow-up.** The new [Ackerman–Freer–Knight direct construction](https://hexagonmath.org/2612.02175v1) answers the existence question separately: a decidable complete theory of simple graphs, an effective universal–existential axiomatization, exactly aleph-one countable isomorphism types, and no perfect family of pairwise nonisomorphic models. The [pinned Lean theorem](https://github.com/cameronfreer/vc-simpler/blob/b5ffa7c7427a4cfd79a63b049972025a714e5cb6/VCSimpler/FO/DecidableFirstOrderCounterexample.lean#L27-L40) explicitly requires computability of the consequence predicate. Lemma 3.3 recognizes the canonical axioms by a finite diagram/request search bounded by sentence length; completeness then permits parallel proof search on a sentence and its negation. The authors report four Comparator kernel checks; not independently replayed here. None of this establishes decidability of the particular transferred theory discussed below.

**Status.** Source audit and conditional bounds, not an independent kernel replay
or acceptance of the first-order result. The rank and oracle bounds below are
observations about what follows if the published transfer is correct. The
finite-chart approach is exploratory.

## What is claimed

[Conant–Freitag–Harrison-Trainor–Terry, Theorem 1.1 and §§4, 6, 7](https://hexagonmath.org/pdf/2612.01919v1)
give a countable complete first-order theory using the fixed [AFK density
sentence](https://arxiv.org/abs/2610.15217). In the many-sorted version,
outside countably many exception types, isomorphism types correspond to the
AFK types; the one-sorted version adds a countable invariant. The assertion
is exactly aleph-one countable types with no perfect antichain. It refutes
the cardinal version only if CH fails.

[Transfer.complete_spectrum](https://github.com/MatthewHT/Vaughts-conjecture/blob/main/lean/VaughtSolution.lean#L19-L29)
states the exact cardinality. [CompleteSpectrum](https://github.com/MatthewHT/Vaughts-conjecture/blob/main/lean/Transfer/Spectrum.lean#L82-L100)
quantifies over a countable language and a structure on ℕ, taking its complete
theory. This is not an effective-axiomatizability theorem. The proof explicitly
does not require an effective catalogue of the complete atomic diagrams; see
[DiagramMenu.lean](https://github.com/MatthewHT/Vaughts-conjecture/blob/main/lean/Transfer/DiagramMenu.lean#L27-L40)
and the semantic index [Request.Possible](https://github.com/MatthewHT/Vaughts-conjecture/blob/main/lean/Transfer/ExtensionTheory.lean#L177-L181).
A finite tuple's complete atomic diagram need not be finite data in an arbitrary
presentation of a countable language.

## Constructibility and absoluteness

For a real code for a complete first-order theory, the properties “at most
countably many countable-model isomorphism types” and “has a perfect
antichain” are Σ¹₂. For the first, a certificate can give a list of structures
and Scott sentences with well-founded back-and-forth recursion certificates,
and assert that the associated coded Borel classes cover Mod(T). For the
second, use a continuous injection from Cantor space and universally rule out
isomorphisms. See also [Sacks, §5](https://people.math.harvard.edu/~sacks/boundingws.pdf#page=13)
on projective absoluteness of the per-theory Vaught property. Shoenfield applies
between L and V for a code in L. With Morley's bound, an uncountable thin
spectrum has exactly the respective universe's aleph-one types. This does
not assert equality of the ordinals ω₁ in L and V or of their quotient sets.

If the proof works in ZFC, choose the L-least counterexample code (including
a recursive ambient coding of the countable language). This yields a
parameter-free Δ¹₃ real: the counterexample condition is Π¹₂ and the
condition that all earlier constructible candidates fail is Σ¹₂, using a
code for the countable initial segment of the canonical L-wellorder. The
unique witness gives both Σ¹₃ bit tests.

## A more concrete oracle bound

Let r code the fixed AFK input. The admissible finite labelled diagram codes
are a countable Σ¹₁(r) set: give a model and a satisfying assignment, and
verify admissibility by finite recursion over the finite induced full diagram.
The effective perfect set theorem places each entry in HYP(r). From the
hyperjump 𝒪ʳ one can enumerate valid hyperarithmetic codes, decide membership
by adding the witnessed jump-hierarchy calculation to the analytic predicate,
and compare diagrams and their restrictions. This computes an exhaustive
finite-by-finite catalogue with stable identifiers. The local axioms and
the marked-ball schemes are effective relative to that catalogue. Once they
can be enumerated, the semantic inclusion test for an extension request is
consistency of the local axioms together with a single first-order sentence.
Compactness makes its complement c.e. relative to the catalogue. Thus
the transferred complete theory has a presentation recursive in (𝒪ʳ)′,
where the final prime is the ordinary Turing jump. Completeness is what
turns an oracle enumeration of its axioms into an oracle decision procedure.

For this AFK input, a conservative r ≤ O′ route is available. All base-stage
scheme rows use labels below ω², and the stage-ω labels use naturals plus
bottom/top. AFK's [bountifulness compression](https://github.com/cameronfreer/vaught-conjecture-counterexample/blob/abcfb65/VaughtConjecture/Extension/BountifulCompression.lean#L72-L90)
restricts the needed cap/labelling inputs and output to the coded stage ω².
Lawfulness on coded data is analytic: the suppressor and shifter can be taken
on the countable alphabet below ω² plus bottom/top, by reducing witness
outputs there and restricting inputs. Conversely extend the restricted
shifter constantly at its top value on ordinal blocks above this alphabet;
visibility stays inside a block, and the guard for those blocks follows
from the guard at formal top. Finite validity, face restriction, and capped
receiving are then arithmetic in O; the universal check over the coded
inputs for bountifulness needs at most O′. This yields an arithmetical-in-O
code for the sentence in [Language/Density.lean](https://github.com/cameronfreer/vaught-conjecture-counterexample/blob/abcfb65/VaughtConjecture/Language/Density.lean#L78-L96).
Consequently (𝒪^𝒪)′ is a conservative upper bound; finite iteration here is
lightface Δ¹₂. This is not a minimum or an arithmetical bound.

## Route to an arithmetical or computable presentation (not closed)

1. AFK's [legal age](https://github.com/cameronfreer/vaught-conjecture-counterexample/blob/abcfb65/VaughtConjecture/ClassicalLimit/LegalAge.lean#L194-L216)
   and the coatom extension and modelhood results at stage ω give source
   models realizing every legal stage chart. Every tuple in any source
   model sits in a typed finite chart. A finite table of optional face types
   on the distinct subtuples of a chart decides the full atomic diagram;
   it does not require scanning infinitely many atomic facts. This provides
   a route to enumerate the needed diagrams without the analytic enumeration.
2. Try the special-form §2 proof directly on the density sentence. Structural
   and coherence conditions are universal; receiving requests have one new
   point; a covering request is a disjunction over the size of a finite
   chart containing the tuple. Permit different finite answer lengths in the
   witness clause of Definition 2.1. In a *finite* label set a covering
   witness is just an injective tuple of its elements. The construction
   of the new top list still only meets finitely many requests at once.
   Audit the effect on the normal-form reduction, admissibility recursion,
   and recovery before claiming the adaptation.
3. Check an effective legality test for finite stage types. The [finite-part
   squash](https://github.com/cameronfreer/vaught-conjecture-counterexample/blob/abcfb65/VaughtConjecture/Label/FinitePartSquash.lean#L288-L342)
   compresses finite label vectors to a finite alphabet depending on size
   and grade. For a transformation, a tentative finite witness table uses
   the blocks of the given source labels and one sample block per nonempty
   gap, offsets through maximum grade K, and representatives for gaps in
   higher offsets. The witness can be truncated to bottom suppressor above
   K. The bottom preimage must be a union of whole blocks; all other
   visibility tests at grades ≤ K then inspect finite samples. Compress
   target values preserving finite comparisons, fixed output labels and
   small offsets. To test bountifulness, compress the universal cap and
   labellings using AFK's witnesses; compress an existential lift while
   fixing its finitely many prescribed labels. Need a full verification of
   these extensions and finite bounds; the published compression lemma
   alone is not an algorithm for chart legality.
4. Given an effective chart catalogue and the §2 adaptation, 0′ suffices by
   the consistency test above. To remove the jump, try deciding
   Request.Possible on its finite data, extending a compatible configuration
   by empty new fibres over a dense order and then adding the marked-row
   expansion. The restrictive conditions to check are strong closure,
   deadline transport, and what must be reflected on included edges.
   This is a suggested finite test, not a proved equivalence.

The PA/foundations question here is about the descriptive complexity of the
witness, not an assertion that the spectrum theorem or its verification is
first-order-arithmetical.
