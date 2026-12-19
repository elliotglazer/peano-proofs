# Finite groups of odd order in arithmetic

**Research edition 1.0.0 · 18 December 2026 · `odd-order-v1.0.0`**

[Read the 171-page paper](odd-order.pdf) · [Standalone TeX](../../../releases/odd-order-v1.0.0/odd-order.tex) · [Chapter sources](odd-order.tex) · [Find a result](RESULTS.md) · [Scope and closing check](CHECKS.md) · [Research history](RESEARCH.md)

For an arbitrary group table $G$ of odd order $n$ we prove in first-order $I\Sigma_1$ that $G^{(n)}=1$. [Theorem 11.1](11-conclusion.tex#L9) is on printed page 164, physical page 169. The proof also gives completion for balanced families of odd-order subgroups in groups of arbitrary order.

**Protocol_A tracked author verification.** Codex performed the author checks on the [three conclusions and their supporting argument](CHECKS.md). This assessment is internal to the project. The paper has had no external refereeing or machine verification. The [two earlier drafts](RESEARCH.md) remain available. The other parts of the classification project have separate review records.

## What the paper does

1. [Arithmetic](01-arithmetic.tex) explains how deductions on lists of finite structures transfer uniformly, including changes of group, unbounded positive witnesses and minimization. [Coprime action](02-solvable.tex) and [character theory](03-characters.tex) supply two collections of frequently used results.
2. [Local uniqueness](04-uniqueness.tex), [planes and prime sets](05-planes.tex) and [the reciprocal pair](06-configuration.tex) study a smallest nonsolvable section. A normal Hall subgroup in each maximal subgroup determines which primes require separate treatment. At most two conjugacy classes of maximal subgroups can fail the ordinary test.
3. [One nontrivial inner group](07-one-inner.tex) is excluded by character and counting arguments. With [two inner groups](08-reduction.tex), a comparison on the linear characters bounds the abelianization of a possibly nonabelian kernel. The [smaller-complement estimate](08-families.tex) and a character extension on selected orders give the Sylow normalizer condition.
4. [The ordinary case](09-ordinary.tex) now forces split Frobenius structure. This cannot account for all maximal subgroups. In the presence of the pair, [a field and character argument](10-finish.tex) excludes the remaining configuration. [The conclusion](11-conclusion.tex) gives the return to the original table.

## How much is reusable?

The first three chapters occupy 46 numbered pages. They prove the general transfer rules and much of the shared group, field and character theory. Chapters 4–10 occupy a further 117 numbered pages and include both reusable lemmas and the exceptional configurations. A definition or a single argument in a different proof can require a new check of its inputs. The page counts measure this manuscript only.

[Theorem 3.28](03-packets.tex) on printed pages 45–46 replaces four separate treatments of character extension. It tests one set of local conditions, compares norms and preserves integral virtual characters. The four choices of subgroup and primes are [compared here](../AuditB1/revision/assembly.md). In [Corollary 11.3](11-conclusion.tex#L64) the same local completion theorem used inside the odd-order proof yields a result for arbitrary groups, including the prime two. Its use of odd order comes after Theorem 11.1.

The [review guide](REVIEW.md) links 11 chapter inventories, the [second readings and revision checks](../AuditB1/README.md), the main findings and the limitations. The [source history](RESEARCH.md) identifies the earlier notes and alternatives retained for inspection, including the older form of the elementary-pair argument. [Building the paper](BUILD.md) describes reproduction and document checks.

The initial [noncoherence experiment](../FT/README.md) and [broader transfer investigation](../Transfer/README.md) remain useful comparisons. The present argument takes a direct route through the possible maximal subgroups. It assumes no classification result. The rest of the classification is outside the verdict of this paper.
