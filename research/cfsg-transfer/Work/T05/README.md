# Abelian strongly closed subgroups at two in $I\Sigma_1$

[Stand-alone TeX paper](strong-closure.tex) ·
[Claim ledger](LEDGER.md) · [Source applications](SOURCES.md) ·
[Research notes](RESEARCH.md) · [Checks](CHECKS.md) ·
[Findings](FINDINGS.md)

T05 is a manuscript for assembly after Part VI. Its
[project statement](PROJECT.md) fixes the target. The proof uses
finite multiplication tables. For $P\in\operatorname{Syl}_2(G)$,
a subgroup $A\le P$ is strongly closed if $a\in A$ and $a^g\in P$
imply $a^g\in A$. Write $\mathcal I(P)=\{x\in P:x^2=1\}$ and
$O(G)$ for the largest normal subgroup of odd order.

## Results available for use

* **Theorem 1.1, S.** In a nonabelian simple group, if $A$ is
  nontrivial, abelian and strongly closed, then $A=\mathcal I(P)$
  is central elementary abelian of order $q\ge4$. Either
  $P=A$, or $A=Z(P)$ and $G$ is $\mathrm{Sz}(q)$ or
  $\mathrm{PSU}_3(q)$ with $q$ even and the Suzuki exponent odd.
  See the [statement and abelian refinement](01-statements.tex#L26),
  [induction](01-statements.tex#L72) and [proof ending](10-conclusion.tex#L12).
* **Theorem 2.1, N1.** For arbitrary $G$ and abelian strongly
  closed $A$, put $Y=H/O(H)$ for any $A\le H\le G$. The image of
  $A$ normalizes every component. Its intersection with $O_2(Y)$
  is normal, and this intersection together with those in the
  components on which $A$ acts nontrivially generates $A$ in $Y$.
  On each such component $J$ the action is inner, supplied by
  $A\cap J=\mathcal I(Q)$ for $Q=J\cap T$ and $T$ Sylow at two
  through $A$ in $Y$. Its center is $[Q,A\cap J]$. A nontrivial
  center requires $J/Z(J)\simeq\mathrm{Sz}(8)$ and has exponent
  two and order at most four. See the [local theorem](02-closure.tex#L13),
  [proof](02-closure.tex#L65) and [kernel bound](02-closure.tex#L261).
  The types of components centralized by $A$ are unrestricted.
* **Theorem 2.2, N2.** Put $K=\langle A^G\rangle$, $X=K/O(K)$
  and let $S_2$ be the image of $P\cap K$. Then $G=K N_G(A)$,
  $K=\langle A^K\rangle$ and $X$ is the central product of
  $Z(X)=O_2(X)$ and components as in N1. The image of $A$ is
  $Z(X)\mathcal I(S_2)$ with $\mathcal I(S_2)$ elementary abelian.
  See the [statement](02-closure.tex#L43), [proof](02-closure.tex#L355)
  and [direct product corollary](02-closure.tex#L383) under
  $O(G)=O_2(G)=1$. The local and generated forms include $A=1$.

For the induction, N1 uses S only for the indicated moving
quotients. For every proper subgroup these are strictly smaller
sections. [Chapters 3–5](03-reduction.tex#L23) give a proper
overgroup, [Chapter 6](06-action.tex#L256) gives the three possible
fixed-set actions, and [Chapter 7](07-projective.tex),
[Chapter 8](08-unitary.tex) and [Chapter 9](09-suzuki.tex) exclude
them. The [finite bounds](02-closure.tex#L395) and the
[table and code argument](10-conclusion.tex#L147) specify the
induction in arithmetic. No hypothesis that the proper sections
have catalogue answers is used.

## Scope and review

The structural proof uses Parts I–III and VI.1.3, VI.7.1 and
VI.9.2 as detailed in [SOURCES](SOURCES.md). In the abelian
Sylow case it stops at the precise reduction of VI.1.3.
[Corollary 10.1](10-conclusion.tex#L80) uses the additional
identification VI.1.1–2 for the first Janko and small Ree rows.
That step is supported by the separate [Part VI closing work](../T04/README.md).
The paper gives the indexed maps, including transport of the signed
witness. It gives no existence assertion for the exceptional covers
and no general catalogue exhaustiveness theorem.

The [T08 reading](../T08/Review.md) checks the normal closure and
reduction notes. [ReviewT08](ReviewT08.md) checks the separate
disjointness result in the other direction. Neither proof depends
on the other for its main conclusion. Independent review of the full
assembly and a release decision remain with the lead. Numerical
tests supplement the mathematical arguments.

Run `python -B -X utf8 verify.py --inputs` in this directory
with the project tree available. [CHECKS](CHECKS.md) gives the
separate positive and negative cases and the build command.
The [input digests](INPUTS.sha256) and [local digests](SHA256SUMS)
record the reviewed sources.
