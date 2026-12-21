# Review of the uniform growth implication

## Verdict and exact scope

The global implication to $\mathsf G$ closes in $\mathrm I\Sigma_1$ given the local lifting and action theorems of MI and the numerical Artin assertion of AH1. The comparison can use a single polynomial of degree at most the parabolic rank. The forward implication from the simultaneous lifts then dispenses with positivity in the last common-kernel step. The original equivalence from a zero of the sum-of-squares determinant retains its positive cusp pairing. Earlier projector arguments still use the spectral input of MI 24.4. No part of the review supplies a new proof of the local lifting theorems or of the analytic interval estimate underlying AH1.

The conclusion holds for every nonsingular integral short equation $E$ and all numerical parameters $R\ge4,\ k,b\ge0$, with $D=6|\Delta(E)|$. It is
$$
 \Lambda_E=0,\qquad F_E\in S^\circ(N(D)),\qquad
 |b_{k,b}|\le 2^{4(R+4)^2}D^{3R-5}R^{-k}+2^{-b}.
$$
The rational output is the one in RA 3.1 and its following growth formula, lines 217–268. In particular the coefficient calculation uses the original equation, including all its deletions. This conclusion concerns growth only. It does not give either rank implication.

## Scope of the new argument

| Result in `proof.tex` | Inputs and conclusion |
|---|---|
| `b29f:minor` | For commuting integral matrices $A_i$, every matrix $C=\sum L_iA_i$ gives an integral relation of degree at most the common rank with constant $\det C$. The $L_i$ are arbitrary integral matrices. The proof uses the transpose action on the column of basis vectors. |
| `b29f:terminal` | Under MI 24.1, the common final augmentation and target values, use one failing stack minor, if one exists. At precision $k=e'w\max(2,\operatorname{bits}(r!H^r))$ the terminal target forces divisibility contradicting that minor. The empty determinant is one. The count uses $mk$, with $m$ independent of $r$. |
| `b29f:recover` | Assume the full finite actions at the requested level. At stack rank $s<r$ a fixed kernel basis over $\mathbb Q$ has integral coordinates of magnitude at most $s!H^s$. One Frobenius comparison at exponent $\operatorname{bits}(rH_p s!H^s)$ at three kills the images at any good $p$, including a good five. |
| `b29f:exit` | The common graph kernel implies a common rational cusp kernel by the same row relation and the integral period comparison. Deletion and a quadratic twist yield the series at the original support. The single lower shear and the rational approximation give the displayed bound. |
| `b29f:fixed` | With the fixed comparisons in ML 56.2–56.4 as arithmetized in MI 42.1, both symbol levels admit one explicit residual trace precision. The recovery argument then covers every good prime. The proof checks which primes are forced into the support of any representative. |
| `b29f:uniform` | Keep the local and simultaneous inputs of MI 41.4, 41.7 and 43.1 through the terminal length comparison. Apply AH1 1.1 to the actual signed pair at each normalization. Use the actual companion at five. This proves the three conclusions uniformly. |

The arithmetic arguments use bounded tables, integer elimination, finite products and $\Sigma_1$ histories with the witness data included. The proof changes neither the local models nor the ordinary marked identifications of the comparison. `NOTES.md` gives the detailed order calculations, failure examples and test outputs.

## Source ledger

The files and LF SHA-256 values are in `SHA256SUMS`. MI, AH1, ML, GT and RA are respectively `sigma.tex`, `ray.tex`, `modularity.tex`, `growth.tex` and `rank-arithmetic.tex`. AH is `releases/v1.26.0/artin.tex` and DZ1 is `releases/v1.28.0/erh-isigma1.tex` in the public edition v1.43.0. Line numbers below refer to these versions. The numerical inputs are the specified arithmetic results in these sources. No classical modularity theorem or outside table of elliptic curves enters the argument.

### Analytic and field inputs retained

