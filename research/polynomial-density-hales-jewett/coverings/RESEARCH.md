# Three-letter direct approach, 17 December 2026

Independent exploration under the arity project in ../arity/TEAM.md.
These notes are mathematical diagnostics only, without any claim
to a density theorem. Parent redirected this branch to Poisson
alignment. No change to the main manuscript. All inputs for the
calculations are elementary and in the notes.

* 01 derives sparse sampling identities and gives counterexamples
  to literal full-chart covering.
* 02 isolates one rectangle test whose smallness would suffice.
  The conditional independence needed at varying crossings is
  open in this approach.
* 03 and checks/ verify a five-site obstruction to exact parity,
  including a direct row certificate and a quantitative conditional
  bound. The raw rank and primitive-triple checks use separate
  routines. Replay with python3 checks/parity.py and
  python3 checks/verify_witness.py. The latter is sufficient to
  check the actual certificate without any search. The discarded
  submask mistake in drafts/attempt-01.py is explained in note 03.
  To regenerate the searched rows, import checks/lift.py and run
  find on graphs of Hamming distance at most six from mask 7 and
  site masks with at most three bits, in increasing order, using
  upper=9999. The selected rows themselves are retained as evidence.
