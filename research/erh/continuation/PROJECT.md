# The arithmetic statement of Dedekind ERH

**Project agreement for v1.24.0 · 17 December 2026 UTC**

[Manuscript](../../../releases/v1.24.0/erh.pdf) · [Source](../../../releases/v1.24.0/erh.tex) · [Original scope](../PROJECT.md) · [Handoff](RESEARCH.md) · [Assessment](../../../verification/erh.md)

## One sentence

The target is Theorem 1.2 of [§1](modules/statement.tex) in classical first-order Peano arithmetic with induction for every first-order formula and primitive recursive definitions expanded by value lists. It is a single statement

$$
\mathsf{PA}\ \vdash\ \forall w\ \neg\operatorname{Bad}(w).
$$

The formula inside the turnstile is a number sentence. A successful evaluation trace can equivalently be quantified together with the record. The following conventions fix the test.

* Decode $w$ as one list $(f,T,a,r,J,k,L,U,V)$ by the pairing and variable list code in §1. Allow all the specified nonminimal presentations. Reject malformed data.
* Use any monic irreducible integral polynomial of positive degree. Compute the full integer ring of its rational power algebra, its absolute field discriminant and the numbers of integral ideals of indices $1$ through $L^4$. The degree, coefficients and all intermediate integer sizes are unrestricted number inputs or results.
* For rational $T,a,r$ require $0<a<1$ and $0<r<\min(a,1-a,|a-1/2|)$. Require the remaining five entries positive integral with $1\le k\le J$. There is no bound on $|T|$ or on the truncation parameters.
* Compute the Taylor approximation at $2+iT$, translate it to $a+iT$, and use the error $E$ of (1.1) with all powers and factorials as given. The strict comparison uses the larger absolute coordinate of $p_k$ on the left and the sum of absolute coordinates of each other coefficient on the right. The term $E$ is added on the right.

The analytic content is [Proposition 5.1](modules/zero.tex). For each legal $f$, existence of some record starting with $f$ is equivalent to a zero of the corresponding Dedekind zeta function in $0<\Re s<1$ with $\Re s\ne1/2$. Multiplicity and arbitrary nonreal height are included. All number fields admit the required presentations. No assertion on Artin holomorphy, bounds for the first possible exception or uniform practical runtime is included.

## System and dependencies

The [working agreement](../PROJECT.md) used arithmetic comprehension over number models. The continuation proves an additional rule for simultaneous independent witnesses in [§2](modules/foundations.tex). The countermodel can first be enlarged elementarily and then expanded by its definable sets. This changes the proof method while keeping the same first-order target. It does not assume that all number models admit the rule without enlargement. It gives no license to iterate arbitrary set choices.

The argument uses internal intermediate results of [v1.23.0, §§2, 4 and 21](../../../releases/v1.23.0/schanuel.tex), with the applications explained in [§8](modules/prices.tex) and [Appendix A](modules/plane.tex). No assumption of Schanuel, a zeta zero theorem, a compiled software verdict or an external preprint theorem is part of the intended statement. The [source assessment](../../../verification/erh/sources.md) specifies the boundary. No deliberately conditional hypothesis is included in the target.

## Deliverables

The release is a complete TeX article and PDF with mathematical application checks, findings, [finite replay](../../../verification/erh/reproduction.md) and the cumulative research archive. The [earlier paper](../README.md), assessments and tags retain their original status. The destination is the existing private Peano repository, on the ERH continuation branch with a separate version tag. The work does not change repository visibility or the default branch. The verification standard is [Protocol A, edition 2 with the research handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). A paper proof is the goal. No proof-assistant derivation or independent expert review is represented.
