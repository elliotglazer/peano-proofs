# T01 · Order and group law

[Target and markings](PROJECT.md) · [Dependencies and checks](Checks.md) · [Review of Chapters 1–4](Review-01-04.md) · [Replay](checks.py) · [Observed output](checks.txt) · [File hashes](SHA256SUMS)

The five TeX chapters give the two conclusions of [T01](../../PLAN-30.md) in the finite interpretation of $I\Sigma_1$. The input is an arbitrary nonabelian simple table with the **full** marked involution centralizer

$$
 C_G(t)=\langle t\rangle\times(\mathrm{PSL}_2(q)\rtimes\Gamma),
 \qquad q=p^f>5,\quad q\equiv3,5\bmod8,\quad
 g=|\Gamma|\mid f
$$

where $\Gamma$ acts by field automorphisms. No catalogue hypothesis on proper simple sections is required. T01-C proves $p=3$. T01-U gives the order $q^3(q-1)(q^3+1)$, the faithful doubly transitive action, the translation and other three-element centralizers and the Sylow three-group law when $g=1$. This is the working contribution to Part VI based on revision `a353e318d13a88a08780c78c7e65853d8389bec6`. The material here has no separate release or previous tag.

## Proof and assembly

Use [the Part VI preamble](../../Abelian/preamble.tex). After [Chapter 16](../../Abelian/16-janko.tex), insert the following files in order. The links also give the precise statement locations by TeX label.

1. [01-rotation.tex](01-rotation.tex) proves the common plane and rotation (`t01:plane`), minimal normal subgroup test (`t01:minimal`), descent at a prime-order subgroup of the field group (`t01:descent`), four equal-degree positions (`t01:moving`), the centralizer at a fixed prime, exclusion of $3\mid d$ for $g=1$ and the coprime rotation test (`t01:rotation`).
2. [02-characteristic.tex](02-characteristic.tex) uses the graph of six translation groups (`t01:six`) and the order at five from VI.14.1 to force $q=3^f$, $f\ge3$ odd (`t01:characteristic`). With $r=[G:C_G(t)]$, outside $(q,g)=(27,3)$ there are four distinct ordinary irreducibles of degree $gr(q-1)/q^2$ and $q^2\mid gr$ (`t01:outside`). At the exceptional pair the two order-three actions on the common cyclic group of order seven have the same image. The nontriviality result still holds. The remaining results are `t01:nonsplit` and `t01:reality`.
3. [T02/01-torus.tex](../T02/01-torus.tex) proves `t02:split` using the first two chapters and earlier project results. It includes $g=1$ and needs no order or action theorem from the next chapters. [The independent review](Review-T02.md) checks this dependency and the subsequent field exclusion.
4. [03-order.tex](03-order.tex) proves the two cyclic families (`t01:families`, `t01:pair`), signed degree identities, index and order (`t01:order`), and the entire involution column with the identities on odd elements (`t01:column`, `t01:oddsums`). From here through the law one assumes $g=1$.
5. [04-action.tex](04-action.tex) gives defect-zero vanishing for elements of prime order (`t01:vanishing`), the class product (`t01:product`), the ordered two-point action and full translation centralizers (`t01:action`, `t01:translation`), and the outside centralizers and lower central series (`t01:centralizers`). For the chosen projective translations $X$, one obtains $M=X\times Z(U)=U'=\Phi(U)$ and $C_G(y)=Z(U)\langle y\rangle$ of order $3q$ at each $y\in U-M$.
6. [05-law.tex](05-law.tex) proves the law using left actions (`t01:law`, `t01:law-product`, `t01:law-scalar`, `t01:cubes`) and matches the translation coordinates (`t01:coordinates`). It produces $\sigma=3^j$ with $1\le j<f$, $(j,f)=1$, $(\sigma+1,q-1)=2$, $(\sigma+2,q-1)=1$. All $q^2$ members of $M$ are killed by cubing and all other members of $U$ have order nine.

Continue with [T02/02-subfield.tex](../T02/02-subfield.tex) through [T02/05-orbit.tex](../T02/05-orbit.tex), then the comparison chapters starting at [T03/01-thompson.tex](../T03/01-thompson.tex) and [the model](../T04/01-model.tex) and [witness](../T04/02-witness.tex) of T04. T02 may apply T01-U on its smaller simple sections. Its direct cube-count proof uses only the action and centralizer statements there. The original input receives T01-U once T02 has removed the field group. T03 determines $j$ and compares the actions. T04 must supply the local hypothesis on the actual indexed model and the list for tag 2, index $(14,0,3,f)$. The T01 results alone leave these further questions open.

## Mathematical working material

These are original project notes and arguments for this contribution. The five TeX files are the full proof text. [Characteristic.md](Characteristic.md) is the early partial working draft, retained with an updated scope line. It covers the local plane, subfield descent, the moving characters and the proof of $3\nmid d$ for $g=1$. Its numbering and exposition are superseded by the first two chapters.

The older project notes on [moving positions](../../HighRank/projective/05-moving.md), [subfield sections](../../HighRank/projective/06-subfield.md), [rotations](../../HighRank/projective/07-rotation.md), [characteristic](../../HighRank/projective/08-characteristic.md), [descent](../../HighRank/projective/09-descent.md), [the two tori](../../HighRank/projective/10-hall.md), [the order](../../HighRank/projective/11-order.md), [the action](../../HighRank/projective/ree/01-action.md), [centralizers](../../HighRank/projective/ree/02-centralizer.md), [the law](../../HighRank/projective/ree/03-law.md) and [the earlier dependency analysis](../../HighRank/projective/ree/Dependencies.md) give the starting arguments. All implications needed from them have been proved in the T01 chapters, T02/01 and the preceding project results.

Several details matter when continuing this argument. The smaller simple subgroup can have a strictly smaller induced field image than the full subfield centralizer. Nontriviality of the rotation and movement outside the field image are distinct. In the coprime action argument, the prime part of the odd complement is removed first and $w-w^{-1}$ then identifies the two moved eigenspaces. The graph at nontrivial field order only needs control of the three-part at an individual translation. For the final class product each moving quadruple cancels only after its support and common odd values have been established. For the group law, knowledge of both commutators still leaves a central term. Its discrepancy from the polynomial splits by the cube and averaging argument of the last chapter.

[Five.md](Five.md) is an additional direct argument at parameter five. It proves $([D:C_D(t)],15)=1$ from the specified local shape at five and the early project results. This is sufficient at the bottom of characteristic descent. The main proof retains the tested exact index $1463$ needed for the separate recognition at five. The alternative supplies neither the exact order nor the presentation witness. It is outside the assembled chapters.

The [T02 review of T01](../T02/Review-T01.md) is a separate check at the scope and versions indicated there. The issue in the original VI.11.1 transfer citation is resolved by the expanded coset argument in the current text, as recorded in [Checks](Checks.md). I found no remaining open mathematical premise for T01 under the stated input and the linked project proofs. The work is a paper argument with reproducible arithmetic tests. It does not imply formal verification or a release of Part VI.
