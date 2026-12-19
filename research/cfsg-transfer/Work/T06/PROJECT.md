# T06. Classical maxima, multiplicity and projected centralizers

Internal research under PLAN-30, baseline `a353e318d13a88a08780c78c7e65853d8389bec6`.
No publication or tag change is part of this assignment.

Let $G$ be a B5 table as in PLAN-30. For every involution $t$ put
$H_t=C_G(t)$, $U_t=O(H_t)$ and $X_t=H_t/U_t$. Let $M$ be a component of
$X_t$ with simple quotient $S=M/Z(M)$ of maximum order among all such pairs.
The object to lift is $K=(\pi_t^{-1}(M))^{(\infty)}$.
For a supplied odd-classical witness for $S$, seek $[K,U_t]=1$ if
$X_t$ has another component or $r_2(C_{X_t}(M))\ge2$.
Allow any ties for maximum order. Isolate the exact ranges of parameters,
the remaining singleton case and any tests still owed on other indices.

Start with the marked construction of HighRank/lifting/MarkedPairs,
MarkedClassical, MarkedHosts, MarkedRecovery and RootFrame, and the
HighRank/outer single-component notes. Check the marked signs at three,
the use of odd kernels and the sources for the claimed centralizer tests.
Compare any strengthened argument against the proper-section version of
$K_C(G)$ and its bounded arithmetic. Recipients are T07, T08, T14 and the
assembler. This local target produces a subgroup and an induced simple
quotient witness. It does not alone give a catalogue answer for $G$.

Manuscript, counterchecks, mathematical work notes and status ledger will be
linked in README.md. Any use of computations will distinguish supplementary
regression tests from proofs of parameter-uniform assertions. Results remain
conditional wherever a section test or an inherited lemma has not been
established. Record any findings affecting the upstream hypotheses.

## Scope reached after the initial brief

The multiplicity premise is a second occurrence of the **selected
simple type**. In the absence of a second occurrence the rank test
applies to every other component except a possible small quaternion
cover with the same central involution, as proved in T1. That
remaining singleton configuration is distinct from a tie of
large types. The final maximum bounds in the working argument
are $9,10,13$ in A,C,O respectively at every odd parameter
by [Z1](Corollary.md) and [R1](ShortOrthogonal.md).
See the [ledger](README.md) for the additional nonmaximum
arguments, exact numerical and cover assertions, and the
independent status of the singleton work.
