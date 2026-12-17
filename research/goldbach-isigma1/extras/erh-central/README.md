# TG-EC. Exact-copy and finite-tensor audit

17 December 2026. This is a mathematical recheck for Protocol A of the arithmetic estimate in §§13–20 of E, the adjoining interfaces, and its use in §27. The [project statement](PROJECT.md) gives the scope. The calculation supports E 12850–12858 for the data and quantifiers at E 12789–12848. I found no unresolved mathematical or source objection in that scope. The result here is a paper assessment. It does not independently establish the analytic input, every geometric construction, the conservation theorems or a machine-checked derivation.

## Editions

The links identify the actual TeX sources read. Numbers after an edition letter are one-based source lines. [The edition check](checks/edition.out) verifies the bytes and the identity of the central block in E and R. The edition letters here agree with the [field and analytic audit](../erh-qualification/README.md). The [parallel logical and geometric audit](../erh-logical/README.md) calls E, R and P by R, S and A respectively.

| Key | TeX source | SHA-256 |
| --- | --- | --- |
| E | [ERH in $I\Sigma_1$, v1.28.0 candidate](../../../../releases/v1.28.0/erh-isigma1.tex) | `4b3771ce84bca78b2643326f93705454d5a8074c5253e03d6255412374747f63` |
| R | [Earlier research version of E](../../../isigma1/erh-isigma1.tex) | `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167` |
| P | [The extended Riemann hypothesis in Peano arithmetic, working manuscript of 16 December](../../../erh/erh.tex) | `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd` |
| G | [Ternary Goldbach in $I\Sigma_1$, v1.28.0 candidate](../../../../releases/v1.28.0/goldbach-isigma1.tex) | `e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524` |

E 16557–16561 specifies P by content identifier `71150d28b816c1bbf61127aa79af385f6b254f98`. The central proof uses explicit calculations of P or derives them again in E. The earlier manuscript's PA conclusion, the arbitrary set choices of stronger systems and a preprint's authority are not premises. G 111–160 and 3660–3676 use the **numerical** exclusion at E 83–99. See TG-EQ01 and TG-EQ12 in the [field and analytic audit](../erh-qualification/README.md). The present recheck concerns the central step in the proposed discharge of that exclusion, rather than the Fourier inequalities of G.

## Claim ledger and source applications

The linked notes contain the actual checks, assumptions, directions of the inequalities, parameter orders and applications at later steps. For prior reviews, see [TG-EC47–48](findings.md).

