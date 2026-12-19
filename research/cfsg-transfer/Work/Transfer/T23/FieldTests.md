# Exact catalogue tests in the second rank-three outcome

Paths without prefixes are in `CFSG/RankThree/PartTwo` at the pinned source. These details supplement [the proof of the second outcome](section.tex), especially “Trapping the normalizers”, and [the transfer notes](../T23.md) §§1, 7–8.

## Which table carries the negative hypothesis?

Write $P$ for the assertion about **all** Sylow 3-subgroups and $Q$ for the exclusion in 20.12. Under the other hypotheses of the proposition, one can carry the conclusion
\[
                  \mathrm{CF}(G)\ \lor\ (P(G)\land Q(G)).
\]
Both $P$ and $Q$ are bounded on the subgroup list of $G$. In `Sec20/Item2012` 13–37 the sole model comparison in $Q$ is with the fixed $\mathrm{PSL}_3(4)$, on $L/O_2(L)$, with both overgroups, the elementary triple and $L$ marked. Alternatively fix $b$ from [the uniform catalogue test](../transfer.tex) before induction and use $D(b,G)=0$ in `Setup` 16–25, 96–118, via [the index comparison](../T30/section.tex). Either formulation permits the positive branch to end immediately in `CFSG/Assembly/RankThreeEven` 2734–2763 and `CFSG/LocalAnalysis/RankThreeTheoremC/D1CaseOne3AEightThirteenR3` 89–112. For example `Sec21/Item231` 66–71, 88–94 uses the positive answer on $I$ against this hypothesis only after $I=G$.

## A negative test on a varying local quotient

A choice of one successful catalogue index cannot in general decide exclusion of a *specific* family. In the first case of 20.1, `Sec20/SimsItem201Frontier` 325 and `Sec20/SimsItem204Holds` 407–423 invoke `Sec20/Step204RestProof` 12–22. The split in `Sec20/OneSteps` 122–136 is exactly
\[
  \exists m\in\mathbb N,\qquad
  Y_\alpha\simeq\operatorname{projSL}_2(\operatorname{GaloisField}(2,m)).
\]
There is **no** restriction $m>0$. Here $K=kTwenty(M,c)$, $Y=yTwenty(X,c)$, $R=O_2(K\vee T)$, $W=Y\vee R\le X<G$, and $Y_\alpha$ is the image of $Y$ in $W/O_{3'}(W)$ (`Sec20/Item20Res6ProofL2` 30–48). The strict inclusion follows from the nontrivial 2-core of the maximal 2-local $X$ and simplicity of $G$.

Test all $2^k\le |Y_\alpha|$ with $k\ge1$ and all table isomorphisms. Indeed for *any* witness $m$ use the actual field $F$ of characteristic two and write $|F|=2^k$, $k\ge1$, exactly as in `Sec20/Item20Res6ProofL2KFact` 91–100. The matrices $I+tE_{12}$ are pairwise distinct modulo scalars. A field isomorphism to the degree-$k$ field induces the required projective isomorphism entrywise. Conversely a successful $k$ supplies $m=k$. Thus the test handles even $m=0$ without a field of order one. Its positive branch supplies `Sec20/Item20Res5ProofSteps` 51–64. Its complement excludes every binary linear witness in `Sec20/SimsAscBridgeClass` 22–44, 67–74, including the identification $A_5\simeq\mathrm{PSL}_2(4)$ at `Sec18/Item189KTypeBridge` 16–21, 44–45.

## Further bounds independent of a preferred index

* In `Sec13/Notation` 110–120, `Chosen136` tests $U=L/\theta_3(L)$ with $\theta_3$ the solvable $3'$-core. Keep the uniqueness clause on components of order divisible by three. Alongside the four fixed groups, `Sec4/Statements` 22–24 admits $\mathrm{PSL}_3(q)$ for $q\equiv1$ and $\mathrm{PSU}_3(q)$ for $q\equiv2$ modulo three. In both tests $q=p^e\le |U|$, $e\ge1$. Use upper unipotents in the linear case and the $q+1$ projectively distinct matrices $\operatorname{diag}(z,z^{-1},1)$, $z^{q+1}=1$, in the unitary case (`CFSG/Open/PGLModelDefs` 12–25). Keep $q=2$ in the search. The separate $J_2$ exclusion of 17.30 concerns $L/O_2(L)$.
* In the wide 19.4 statement (`Sec19/Item194Inputs` 23–54) the negative tests concern $A_{10}$ and the two small groups $A_6,\mathrm{PSU}_3(3)$ on $U=K/O_2(K)$. The positive list in `Sec19/Statements` 69–80 also has a bounded test. Its four variable families admit $2^n\le |U|$ by upper unipotents in the linear rows, symplectic transvections in the projective symplectic row and a root group in the adjoint $G_2$ row. For adjacent simple roots $\alpha,\beta$ in $G_2$ the coefficient of $e_{\alpha+\beta}$ in $x_\alpha(t)e_\beta$ is $\pm t$ since $\beta-\alpha$ is absent. This separates the parameters even in characteristic two. Keep $n=1$ including the actual $G_2(2)$ of `Sec8/Groups` 24–26, independent of omissions in the simple catalogue.
* In `CFSG/CGT/Foote82/T66/Basic` 16–25, 50–58 the negated conclusion at the minimizing entry involves $n\ge6,\ k\ge1$. For acting group $Y$ the heart comparison includes a group isomorphism $E(Y)\simeq A_{n+2k}$ as well as the module map (`CFSG/CGT/Foote82/Setup` 25–26, 38–41). Hence $n+2k\le(n+2k)!/2=|E(Y)|\le |Y|$. Both degrees and the heart tables are uniformly bounded on the restricted list in §8.

## Proper sections

For $H\le X<G$, $f:H\twoheadrightarrow Y$ and $B\triangleleft A\le Y$, the marked quotient $f^{-1}(A)/f^{-1}(B)\simeq A/B$ gives the proper-section record even for $A=Y$. Compose this isomorphism with the recorded one, carrying any actions by conjugation. Prime cyclic answers supply the abelian simple entries. This is precisely the positive use at `Sec20/SimsAscBridgeClass` 46–62. In `Sec21/FF79Lemma42NIndQuot` 14–65 use the same rule on $Q/R$, injectivity on the marked $L$ and coprime centralizer lifting.

For 4.34 the full `SectionFourHyp` is imposed upstairs and `Ctx434Core` on the image (`Sec4/T444/Statement` 11–35). Pull back its quasisimple layer $J$. The induced kernel is still prime to three. For $p>3$ dividing that kernel use the large-prime form of 4.1 on this section, otherwise lift through the normalizer as in the paper. The center of $J$ is a 3-group, so the strict bounds at $p>3$ persist. At three use the central-cover form when $Z(J)\ne1$. Thus `Sec4/Item41NarrowLayer` 16–46 supplies the bounds at `Sec4/T444/Item434Sec` 81–120, 152–164 on $J/Z(J)$. The strict bounds there already imply the weak ones. Neither the negative answer on $G$ nor arbitrary quotient monotonicity of local rank enters these transports. No additional catalogue induction is required.