| Source and lines | Use and qualification |
|---|---|
| AH §4, 1128–1255. MI 19.1, (19.2), 19.2 at 11742, 11807, 11833 | For proper residual image the pole condition is automatic. For full image the two induced terms have indices six and four with common scalar twist. Only the bounded list of characters is used. The height, disk and approximation orders of a proposed failure remain unrestricted. |
| AH1 20.1–20.2, 19516–19621 | The double coset matrix has rows $(2,1),(1,1)$. The signed tests give $2,0,1$. A commutator above $-I$ excludes both principal characters. The extracted record retains the entire polynomial presentation, ordering, residues, local tests including ramification, precision and the negative order $k_6-k_4$. |
| AH1 1.1, 55–73, 1.2, 85–134, 14.14, 15416–15427. GT 125–139 and 5.3–5.4, 1411, 1626 | The imported assertion is $\forall b\,\neg\operatorname{ArtinBad}(b)$ in the first-order theory. Equivalently use the displayed reduction to a strict box violation and the positive bound $\lceil(1+\operatorname{bits}(|\operatorname{disc}M|))/16\rceil$. In tracing the sign argument use the ordinary comparison of GT 5.3 at AH1 5.3, prior to the fourth cost rule. AH1 1.3 and GT 1.1 already concern growth and are unnecessary as premises. |
| DZ1 §2, 197–216 and appendix 16190–16388. MI 14.1, 8666–8688. ML (7.12), 16173 | Conservation concerns first-order $\Pi_2$ conclusions from the specified weak second-order theory with set parameters. MI supplies the bounded Frobenius theorem with the same cutoff as ML. Its proof uses cyclic characters and the DZ1 estimates. This avoids invoking the PA proof of ML 7.17 or assuming the signed nonabelian lift in the Frobenius comparison. |
| ML 6.5, 5948–5958 and 6.11, 6357. MI 15.5, 9604, 16.3, 10142, 17.5, 11101, 23.1, 13751 | The finite curve action and restricted irreducibility alternative are used in their stated weak form. The parabolic actions, all-good comparisons, small residue primes and common normalized deck action are inputs. Auxiliary inertia and Frobenius ordering are taken from these actions. |

### Finite comparison and precision

| Source and lines | Check |
|---|---|
| MI 18.1, 11186. MI 24.1, 14385–14648. ML 18.3, 18.5–18.7, 29264, 29379, 29527, 29630 | Use the strict fixed-determinant dimension estimate on the joint action, including the target. The $m$ free-rank bound is on full base modules. Products have the stated component norm and first-power annihilations in the applications. For a thick component use the generator sum in (24.1). The finite jet count is carried out in MI. |
| ML 19.1–19.2, 29834, 29918, 21.29, 34683, 30.7, 43082. MI 14549–14647 | Only the split maps, product-image identities, characteristic polynomial calculation and explicit reverse identity are used. Smaller-image variable lifts suffice for the coefficients of that calculation. The final tested word itself must kill the full augmentation. The PA lifting conclusion of ML is not invoked. |
| MI (24.4)–(24.7), 14707–14839, 26.2–26.3, 16328, 16481. MI 41.2–41.4, 29138, 29277, 29634–29745 | At three the initial entry order and the valuation on an integral intersection point have different bounds. At five use the actual companion and the primes still present after a removal. The allowance $B_*+4$ covers the order $B_*+2$ when $Y_*=1$. The remaining visible term has order strictly below the test depth. This needs the signed identities on the appropriate product images. |
| MI 24.3–24.5, 14844, 14939, 15144. MI 44.1–44.2, 32061–32313. MI 46.2, 33175 | Compute the jet order $h$ before choosing $Q$, including the subset comparisons, any ramification multiplier, the final graph precision and all ordinary omitted levels. Then compute ranks, simultaneous lists, projector denominators and local transfer digits on the full levels with those fixed deck quotients. The signed-kernel cancellation precedes jet truncation. The $243$ calculation uses $J=d+3\max(d,2)$ with $d=l+b$. |
| MI 28.1–28.2, 18424, 18570, 34.2, 23667, 37.2, 26651, 38.2–38.3, 27662, 27739, 41.6–41.7, 29780, 29949. MI 46.3–46.4, 33328–33537 | These supply the local presentations, orders, tangent and monic-quadratic inputs at $81$. The bound $2\cdot4^t$ allows both the monic factor and temporary inverted factor. Project the auxiliary local directions away before counting strict global generators. The deck root is unique in the commuting algebra by the simple derivative, costing no additional parameter. |
| MI 43.1–43.3, 31277, 31375, 31532, with 31788–32019. MI 53.1–53.2, 36915–37028, 53.12, 37791 | Use one full list for the simultaneous actions, omitted-level comparisons, target and matching residues. Successive subtraction takes place modulo $\ell A$ inside the span. The joint coefficients work on restrictions and quotients. The primitive branch bits and the later powers used to test the branch are distinct choices. |