| Entries | Locations in E | Calculations and use |
| --- | --- | --- |
| [TG-EC01](PROJECT.md) | 219–448, 12787–12858 | Target and weak-arithmetic conventions. Relative searches, finite truth arrays, collection and closed projection are the permitted choice operations. |
| [TG-EC02–03](prices-reads.md) | 8993–9035, 9205–9215, 9550–9841 | The same $H$ and the specialization at $(\alpha)$ survive every later change of field, sector and price. E 9723, 9800 use P §5 and S1.1, especially P 6529–6832 and 15568–15637. |
| [TG-EC04–05](prices-reads.md) | 9842–10072 | E 9844, 9866, 9877, 9925, 9969, 10004 use P §§6, 6.1–6.3 and S1.2. The Laurent interpolation, common additive grids, abelian baseline, marginal and knowledge inequalities apply to a fixed context with coupled spectators. Used by E 11184–11200, 13681–13715 and 15875–15986. |
| [TG-EC06–08](prices-reads.md) | 10075–10470 | E 10081, 10086, 10320, 10412 use P §§7, 7.2–7.3, 9 and the cut computations of P 15784–15939. Numerical witnesses and padding replace any assumption of exact general cut names. Tap and independent-row rules give the cap propagation for masks and phases. |
| [TG-EC09–12](masks.md) | 10475–10833 | E 10477, 10506, 10605, 10683, 10787 use P §§7.4–7.5 and S2.1–S2.3, P 7815–8066 and 15941–16414. Projection, wire, extrusion, hinge sandwich and threshold ranks give named dummy and linear-model pressures. |
| [TG-EC13–14](masks.md) | 10835–11011 | E 10846, 10886 use P §7.6, followed by the genuine finite-field interpolation of P 8278–8317. The model has an identified-terminal dummy and only unmarked factors require witnesses. Applied in E §§16–20. |
| [TG-EC15–16](masks.md) | 11014–11316 | E 11019 uses P §8.1. The implementation, PL and shell calculations correspond to P 8487–8738 and 16416–16600. E constructs one closed table satisfying the needed relations, including joint convexity and the multiple-destination deficit bound. |
| [TG-EC17–22](phases.md) | 11319–11875 | E 11323, 11597 use P §§9.1, 9.3. Check also P 8825–9067, 9194–9479. The coefficient boxes, shifts, pair cost, terminal slope and opposite cap orders give the local comparison needed in E 12639–12704. |
| [TG-EC23–26](virtual.md) | 11878–12378 | E 11880, 11996 use P §§10, 5. Compare P 6697–6735 and 9480–9844. Positive presentations give simultaneous closed tests and a numerical program with all-scale cost. Used by E §§20–22 and the later tag argument. |
| [TG-EC27–31](activation.md) | 12381–12784 | E 12385 uses P §11 and the slope and choice estimates of P 16601–16760. A finite mesh replaces a differentiability assumption. The single unprogrammed sector is chosen before its local prices. |
| [TG-EC32–35](copies.md) | 12787–13189 | E 12794, 12862 use P §§5, 12. Compare P 10275–10756. The low allowance, three stages, real dilation and successive prime choices turn the activation bound into an estimate uniform per output. |
| [TG-EC36–38](copies.md) | 13191–13354 | P 10758–10913. Both characteristic-zero inversions precede final reduction. The wires, angular budgets and pressure enclosures telescope for the entire tensor. The stronger depth variant at P 10916ff is unnecessary. |
| [TG-EC39–42](joins.md) | 13357–14027, 15735–16166 | E 13362, 13645, 13672, 13681 use the reflection comparison of P §§16, G1. E 15752 uses P §14, P 11382–11788. Check the reflection inputs, exact-output implication, budget, uniform error and contradiction for the same $H,J,n$. The [parallel review](../erh-logical/README.md) covers the intervening digit proofs. |
| [TG-EC43–46](checks/README.md) | 10886–10929, 11445–11703, 13255–13353 and edition blocks | Exact arithmetic examples, adverse inputs, invocation, output and provenance. No software computation is a premise. |
| [TG-EC47–48](findings.md) | R to E, and earlier drafts to the current argument | Findings, older counterexamples, what is actually in E, and rechecks of the three modified conventions. |

## Source boundary

The finite group and coefficient arguments of E and P are the supplied calculations. P 6933–6938 mentions an abelian code formula and P 6964–6971 attributes earlier reveal comparisons. The normalization here follows from the finite convex-hull chain and a separate interpolation, TG-EC04. P 7483–7490, 7776 and 7928 identify comparisons with other algebra constructions. For these uses the sector fold, coefficient translation and extrusion are proved directly, TG-EC06–12. P 9033–9036 names Dwork and Artin–Hasse. The only input required at E 11542–11585 is the specific lower valuation bound, proved through arbitrary finite degree in TG-EC19. It needs neither a theorem on an infinite series in a complete field nor an assumed binomial valuation identity. P 9860, 10279 and 15537 identify the upstream OpenAI proof. Its source revision in E 16563–16564 is `d8a83e95f2784780115951f4e26343f0de305676`. The actual applications here are the linked calculations of E and P. I did not use external results from those attribution references. No inaccessible published theorem or private computation enters these steps as an additional assumption.

For reproducibility the [manifest](SHA256SUMS) binds all files in this supplement except the manifest itself. The [test guide](checks/README.md) gives the independent exact diagnostics and their limitations. The historical [price](../../../isigma1-review/erh/05-adelic.md), [pressure](../../../isigma1-review/erh/09-pressure.md), [obstruction](../../../isigma1-review/erh/10-obstructions.md), [reflection](../../../isigma1-review/erh/11-reflection.md) and [final application](../../../isigma1-review/erh/13-end.md) readings refer to R. No prior digest has been reassigned to E.

