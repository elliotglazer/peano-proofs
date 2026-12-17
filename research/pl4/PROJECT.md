# A combinatorial four-sphere problem in Peano arithmetic

Scope for the PL4 manuscript, 17 December 2026 UTC. [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) governs the mathematical and source records. The verification status is in [the ledger](VERIFICATION.md). The [research guide](RESEARCH.md) links the original work, including the earlier [project brief](drafts/g3/PROJECT.md), [revision](drafts/g5/PROJECT.md) and [pre-clarification draft](PROJECT-draft.md).

## Target

Prove in classical first-order Peano arithmetic the following sentence, with the predicates of [§1](front.tex) represented on natural numbers.

\[
   \exists K\,\exists w\ \bigl(C(K,w)\ \wedge\ \forall r\,\neg M(K,r)\bigr).
\]

A finite complex is represented by a list of distinct unordered facets on a finite set of vertices. Require the list nonempty and all vertices used. Include every subset, including the empty face. For $C$ require every facet to have five vertices. Check three certificates supplied in $w$.

1. Every vertex link has a legal three-dimensional bistellar trace, including relabelings, to $\partial\Delta^4$.
2. A specified rooted spanning tree connects all vertices. Each edge outside the tree, based by the tree paths, has a given reduction to a constant loop with endpoints fixed. Use insertion or deletion of constant steps or immediate backtracks and exchanges of one side of a triangle with the other two sides.
3. The integer oriented simplex chain complex has a supplied basis and inverse in each degree, checked in both orders. In these bases its differential consists of disjoint consecutive-degree pairs with coefficient one and zero otherwise. Leave exactly one unpaired basis vector in degree zero and one in degree four. This is an integral sphere homology certificate.

For $M$ require a legal four-dimensional bistellar trace to $\partial\Delta^5$. In dimension $d$ an exchange takes $A*\partial B$ to $\partial A*B$ for disjoint nonempty simplices with $|A|+|B|=d+2$, $A$ present, $B$ absent and $\operatorname{lk}(A)=\partial B$. For a singleton $B$ use a fresh vertex. A singleton $A$ disappears in the move. Arbitrary bijective relabelings are allowed. A trace may have length zero. Reject malformed codes. Both predicates are primitive recursive with the successive complexes, paths, bases and reductions supplied. The universal quantifier runs over all finite trace codes $r$. The statement imposes no bound in terms of $K,w$ on the trace length, the sizes of intermediate complexes or the labels used.

This is the combinatorial formulation of failure of PL Poincaré in dimension four used here. The proof also addresses a rational PL isomorphism to the simplex boundary, by a separate stellar-move comparison. No assertion about smooth structures, homeomorphism recognition, equivalence to other formal statements, or a shortest certificate is part of this project. The construction specifies a terminating generator of the finite witnesses. It supplies neither an expansion of their full lists nor a numerical complexity bound on that generator.

## Mathematical scope

The geometry is an oriented rational PL construction. The obstruction compares the dimension of the value of a cap at the empty link with the trivial angle lift, in bidegree $(0,0)$. The example uses three product bars, one cable bar, four filled polygons, eight circle-fibered pieces of the common three-face and eleven torus cuts. The required lower bound is two, whereas the ball has dimension one. The test must make sense on a single numerical predicate for all finite presentations, including the intermediate ones in the universal move problem.

The algebra uses a countable field of characteristic zero with the indicated roots, for which one may take an algebraic closure of $\mathbb Q$. Polynomial deformations and finite order rings are specified in the text. Coefficients of a chain are finite in support. Unbounded comparison data are arithmetic formulas with number parameters as in [§2](numbers.tex). The argument permits independent arithmetic table requests under the stated countermodel convention. It must justify dependent recursions separately. The target is an unconditional paper proof in PA. No preprint theorem, proof-assistant result, computational premise, geometric smoothing theorem or additional axiom is admitted. The arithmetization, PL replacements and all required variants of the obstruction must be given here.

## Files and destinations

The manuscript is `pl4.tex` and its typeset `pl4.pdf` under `releases/v1.27.0/`. The cumulative handoff belongs under `research/pl4/` in the same repository. It contains the TeX modules, [assembler](combine.py), [method sources](source-map.tsv), [review and computation records](VERIFICATION.md), [findings](FINDINGS.md), [development guide](RESEARCH.md) and [offline replay table](checks/replay.tsv). The methods comparison uses [OpenAI math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) and [the Alpöge archive](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14) at the versions documented in [the source guide](checks/sources.md). Upstream materials are identified by addresses and checksums. Private discussions, credentials, unrelated projects and copies of third-party works are excluded.