### Determinant, switch and growth

| Source and lines | Check |
|---|---|
| MI 2.4–2.5, 491, 671, 4.1, 1507, 5.1–5.5, 2330, 2380, 2470, 2577, 2598 | Integral Hecke relations pass from the cusp lattice to the graph. Periods of cusp forms are injective and equivariant. The quotient of the additive operator span has size bounded independently of requested digits. One can exclude five from the initial list and still apply the span to a lift above five. |
| MI 46.5, 33542–33603, 47.9, 34435–34522 | The full parabolic equations including the finite stabilizers lift integrally by correction along the connected cusp graph. No corresponding lifting of marked vectors is claimed. A coefficient-prime change gives rational span at the omitted prime by augmented minors. Local divisibility uses a fixed coefficient prime, as in 53.1. |
| MI 5.7 and 5.9, 2720, 2826, 24.6, 15214, (42.1) and 42.4, 30745–30833, 46.6, 33605–33734 | For the original determinant the bound $r!\max(1,|J|rH^2)^r$ suffices and the pairing is used only at trivial deck for the terminal sum of squares. For the new polynomial the bound is $r!H^r$. Normalize by a nonzero Fourier coefficient through the cusp bound with all index operators, then delete each level prime with $1-V_p U_p$ and use the allowed quadratic twist. |
| MI 40.3, 28553, 42.7–42.9, 30933, 31068, 31152, 44.3–44.4, 32314, 32441, 46.7, 33738, 48.1, 34629–34665 | Choose the canonical direct argument or canonical companion before the three-adic comparison. The translated $(1,0,5)$ case has $v_3(f(s))=2$ and translated root valuation $2/3$. The five-adic comparison uses the actual companion. A prime in the final list can divide an earlier level. Its trace needs the good interpretation only at the end. At $81$ undo the quadratic twist on the modular action first. |
| MI 42.1–42.2, 30441–30653. ML 4.11, 3618, 56.1–56.4, 60870–61524, 57.5, 61727–61760 | Use the weak CM construction for $AB=0$. The other six invariants use the fixed symbol, radical and trace computations with the weak replacements of MI 42.1. The PA assertion ML 56.1 is not an input. The first implication of MI 42.2 transfers the deleted form after canonical normalization. Its second, pole-transfer implication is unnecessary under AH1 1.1. |
| MI 46.1, 33117–33173. ML 7.1(1), 14536–14546, 5.1, 4061–4076. GT 11.1, 3076–3127 | Finite positive histories and a maximal list of witnessed failures on a bounded array suffice. There is no induction over existence at every coefficient precision. The lower shear at $N\mid72D^3$ gives the growth estimate, and the explicit tail calculation identifies the RA rationals. |

## Checks and limitations

The three source-only arithmetic checks and their outputs are described in `NOTES.md`. Exact elimination reproduces the two symbol calculations and all 56 fixed point comparisons. The rank, sign and residue checks agree with the cited tables. The explicit large search bound in `b29f:fixed` is proved symbolically. Its Galois table was not enumerated. These computations do not verify a general Kummer, period, lifting or field-existence theorem. Those results have the hypotheses recorded above. The conclusion is a mathematical verification of the global implications under those inputs. No mechanized proof or document build is claimed.
