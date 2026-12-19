# T04. The small Ree model and the outgoing witness

This is a working contribution to Part VI at baseline
`a353e318d13a88a08780c78c7e65853d8389bec6`. It changes no release.

* **M**. Uniformly in $I\Sigma_1$, for $q=3^f$, $f=2a+1$, $a\ge1$,
  construct the finite fixed matrix group $H$ of the
  [indexed specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4260-L4349),
  row 14, using the prescribed coefficients in characteristic three.
  Prove $|H|=q^3(q-1)(q^3+1)$, nonabelian simplicity, and
  $C_H(t)=\langle t\rangle\times\mathrm{PSL}_2(q)$ for a specified involution
  with a Sylow eight. This argument must be independent of recognition.
* **W**. For a nonabelian simple table $G$ with this same centralizer
  at the same $q$, apply the trivial-field theorem T01-U to both tables
  and use T03 to conjugate their faithful permutation images. Construct
  the actual list for tag $2$, index $(14,0,3,f)$, carrier $H'/Z(H')$.
* **A**. Prove the two [opening statements](../../Abelian/01-reduction.tex)
  from the Part VI reductions, the case at five in Chapter 16, T01
  (including the characteristic assertion), T02 (including $(27,3)$),
  T03 and M–W. Include the rank-one omissions, both occurrences and
  arithmetic coding. No assumption of classification on proper sections.

M is independent work. W and A are conditional on the indicated inputs
until checked. The intended consumers are Part VI, T05, T12 and the
T30 assembly. All calculations and proofs belong in this directory.
See [the assignment](../../PLAN-30.md) and the [earlier model argument](../../HighRank/projective/ree/07-model.md).
