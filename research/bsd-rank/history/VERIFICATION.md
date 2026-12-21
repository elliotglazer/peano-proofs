# Claim inventory

**Historical record for the drafts dated 20 December 2026.** [Scope and editing](GUIDE.md) · Overview (`README.md`) · Scope (`PROJECT.md`) · [Source register](SOURCES.md) · [Computations](CHECKS.md) · [Author review](REVIEW.md) · [Findings](FINDINGS.md) · [Versions](VERSIONS.md)

This is the working inventory for Protocol A, edition 2. The review is in progress. Each long identifier in the location index (`inventory/locations.tsv`) has the form paper ID followed by the label in the TeX file. The index gives the source line, displayed number and PDF page. The cross-reference table (`inventory/applications.tsv`) includes citations with the prefix `bib`. Explicit references locate applications. The mathematical dependencies of the main assertions are recorded below. The file table (`inventory/papers.tsv`) identifies the texts and their compiled PDFs by SHA-256. Section and theorem numbers below refer to the [recorded versions](VERSIONS.md).

## RA · [Finite tests for the rank equality](../../../releases/bsd-rank-v1.0.0/rank-arithmetic.pdf)

| ID | Claim | Justification and use |
| --- | --- | --- |
| RA1 | §2 decides independence of a given rational tuple. | The abscissa height after duplication has a uniform quartic lower bound. Translation by a digit has degree at most six in the previous height estimate. Taking digits in base four makes the reverse height calculation contract. Erasing loops among bounded states gives a relation of bounded size if any relation exists. Include infinity, sign choices and the empty tuple. Used for U, W and the choices of §7. |
| RA2 | §3 approximates central Taylor coefficients given G at radius eight. | The rational approximants have separate series and logarithm error bounds. Translate from 4 to 1, bounding each translated monomial by $4^k$. The omitted Euler factors are nonzero at 1. This preserves the order and generally changes the coefficients. Ordinary modularity interprets the test externally. TZ, CM and ML have separate arithmetic uses. |
| RA3 | Proposition 4.3 guarantees a successful test at threshold $1/16$ in IΣ₁. | Hasse from TZ bounds the prime powers. The binomial mean of (5) gives an approximation at $7/4$ and deleting its upper tail restricts the index. A finite reciprocal Euler product gives a positive lower bound. This argument does not use RA2's growth input. The coefficient found here can occur after the first success at higher precision. |
| RA4 | Theorem 1.1 identifies both inequalities in arithmetic. | Apply the least number principle to the nonempty set of indices from RA3 that have some successful precision. Independence is hereditary under deletion. Hence U rules out one more point and W supplies the required tuple. A proof of U or W for all curves is still required. |
| RA5 | §§5–7 give finite moment, support and independence implications. | The moment bound gives $4r$ directions under the displayed cross moments and errors. The nonsplitting bound rules out a nonlinear minimal polynomial if at least two distinct local roots exist at each required prime. A single width defeats every short relation under the stated slope estimates. The hypotheses must hold simultaneously in the rank argument. |
| RA6 | §8 compares primitive recursive witness bounds with a weak leading coefficient inequality. | Under G and U in ordinary mathematics use finite generation, the Néron–Tate pairing, a lower height bound and lattice volume. For rank zero the regulator is 1. The implication from an IΣ₁ proof uses numerical witnessing. The refined formula is an additional assumption for the corollary. Neither the refined formula nor these external implications are used in RA1–RA5. |

## TZ · [A prime of trace zero](../../../releases/bsd-rank-v1.0.0/trace-zero.pdf)

| ID | Claim | Justification and use |
| --- | --- | --- |
| TZ1 | Theorem 1.1 constructs a good prime above an arbitrary positive input bound with trace zero. | Lemma 1.2 obtains a prime of prescribed simultaneous quadratic character by a signed norm. The diagonal modular polynomial, its reduction, real sign and odd multiplicity give the endomorphism in the final reduction argument. The exceptional set includes primes of bad reduction of the equation. Bounds apply to the equation and the threshold together. The conclusion gives one prime at a time. A density estimate needs a separate proof. |
| TZ2 | Hasse and polynomial degree identities. | The parallelogram degree rule applied to Frobenius and multiplication maps gives $4p-a_p^2\ge0$. Only finite-field operations are needed in RA3. CM and ML also use the endomorphism and degree calculations. This smaller input is independent of the prime selection in TZ1. |

## CM · Complex multiplication (`cm-rank.pdf`)

| ID | Claim | Justification and use |
| --- | --- | --- |
| CM1 | Theorem 1.1 for the thirteen displayed values of $j$. | §§15–40 combine CM2–CM5. The input is an integral short model. Test the displayed invariants exactly. Recognition uses no internal classification theorem. Return a common torsion annihilator only on central success. RA1 and the empty tuple then give U and W. Central failure by itself supplies no point. |
| CM2 | Descent from a nonzero central sum. | §15 relates the first nonzero local coefficient of an auxiliary unit to a Kummer class. A nontorsion point gives a cyclic division extension. Reciprocity, a projected unit and the norm relation give incompatible Frobenius evaluations. Use the indicated arithmetic conservation result only on the closed numerical assertion. The local and global character conventions are reviewed in the descent notes (`teams/30/cm-reciprocity-review.md`). |
| CM3 | Invariants 1728 and 0. | The square and hexagonal lattices yield their finite character sums. Weighted evaluations give integrality and period separation in the specified orders. §§2–14 also treat the quadratic subfamily. For $B=0$ use $1+\lfloor\log_{16}|A|\rfloor$ and for $A=0$ use $1+\lfloor\log_{64}|B|\rfloor$. Check the deleted Euler factors on the supplied equation. |
| CM4 | The seven further maximal orders. | §§31–37 use the seven maps of [C2](CHECKS.md#c2) to identify the lattice action. Frobenius signs and the primitive modulus are needed separately. Reduction of the modulus and integrality at 2 and 3 give the improved precision $t_0-1$. The argument for discriminant $-8$ uses its own local factors. |
| CM5 | The four remaining invariants. | §§38–40 transport along rational isogenies of degree two or three. Check both the exceptional factors at $6\Delta$ and the change of the short-model height. Equation (39.4) compares the two finite tests where the Euler supports agree and the cutoffs differ. The error margin and §40 recover $t_0$ on the original input. |
| CM6 | Theorem 43.7 and its supporting tables. | §§41–43 use two-descent to bound ranks. The printed points give lower bounds. The functional equation and derivative tests give the first nonzero coefficient. In rank two use the two independent points and central vanishing before interpreting the quadratic coefficient. The independent check [C4](CHECKS.md#c4) covers exactly the 61 squarefree inputs through 100. See [F5](FINDINGS.md#f5) for one correction. |

## PR · Height formulas for congruent number curves (`prime-rank.pdf`)

| ID | Claim | Justification and use |
| --- | --- | --- |
| PR1 | Theorem 1.1 gives both ranks of $E_{\kappa pb^2}$ for $\kappa=1,2$ and primes $p\equiv3,5,7\bmod8$. | PR2–PR9 and the end proof use CM6, and CM for the rank-zero classes $p\equiv3$, $2p$ with $p\equiv5$. Scaling the rational coordinates by $b^2,b^3$ preserves the full series and the height. For the incomplete series use the multiplier in §1 including $3$ only if it is good. |
| PR2 | §§2–3 give the point at level 32 when $p\equiv7\bmod8$. | TZ supplies algebraic quotients, CM provides the rank bound. The conjugation and reversal identities identify the trace and its factor two. The abscissa of a nonzero multiple after division by $p$ gives an explicit height bound by duplication. |
| PR3 | §§4–12 derive the index-five comparison. | Compare an inclusion of local homomorphisms with the divisor sum, retaining the direction. The differential and projection are fixed by their first Fourier coefficients. The term at the second cusp, the logarithmic singularity and the residue are tested separately. This argument alone need not give the required sign for each prime. |
| PR4 | §§13–18 give the variable-index argument in IΣ₁. | The same finite term dominates the actual intersection multiplicity. Both are measured with the height convention of §2. The comparison uses bounded charts at the cusps, rational margins for each deleted singularity and uniform convergence of the integrated finite sums. |
| PR5 | §§19–22 remove the one-sided error. | Two indices with nonzero Hecke coefficients of opposite signs give opposite bounds on the same derivative. The second construction permits a split prime square. Search for a primitive generator only after proving the trace is nontorsion. The normalized leading coefficient uses the full real locus, regulator $2\widehat h(G)$, rational torsion and local indices. |
| PR6 | §§23–28 use two ramified primes and the nontrivial genus character. | Choose the auxiliary prime with prescribed sign before using the reduction of the trace. The rank bound and height estimate give a generator. The two-prime local multiplicity agrees with the archimedean normalization for the weighted sum. A second choice of primes gives the square class of the positive central factor. |
| PR7 | §§29–32 allow the other mutual residue symbol. | Descent and the numerical comparison run for both symbols. Fixing $3$ as auxiliary prime gives an integer multiple and disposes of the denominator in §28. See [F7](FINDINGS.md#f7) for the two local corrections. |
| PR8 | §33 gives four exact examples and the count on a specified list. | Check rational points, prove primitivity from the first doubling and the two-torsion test, and isolate the only admissible odd square using a finite sum. See [C5](CHECKS.md#c5). |
| PR9 | §§34–39 give the two level-64 classes of rank one and the third of rank zero. | Track both lifts to level 64, the residue at two and the two signed cusp contributions. The point for $p\equiv3\bmod8$ uses the auxiliary prime five. At $p=3$ verify the precision-zero test directly. The sharper lower bound in §39 uses the exact common divisor on the first doubling. |
| PR10 | §§40–41 treat $d=pr$ and $2pr$ for primes of classes three and five. | The ordinary class sum gives distinct reductions at the two ramified primes. The two fixed classes when the involution has a fixed point form a pair exchanged by Frobenius. The maximal size of an independent list is one for each symbol by the descent matrix in CM6. The ordinary trace has a different factor in the height formula. |

## ML · [Finite lifting](../../../releases/bsd-rank-v1.0.0/modularity.pdf)

| ID | Claim | Justification and use |
| --- | --- | --- |
| ML1 | Theorem 20.1 recovers a weight-two form after deleting $6\Delta$ and gives G in PA. | Require absolute irreducibility on restriction to $\mathbb Q(\sqrt{-3})$, good or multiplicative reduction at 3, and good or multiplicative reduction or vanishing twisted adjoint invariants at the other excluded primes. Theorem 20.1 uses ML2–ML5. It imposes no fixed bound on the number of places where local components meet. |
| ML2 | Residual traces, selector and auxiliary primes. | §§6–9 construct the residual system, calculate its local dimensions, remove excess level, and prescribe Frobenius elements. The proof imports the arithmetic of finite extensions from DZ and DZ1 and the Artin argument from AH. The initial form must occur at the level used by the local calculation. A congruence after further deletion alone cannot establish this. |
| ML3 | Pairings and intermediate local conditions. | §§10–17 and 19 use the two degeneracy maps, the action of inertia and the sign of the node. Their purpose is to pass successively to the required component while retaining a simultaneous witness at every previous place. The common auxiliary system must support both reductions at the crossing. |
| ML4 | §18 gives a finite length argument with prescribed frames. | The local special chart has four basis elements. The count of free variables uses the kernel of the local restriction map with the extra framing variables. Theorem 18.1 uses the order of a surviving element, the determinant on the graded module, and a length inequality to rule out a missed augmentation. Theorems 18.6–18.7 and Proposition 18.8 specify the simultaneous map. |
| ML5 | §§4–5, 7–8 and 20 recover the analytic estimate. | Use the full Hecke system away from $6\Delta$, the determinant and prime power recurrence before deletion. The deleted level bound and the Fricke transform of the incomplete form give G. The proof needs no estimate on the central order. |
| ML6 | §§21–26 treat bad reduction away from three and the quartic case at three. | Take the local tangent dimension at five before the switch. For the inverted inertia at two the two exchanged lines are retained on the signed graph, so descent can be applied without the vanishing assumption in ML1. |
| ML7 | §§27–33 compare the residual primes three and five. | The two small images give theta series. Retain the prescribed signs on the crossing and remove just the extra powers introduced by the companion, including one power of a multiplicative prime. Keep the original Euler deletion set. |
| ML8 | §§34–40 treat both cubic cases at three. | The mixed direction in the quadratic condition modulo nine gives the second chart. At level 81 pass to both three-line characters and require the integral operator comparisons on one lattice. Valuations of the special element fix the order of the precision requests. |
| ML9 | §§41–46 treat level 27. | The very ramified line uses two cyclic covers. The five-torsion switch changes the local equation at three while controlling the quartic branch and previous types. The conclusion requires the whole list of Hecke tests at the companion level. |
| ML10 | §§47–55 treat level 243. | The first-order calculation in §47 explains the need for a longer tower. A common separating function, an integral local test and a signed projector are taken with the indicated tower lengths. The cyclic quotients keep one exponent while the coefficient modulus increases. See [F8](FINDINGS.md#f8). The chart count in §54 is an independent numerical consistency test. |
| ML11 | §§56–58 and Theorem 1.1 concern every nonsingular input. | Treat the exceptional invariants separately. In the remaining row the switched curve uses a single character at the specified precision and on the full lattice for a common list, including five when required. Its transformation on the lower shear gives G by ML5, since $N(D)$ divides $72D^3$. The final corollary uses the same coefficients as RA and the finite test in Proposition 4.3 there. The whole argument is in PA and remains under review. |
| ML12 | Equation (56.4) uses the anti-invariant parts of the two quadratic lists. | [F60](FINDINGS.md#f60), [C49](CHECKS.md#c49). Projection preserves the tested logarithms because the norms are rational residue units. |
| ML13 | In (27.3) the level 338 twist preserves the coefficient at three. | [F64](FINDINGS.md#f64), [C53](CHECKS.md#c53), independent verification (`teams/04/field-audit-review.md`). The two rows of Hecke differences and all three slash signs are unchanged. |

## DR · A derivative test and a two-prime descent (`derivative.pdf`)

| ID | Claim and location | Application and review |
| --- | --- | --- |
| DR1 | §§2–6 construct the genus points. | The indexing set uses the full odd squarefree discriminant. The two orders at two and the two end arrows have separate counts. In particular $b=2$ for prime discriminant and $b=1$ otherwise, with the discriminant convention of §6. Keep the two characters paired by complementary divisors until the sign is chosen. |
| DR2 | §§7–10 compare derivatives with heights. | The unsigned local majorants are used first at the trivial character. The two signs of the Hecke coefficient at level 32 force equality term by term. The remaining relation has coefficients $2,-2,1/2$ at levels $64,32,16$, respectively. Only after the middle error is zero does this force equality in the other two. The local equalities can then be summed with any genus weights. The trace heights are canonical heights on the stated rational twists. |
| DR3 | §§11–13 give the precision in Theorem 1.1. | Write $d=\kappa v$ with $v$ odd. A small auxiliary prime gives a nonvanishing opposite central factor if the trivial choice is insufficient. Use the height gap for a nontorsion trace before rounding the first derivative. The test has threshold $2^{-s}$ and absolute error less than $2^{-s-2}$, where $s=\lceil\operatorname{len}(2v/\kappa)/2\rceil+5$. The allowance for deleted primes concerns the original incomplete test. It does not change the full derivative. |
| DR4 | §14 gives rank one for a family with arbitrarily many prime factors. | The symbols between distinct primes congruent to one are positive. Each has negative symbol at the prime congruent to seven. The induction compares the trace and its entire list of proper divisor traces before taking the last quotient by two. This family also admits a direct upper bound by two-descent. |
| DR5 | §§15–18 lift the genus sum and descend Kummer classes. | Fix the good reduction field and the coefficient prime $\ell$ before the auxiliary primes $p,q$. All three act as complex conjugation on the initial field. The cyclic subgroup extensions split over $\ell$, and over the other prime when it is unramified. Norms vanish individually on the lifted summands. A translation in one factor fixes the corresponding derivative modulo $\ell$ and all factors fix the product. See [F12](FINDINGS.md#f12). |
| DR6 | §§19–20 exclude two independent rational points. | Over the torsion field, select $p$ killing the second Kummer value but preserving the first. Ramification separates the first derived class from the second point class. Select $q$ so that the two values lie on opposite nonzero eigenlines. The tame comparison gives the nonzero contributions above $q$. All other local terms vanish. The prime-to-$\ell$ degree prevents cancellation. The second proof (`teams/01/kol-ray.tex`) uses cyclic ray characters directly. |
| DR7 | §21 gives the generator and completes Theorem 1.1. | The bounded index search allows a two-torsion translation. Apply DR6 to each putative extra rational direction. Scaling by $(h^2,h^3)$ preserves all integer relations. If the test fails, the root number forces odd order at least three. The failure alone gives no upper bound on rank. |
| DR8 | §§22–25 prove Theorem 1.2. | Use the gap in DR3 to obtain exact vanishing at the first derivative, and oddness for the adjacent degrees. The finite integrals for degree three have strictly positive lower endpoints. Descent gives an upper bound of three and checks independence modulo two. The index tests then establish generation. [C6](CHECKS.md#c6) checks the three inputs. The final interval for the leading term does not imply equality. |

## MI · A determinant test for modularity (`sigma.pdf`)

Source map (`sigma-sources.tsv`) · Citations of the other papers (`sigma-links.tsv`) · Calculation (`teams/05/isigma-review.md`) · Independent review of the terminal comparison (`teams/26/itall-review.md`)

| Claim | Mathematical step | Application and checks |
| --- | --- | --- |
| MI1 | §§2–5 give integral lattices, periods and bounded tests. | Specify the actual level and the rank of the lattice. Transport to the positive pairing before using the sum of squares. Integral Hecke matrices in an arbitrary basis need not be symmetric. The prime list omits five even when five is good. |
| MI2 | §§6–13 give local torsion, charts and their actions. | Use lengths of the actual subquotients. Compute the chart different before taking a torsion splitting extension. The operator tests at the nodes require the signed action on the two components. The choice of a type at five has to survive all subsequent simultaneous tests. |
| MI3 | §§14–18 bound the Galois comparisons and the choice of primes. | Apply the Frobenius span argument to the actions at each specified precision. Include every determinant prime in the exclusions for the auxiliary primes. Check all the places in the adjoint dimension computation for the same local conditions. |
| MI4 | §§19–21 give the residual lifting hypothesis. | In full image the two inductions in (19.1) have degrees six and four. Use the actual signed pair (19.2) for each twist. An assertion about the location alone of the zeros does not control their multiplicities. AH1 supplies the proposed comparison. The prime criterion in §20 is an alternative. |
| MI5 | §§22–29 establish bounded versions of the joint length test and cubic separation. | Choose the deck exponent before the auxiliary primes and the spectral precision afterwards. Use the full lattices in that calculation. The two-line comparison needs the larger exponent in [F14](FINDINGS.md#f14). Lift each jet relation before cancelling any factor of three. |
| MI6 | §§30–39 carry out the local lowering and the exceptional cubic calculation. | The two cases at level 81 need simultaneous residual labels. The finite quadratic relation in §38 uses the discriminant after specializing three variables to zero and controls units lost on the localization. The remaining rows use the indicated components, including the ordinary projection in a nodal row. |
| MI7 | §§40–44 establish the claim for the selected curve, then for the original equation. | Use the chosen model for the residual assertion. With a switch, first prove the rank defect at the companion and then return at five. The convention in [F16](FINDINGS.md#f16) is required for level 243. For the last minors recover each omitted good coefficient using the same vector at the base level. The level divides $72D^3$. This gives Theorems 1.1 and 1.2. |
| MI8 | §45 gives an alternative comparison with smaller finite tests. | Use the trace calculation at $3a-2$ digits for an output at $a$ digits. The residual test at one level is sufficient. Establishing it uniformly would be a separate way to complete the argument. |
| MI9 | §46 gives the choice of the single input and the transfer with restricted induction. | In Theorem 46.7 select the argument of the three-adic calculation before the pole test. The auxiliary primes, deck precisions and projections depend on that argument. For a switch the five-adic proof receives the companion's actual three-adic assertion. The two finite searches may use different levels. The last corollary gives a separate sufficient certificate. |
| MI10 | §47 treats the precision of transfer and omitted primes. | When the coefficient prime is omitted, change coefficient prime on the full lattice and return to the original rational span before passing to the marked factors. See [F25](FINDINGS.md#f25). |
| MI11 | §48 gives the local translations, cubic fields and signed character. | In the exceptional translated row use root order 2/3 in Lemma 41.2, as in [F26](FINDINGS.md#f26). The two permitted choices of eigencharacter in Lemma 48.5 are checked at the ramified primes as well. See [the integration notes](../working/mi-local-notes.md). |
| MI12 | §§49–50 treat extension of maps, finite grid bounds and the integral ordinary comparison. | [F29](FINDINGS.md#f29) gives the precise domain. The integral comparison at the lifting prime uses the two specialization tests. See [the ordinary review](../teams/21/mi-ordinary-audit.md). |
| MI13 | §§51–52 give simultaneous actions and a smaller quotient for the trace test. | With odd involution and the stated common determinant, the coefficient precision is $2a-1$ and the group bound at three is 648. The seed can use 576. The index term remains. See [the Galois review](../teams/21/mi-galois-audit.md). |
| MI14 | §53 proves transfer to fixed pairs and supplies the same-exponent test at 243. | Use the corrected direct contradiction in [F30](FINDINGS.md#f30). The word computed for the joint action must be the same on all factors. See [the argument](../teams/25/mi-transfer.md) and [checks](CHECKS.md#c16). |

## AH1 · Artin holomorphy and Σ₁ induction (`ray.pdf`)

Source map (`ray-sources.tsv`) · References (`ray-links.tsv`) · Interval reduction (`teams/04/artin-review.md`) · Application (`teams/02/artin-end-review.md`)

| Claim | Mathematical step | Application and checks |
| --- | --- | --- |
| AH1.1 | §2 gives short prime intervals for a specified Frobenius element. | Apply the finite contour estimates with fixed field and conjugacy class. Convert the weighted sum to an unweighted lower bound only on intervals away from the origin. For completely split primes the class has size one. The coefficient precision may depend on the intervals. |
| AH1.2 | §§3–7 give the height inequalities and joint tests. | The choice of the input table precedes requests for additional accuracy. At every position in the finite list use the original ordinary estimates, the same gate bounds and the directional price at the requested precision. Check the convolution inequality on the whole common list before specializing. |
| AH1.3 | §§8–11 give the scalar graph comparison. | The integer computations of the jets and the archimedean upper bounds must apply to the same gate. Keep the displaced digits when using the inverse transformation. The prime calibration review (`teams/15/artin-audit-review.md`) and jet comparison (`teams/11/weak-review.md`) record their immediate inputs. No favorable degree block can be selected separately for each comparison. |
| AH1.4 | §§13–14 give Proposition 1.2 and Theorem 1.1. | The rational approximation preserves repeated endpoints. The coefficient on the diagonal is bounded using $1/9<1-e^{-1/8}<1/8$. A record for a pole gives a finite violation at the constant already fixed for its normal closure. The first-order conclusion is universal. Conservation is applied to this numerical statement. |
| AH1.5 | Apply Theorem 1.1 to the obstruction of MI4. | For the actual irreducible degree-two lift, inflation followed by twisting commutes with the two inductions and preserves irreducibility. An accepted pole record is therefore an instance of the numerical assertion of Theorem 1.1. Corollary 1.3 now gives G via MI7. Sections 12 and 15 discuss additional tests. See the [independent review of the interface](../teams/25/mi-audit.md) and the [prime exclusion](FINDINGS.md#f25). The complete upstream proof is still under review. |
| AH1.6 | §§16–17 give joint ordinary tests and finite bounds on the choices of primes. | Take one list with the indicated repeated entries. Apply the height and convolution estimates before deriving the scalar comparison. The field, packet parameters and requested accuracy precede the substitution prime. The common extension has to preserve the indicated prefixes. |
| AH1.7 | §§18–20 apply these estimates to the two residual polar tests. | The ordinary signed pair is read in a common normal field. Use the degree and character of the twisted pair for each input in MI9. Section 19 gives the arithmetic implication at the specified normalization. Section 20 checks the two signs and the effect of changing the twist. The scalar comparison is an upstream premise of this deduction. |
| AH1.8 | §21 supplies the sign condition in Proposition 11.14 and Corollary 13.9, with a perturbation bound for endpoints. | The actual heights in Definition 14.1 are nonnegative. The argument keeps repeated endpoints and allows a translated endpoint to lie arbitrarily close to another. See [F23](FINDINGS.md#f23) and the [review](../teams/12/ray-review.md). |
| AH1.9 | §§22–25 give the direct record implication, growth at a single cusp and finite approximations. | Lemma 22.1 only projects the failure record. The optional subsequence tests use a chain of bounded comparisons. See [the proof review](../teams/12/ray-completion.md). |
| AH1.10 | §26 supplies the needed test using one integer height per cell. | Proposition 26.3 conserves a numerical implication at a specified constant. Corollary 26.5 uses the restricted interval assertion on the field of that record. The upstream interval argument still needs review. See [the review](../teams/21/mi-ray-audit.md) and [checks](CHECKS.md#c16). |

## OR · Primitive level and finite tests (`order.pdf`)

Source map (`order-sources.tsv`) · Review and input versions (`teams/30/general-review.md`) · [Computation](CHECKS.md#c8)

| Claim | Mathematical step | Application and checks |
| --- | --- | --- |
| OR1 | Theorem 2.1 selects the level and the completion. | Use the finite Hecke and local comparison statements of MI, the good reduction computations of ML and the determinant conclusion of AH1 or separate vanishing for the equation. Include five in the shorter coefficient test when good. The Fricke sign is the negative of the weight-two slash eigenvalue. Equality with a separately computed geometric conductor needs a further identification. |
| OR2 | Theorem 3.1 bounds the order by the explicit parity index. | Complete before using the sign. The original witness RA3 guarantees existence. The Fourier and strip bounds use the completion at the selected divisor. The short test need only witness some index up to the bound. It does not approximate the least positive gap uniformly. |
| OR3 | Theorems 3.3 and 4.1 concern the original coefficient test. | Retain all removed factors in $L_0=MSR^2$. Translate on prefixes at the old precision before shortening the growth parameter. The comparison at radius eight gives $M'_8<2^{124}L_0^5$. |
| OR4 | Theorem 5.1 sharpens the fixed-precision estimate. | Check both deletion costs and the size range before applying the tilt. The tilted expression has both parities. The tail starts in degree $K+1$. Outside the size range use OR3. |

## RC · [The two rank comparisons](../../../releases/bsd-rank-v1.0.0/rank-comparison.pdf)

Source map (`rank-comparison-sources.tsv`) · External applications (`rank-comparison-links.tsv`) · [Notes](../working/comparison-notes.md) · Supporting papers (`GENERAL.md`) · [Computation](CHECKS.md#c8)

| Claim | Mathematical step | Application and checks |
| --- | --- | --- |
| RC1 | Lemma 1.1 and §2 fix the coefficient and point witnesses. | Apply RA1–RA4 with the same omitted Euler factors. Normalize the height matrix before making the interval choices. Check the empty tuple independently at rank zero. |
| RC2 | Lemma 3.1 uses one lag of the short comparison. | ML must control the full weighted sum on the prescribed radius, not only individual coefficients with the same weight. Use the Hasse bound of TZ2, the scalar rectangle estimate and the finite mesh chosen after fixing the exceptional primes. The short estimate for that lag still needs the input of XVI, Lemma 244.5. |
| RC3 | §4 and Proposition 5.1 imply U on the point and price estimates. | Choose the layout by conditional expectation and then select the half interval. Both comparisons must use this choice and the same entries. The sufficient matrix conditions use an upper trace and a two-sided entry bound. The error allowance is $3/4$ against a strict lower bound of $7/8$. See Part XVI, Lemma 244.2 and the tests in Proposition 244.4 for the proposed supplies. |
| RC4 | Lemmas 6.1 and 6.2 select one product. | A common numerical approximation of the individual transforms gives a code even when a list of optimizing cuts has no code. The multiplicative slack covers the approximate product and a small positive error on the product degree. This step requires a joint product estimate and an actual cut. |
| RC5 | Proposition 6.3 and Corollary 6.4 give W. | Pick the integer row for every rejected tuple in advance. Apply all three degree bounds to the same cut, with $b_0+b_2\le b/40$. The remaining coefficient is at least $b/8$. The two kernel defects must be checked separately. The proposed support and degree estimates use XIII and XIV. |
| RC6 | Theorem 1.2 and §7 give the PA implication. | Theorem 14.22 in II allows a fixed ordinary number of levels with variable numerical parameters. It permits induction on arithmetic formulas with tables, subject to its stated restrictions on extra predicates. No new model extension per axis is allowed in this application. The conclusion is an implication from the inputs (i)–(iii). |

## PG · Finite graph comparisons (`pressure.pdf`)

Source map (`pressure-sources.tsv`) · [Notes and scope](../working/pressure-notes.md) · [Computation](CHECKS.md#c8) · [Finding F18](FINDINGS.md#f18)

| Claim | Mathematical step | Application and checks |
| --- | --- | --- |
| PG1 | Lemmas 2.1 and 2.2 give the graph comparison. | Inclusion and additivity of output ranks imply contraction. One local loss per distinct place is retained. The final intersection with the vertical summand leaves the positive tail of the target. Example 2.3 shows why. |
| PG2 | Theorem 2.4, Proposition 3.1 and Corollary 3.2 separate the two penalties. | Obtain the trials at the lower penalty with a reading at the larger penalty, use the graph bound there, then decrease the output penalty before applying the distance bound. For a sequence the same trial list must propagate through every step. |
| PG3 | Theorem 4.1 gives the mixed evaluation inequality. | The trial version requires no named value of the exact vanishing degree. It keeps distinct bounds on the generic kernel and cokernel. The one-sided mixed cost estimate, specialization, endpoint and integral graph inputs must still be supplied. Section 5 justifies the IΣ₁ deduction on finite rational records. |

## IV · Approximate decompositions (`invariant.pdf`)

Source map (`invariant-sources.tsv`) · Cited results (`invariant-links.tsv`) · [Working notes](../working/invariant-notes.md) · [Checks](CHECKS.md#c10)

| Claim | Mathematical step | Application and limits |
| --- | --- | --- |
| IV1 | Theorem 2.1 and Corollary 2.2 give an approximate splitting for tilted objectives. | The sum map keeps the kernel until the rank and degree comparisons are complete. The second difference bounds the distance from the chosen maximum. Upper tests on all required new candidates are essential. |
| IV2 | Propositions 3.1 and 5.1 give bounds for images on a quotient and on a product word. | The upper endpoint uses enlargement costs, the lower one uses restriction costs. Lemmas 4.1 and 4.2 give the rank calculus without commuting numerical projections. |
| IV3 | Theorem 5.3, Corollary 5.4 and Theorem 7.1 give a replacement at a single source. | Choose tail accuracy before the rank tolerance. Apply the grade filtration and tensor errors in Lemma 5.2. All estimates use the actual shifted and normalized units. |
| IV5 | Proposition 8.1 gives a counterexample with unbounded frame dimension. | The two orientations of the two-position grid have small defects, yet the three-position rank loss after substitution is one. Theorem 7.1 now includes the dimension bound. See [F22](FINDINGS.md#f22). |
| IV4 | Proposition 6.2, Theorem 6.3 and Corollary 6.4 give simultaneous fresh tests. | The strike is chosen on the original letter. Upper bounds on the extended whole objective are inputs. The simultaneous flag argument uses a single code and countable saturation. |

## IB · Finite Ramsey bounds (`blocks.pdf`)

Source map (`blocks-sources.tsv`) · Cited results (`blocks-links.tsv`) · [Working notes](../working/blocks-notes.md) · [Checks](CHECKS.md#c10)

| Claim | Mathematical step | Application and limits |
| --- | --- | --- |
| IB1 | Lemma 2.1 and Theorem 2.2 give explicit finite bounds. | Reverse thinning allows all earlier choices but needs only a representative of each later shape. The single-arity bound uses a coded finite induction. |
| IB2 | Theorem 3.2 and Corollary 3.3 give a conservative interpretation. | Existential witness bounds give elementary agreement for Σ₁ formulas with the number cut. This agreement does not extend to arbitrary higher parameters. Proposition 3.4 gives bounded induction on traces. |
| IB3 | Theorems 4.2–4.5 and 5.1 compare expanding searches. | Eligibility of a bounded earlier record survives a later move. A fixed ambient and a weighted sum of scores allow conditional comparisons on a single record. |
| IB4 | Theorems 6.2 and 6.3 permit unbounded positive certificates. | One code of successes on tentative threshold strings suffices. Lemmas 6.1 and 6.4 explain the allowable compositions and the numerical bound used for a proposed subspace. |
| IB5 | Lemma 7.1 and Theorem 7.2 give pair laws on prescribed subquotients. | Use IV3 and IV4 on ordinary cylinders, cut a flag into bands, and compare a single promoted band with the same winner. The full collection of charged and marked inputs remains an additional hypothesis. |

## RS · Simultaneous witnesses (`reserve.pdf`)

[Working notes](../working/reserve-notes.md) · Author review (`working/reserve-review.md`) · Sources and numbered references (`reserve-links.tsv`) · [Tests](CHECKS.md#c11)

| Claim | Result | Inputs and verification |
| --- | --- | --- |
| RS1 | Lemma 2.1 and Proposition 2.2 construct a cut satisfying WKL₀ with the traces of number codes. | Compactness for finitely many spacing requirements and the finite pigeonhole principle separate coded arrays on bounded intervals. No claim of arithmetic comprehension. |
| RS2 | Lemma 3.2 and Theorem 3.3 give simultaneous witnesses for all successful indices and induction on success. | Compare maxima of possible strings of requests at adjacent reserve levels. The pattern tests have to have codes on numerical lists. The indicator on a bounded interval uses RS1. |
| RS3 | Proposition 4.1 and Theorem 4.3 apply RS2 to linear constraints. | II, Theorem 15.1 and Lemmas 15.3–15.4 and Proposition 15.5. Rational tests may have unbounded numerical witnesses. Closed affine tests use bounded numerical candidates. |
| RS4 | Lemma 5.1 and Proposition 5.2 give selection and the named reward laws. | The finite reserve recursion reaches a level above the cut. The common initial system, list bounds and jointly named tests remain inputs. |
| RS5 | Theorem 6.1, Proposition 6.2 and Corollary 6.3 treat infima and induction. | Two ranges of accuracy or a separate single test with slack give prices. Induction on the number of recovered values uses previously named prices. |
| RS6 | Theorem 7.2 and Corollary 7.3 select a nested flag with small defects. | IV, Proposition 6.2, with rational evaluations of the ordered grids and the sorted representatives. The extra cylinder estimates of IB5 are required in the application. |
| RS7 | Lemmas 8.1 and 8.2 and Theorem 8.3 give successive choices of numerical indices. | [F28](FINDINGS.md#f28) records the restrictions. The new numerical decisions must persist on extension. Lemma 8.8 needs the stated bound on the joint list. Proposition 8.9 transfers an existential numerical conclusion in the old parameters. See the [independent review](../teams/26/reserve-audit.md). |

## LW · [Rational supports and the lower rank inequality](../../../releases/bsd-rank-v1.0.0/returns.pdf)

Source map (`returns-sources.tsv`) · References (`returns-links.tsv`) · [Working notes](../working/joint-notes.md) · Author review (`working/joint-review.md`) · [Independent terminal review](../teams/10/terminal-audit.md) · [Tests](CHECKS.md#c12)

| Claim | Result | Inputs and verification |
| --- | --- | --- |
| LW1 | §§2–3 justify the powers and residual quotients on one original product. | Use the actual predicates on representatives. The original prices must precede the extension. [F21](FINDINGS.md#f21) records the failure of the shortcut using only Gaussian images. |
| LW2 | §§4–6 pass from ordered choices to a rational support. | The two choices retain the prescribed observations. Use the same aligned subspace for every supporting prime and check the surviving rank and degree on that subspace. |
| LW3 | Theorem 7.6 bounds the squared distance from the returned axis to the point by 1,024 times βR. | Apply the strict pencil to two positions at that same point with separate parameters. The three-piece degree calculation uses the two exceptional fractions simultaneously. Lemma 8.1 treats the residual-width margin. Proposition 9.1 needs exact repeated rows for the improved factor 512. |
| LW4 | Theorem 1.1 and Theorem 7.8 give independence from a simultaneous frame. | The same positive semidefinite form must evaluate all point combinations and all axes on the original action. The first scale absorbs the factor coming from the rank. Existence of these joint data is under review. |
| LW5 | Proposition 7.11 and Corollary 7.12 verify a tuple at one precision in IΣ₁ and bound the search in terms of a supplied first scale. | Use §10 for the change of normalization and the one-sided box estimate. See [F24](FINDINGS.md#f24). The argument that a successful frame exists still uses the PA construction. |

## PU · [Point sections and the upper rank inequality](../../../releases/bsd-rank-v1.0.0/point-rows.pdf)

Source map (`point-rows-sources.tsv`) · References (`point-rows-links.tsv`) · [Working notes](../working/joint-notes.md) · Author review (`working/joint-review.md`) · [Tests](CHECKS.md#c12)

| Claim | Result | Inputs and verification |
| --- | --- | --- |
| PU1 | Proposition 2.7 gives a score at least 3,843/4,096. | Select the signed comparison first and use the same layout for the later price and point tests. Account for the error in the level sign and trace. |
| PU2 | §§3–4 treat coincident poles and the ordinary comparisons. | Use the strict integral pencil on the model on which the reductions are taken. Track the same induced quotients through projection. |
| PU3 | §§5–6 give choices of base for the point comparison. | The fixed base uses a vertical displacement. The variable width admits a small full box with the associated estimates. The variant dropping that box requires control of the earlier tail. |
| PU4 | Theorem 1.1 excludes the input tuple when the point matrix has the stated trace and positivity. | The trace controls the absolute sum. Positivity or an independent absolute-sum bound is necessary in this argument. The contradiction has a margin of at least 3/4,096. Realization of both measurements on the selected sections is under review. |

## SG · [A single signed test](../../../releases/bsd-rank-v1.0.0/signed.pdf)

Source map (`signed-sources.tsv`) · References (`signed-links.tsv`) · [Research notes](../working/signed-notes.md) · Author review (`working/signed-review.md`) · [Checks](CHECKS.md#c13)

| Claim | Result | Inputs and verification |
| --- | --- | --- |
| SG1 | Lemma 2.1 evaluates the elliptic prime-power convolution. | Use the growth bound at all radii and the coefficient definitions of RA. Subtract the lower polynomial and keep its error on the line of absolute convergence. The sign of the step is negative. |
| SG2 | Lemma 3.1 gives a positive density with integrable scalar comparison. | The geometric series and the identity for the sum of logarithms of prime divisors counted with multiplicity yield the Riemann sum. Integrate the derivative explicitly to check its leading coefficient. |
| SG3 | Lemmas 4.1, 5.1 and 5.2 select the signed intervals. | The positive majorant absorbs both endpoint errors. Delete tails in the weighted quadratic forms. Distinct-cell independence computes every discrete mean. The continuous term has a same-cell error bounded by the sum of the squared amplitudes. |
| SG4 | Theorem 1.1 and §6 give a primitive recursive test in IΣ₁. | Start with any witnessed coefficient. At a decrease of index recompute the length and required precision. Corollary 1.2 gives the numerical contradiction. The joint estimates in §7 are additional geometric requirements. |
| SG5 | Theorem 8.1 and Corollary 8.2 use only finitely many rational coefficient bounds at one precision. | Check the radius change in [F27](FINDINGS.md#f27). Derive the power series identity as a polynomial identity up to the cutoff. Bound the two horizontal segments before translation. Pairwise independent bits suffice since every nonzero lag joins distinct cells. The comparison may select the two levels in each cell independently. See [the proof notes](../teams/10/signed-audit.md) and the separate review (`teams/10/signed-audit-review.md`). |

## SR · [Prime-power sums from pairs of short intervals](../../../releases/bsd-rank-v1.0.0/rectangles.pdf)

Source map (`rectangles-sources.tsv`) · References (`rectangles-links.tsv`) · [Research notes](../working/signed-notes.md) · Author review (`working/signed-review.md`) · [Checks](CHECKS.md#c13)

| Claim | Result | Inputs and verification |
| --- | --- | --- |
| SR1 | Lemma 2.1 bounds the two directed comparisons on short intervals. | Use (1.3) for both signs, restoring full weights first. Leave the designated interval as a whole summand in a positive portion of a longer average. |
| SR2 | Theorem 1.1 gives the estimates on arbitrary intervals. | Moving the longer interval costs only its two ends. Apply the kernels of SG with the signed mass and the positive mass separately. In the elliptic calculation add the one-sided term with the central multiplicity. |
| SR3 | Proposition 4.1 makes the short requirements finite. | Two rational meshes in the indicated order suffice. The maximum extra length is bounded independently of the coefficient precision. |
| SR4 | Corollaries 5.1 and 5.2 give the wave estimates. | Apply both orientations. For the lower bound use nonnegativity of the combined energy at the old width. Growth and the two short tests suffice for the analytic terms. The geometric comparison of increments is a separate input. |

## General argument

The numbered papers (`GENERAL.md`) and [supplements](RESEARCH.md) give the current arguments toward G, U and W. The source and claim tables (`GENERAL.md#evidence-and-limits`) identify the companion statements used in RC. The previous proof collection (`draft/methods.pdf`) is an earlier draft. The section on G above records the proposed proof for arbitrary inputs in ML11 and a proposed weaker-base derivation in MI and AH1. For U one needs a single system that realizes the ordinary slope gain, the horizontal cost and the local erasures for the same sections. For W the simultaneous realization must persist under conditioning, changes of coordinates and subsequent probes. The final comparisons in RA5 do not give these inputs. The [review](REVIEW.md) records further obligations.

## CE · [Heights and the first nonzero coefficient](../../../releases/bsd-rank-v1.0.0/census.pdf)

Source map (`census-sources.tsv`) · Numbered references (`census-links.tsv`) · [Research notes](../working/census-notes.md) · Author review (`working/census-review.md`) · [Checks](CHECKS.md#c14)

| Claim | Argument | Inputs and qualifications |
| --- | --- | --- |
| CE1 | Theorem 2.1 and Corollaries 2.7 and 2.9 fix a height box and produce a successful index no larger than the maximum passing length. | Use the common frame comparison in LW and the scalar coefficient in CE5. The scale review (`teams/08/review-early-height.md`) identifies the numerical parameters fixed before any analytic precision. |
| CE2 | Propositions 3.1 and 3.2 give the triangular basis and reduce U to a fixed tuple and one extra rational point. | ML, Lemma 2.4 supplies representatives. The extra point can have arbitrary height. Full generation uses both exclusions. |
| CE3 | Lemma 4.1, Proposition 4.2 and Theorem 5.1 characterize provable primitive recursive precision bounds. | Under G each successful coefficient test persists. Use the first equality in a decreasing list of indices. Compactness concerns an external family of primitive recursive bounds for the fixed theory. |
| CE4 | Sections 6 and 7 treat common names and successive quotient comparisons. | See the tower review (`teams/25/tower-review.md`) on the distinction between ground and successor choices and the source review (`teams/10/source-audit-review.md`) on imposing joint conditions before the residual operation. |
| CE5 | Theorem 8.1 provides one integer cost allowance. | The full loss at the discriminant primes is needed before omissions, as specified in the scalar review (`teams/10/scalar-constant-review.md`). |
| CE6 | Corollary 9.5 derives both signs for SR. Theorem 9.7 and Proposition 10.2 estimate the old energies. | Use the common chart in PA and the finite inequalities of SR. Positive width slack and bounds on the old support and amplitudes must be available in the cut in §10. See the [ordinary review](../teams/26/wave-pairs-audit.md). The later applications at variable heights remain under review. |

## UC · [A signed comparison on one family of point sections](../../../releases/bsd-rank-v1.0.0/upper.pdf)

Source map (`upper-sources.tsv`) · Numbered references (`upper-links.tsv`) · [Research notes](../working/upper-notes.md) · Author review (`working/upper-review.md`) · [Checks](CHECKS.md#c15)

| Claim | Argument | Inputs and qualifications |
| --- | --- | --- |
| UC1 | Sections 2–4 give the finite point comparisons. | Use the corrected angular chart with the order of multiplication fixed as in §4. The initial cap and the four product positions use the same mask. The evaluation and the lower comparison have the same point multiple. |
| UC2 | Theorem 5.14 treats one repeated marked point. | The ordinary angular trial, histogram, slab and contact data are inputs. Proposition 9.7 extends this argument to the actual product before the shift. |
| UC3 | Theorem 6.1 and Corollary 7.13 give the mixed upper comparison with excess width. | The containing kernel in the upper split controls the kernel on the mixed argument. The coefficient choice precedes the continuation on ordinary interval representatives. |
| UC4 | Sections 8–9 give the common diagonal. | Retain the actual projection loss at the windows. The terminal quotient and the original diagonal have different roles. The alternative trace test is separate from calibration in the main result. |
| UC5 | Theorem 10.1 supplies the eight signed readings, and Lemma 11.1 and SG, Theorem 1.1 imply U. | Use fixed prime exclusions and common price bounds before SG. Errors summing to at most 7/8 suffice. Existence of this numerical family in IΣ₁ is open. The PA deduction uses the geometric hypotheses of Theorem 1.1. |

## FC · Prices of flags and interpolation on an elliptic curve (`flag-costs.pdf`)

Source map (`flag-costs-sources.tsv`) · Numbered references (`flag-costs-links.tsv`) · Flag review (`teams/28/reserve-flags-review.md`) · Insertion review (`teams/28/reserve-transfer-review.md`) · [Checks](CHECKS.md#c17)

| Claim | Argument | Inputs and qualifications |
| --- | --- | --- |
| FC1 | Section 2 gives named envelopes and simultaneous upper tests for regular flags. | The interval and penalty calculations require the joint domains of RS. A general infimum over representatives need not have a trace name. |
| FC2 | Sections 3–4 give the two initial choices and the scalar comparison. | The weak argument requires a common numerical vocabulary, the arithmetic calendar, ordinary feasibility and the specified register maps. The PA formulation can use additional exact operations. |
| FC3 | Sections 5–7 compute the contribution of collisions and derive the finite law of Theorem 7.14. | Use the original subquotient on the prescribed register, both orientations, and the same local translations and prices when adding the losses. The flags with a displaced atom need the same hypotheses. |
| FC4 | Section 8 gives the quadratic polynomial and its value on the family. | The two signs act on the prescribed labels. The coordinate energies and upper tests for pairwise sums and differences are inputs. For the envelope see CA. |

## CA · A finite calibration argument for shifted heights (`calibration.pdf`)

Source map (`calibration-sources.tsv`) · Numbered references (`calibration-links.tsv`) · [Mathematical notes](../working/calibration-notes.md) · Author review (`working/calibration-review.md`) · [Checks](CHECKS.md#c17)

| Claim | Argument | Inputs and qualifications |
| --- | --- | --- |
| CA1 | Sections 2–3 give the matrix estimates and moment law for adding one column. | The chart is isometric with the metric of (1.2). Choose a single nonzero column after the small-column alternative. The law is symmetric on the formal labels. |
| CA2 | Section 4 proves the comparison at a center obtained from the gradient. | Use the fixed law on the entire grid with one competitor on every row. In (4.8) the finite difference term is controlled along complete lines. |
| CA3 | Section 5 obtains the comparison at arbitrary centers. | Small residuals suffice in the eigenvalue and scalar equations. No test for repeated eigenvalues occurs. |
| CA4 | Section 6 bounds the prescribed tree, with two justifications for induction. | Theorem 6.2 only needs the two midpoint responses in a row. Corollary 6.3 requires a common presentation through every prefix. Its hypotheses include the coordinate lower estimates and the actual geometric responses. |

## AX · [Simultaneous degree comparisons and independent rational points](../../../releases/bsd-rank-v1.0.0/axes.pdf)

Source map (`axes-sources.tsv`) · Numbered references (`axes-links.tsv`) · [Research notes](../working/axes-notes.md) · Review (`working/axes-review.md`) · [Checks](CHECKS.md#c18)

| Claim | Argument | Inputs and qualifications |
| --- | --- | --- |
| AX1 | Section 2 supplies the unphased reference at the stage used in CE §9. | Use the actual receiving quotient in LW, with strict supports and the earlier matching hypotheses. See [F31](FINDINGS.md#f31). |
| AX2 | Theorem 3.8 proves the aligned part of the common list. | The first and third groups of XIII §191.1 and the old marked observations are input. The shared degree form is fixed before selecting returns. |
| AX3 | Proposition 4.1 gives simultaneous point choices from one score table. Theorem 4.2 reduces the bare rank bound to a single return. | The bounded rational search precedes the mixed table and the selected return. The preservation of old entries and the geometric hypotheses of LW 7.6 are essential. |
| AX4 | Sections 4.3–4.6 treat positivity on four rows, mixed readings, and exact arithmetic choice of cuts. | Ensure common entries on intersections and include all the listed partial sums. Proposition 4.10 uses PA. |

## SF · Ramified local conditions in finite Witt rings (`scalar-field.pdf`)

Source map (`scalar-field-sources.tsv`) · Numbered references (`scalar-field-links.tsv`) · [Research notes](../working/scalar-field-notes.md) · Review (`working/scalar-field-review.md`) · [Checks](CHECKS.md#c18)

| Claim | Argument | Inputs and qualifications |
| --- | --- | --- |
| SF1 | Sections 2–3 present specialization on one field in IΣ₁. | Use the valuation labels, elementary integral basis algorithms and root computations of II and Vojta. |
| SF2 | Theorem 1.1 and Corollary 3.4 give a single digit test and sharpness. | Compute the cofactor through twice the required precision. Sharpness is uniform over the prime. |
| SF3 | Section 4 proves the product formula for restriction with loss bounded by one separating integer. | Equality is proved after starting higher. The intersection of the truncated ideals can give another answer. |
| SF4 | Section 5 extends the joint rows to the center and supplies the numerical coefficient tests. | The center has the stated scalar and power laws. This assertion supplies the algebra on the unremoved arrays. |
| SF5 | Theorem 6.1 and Proposition 6.2 (`scalar-field.pdf#page=10`) compute the exact exponent for one branch and for products. | After [F32](FINDINGS.md#f32), small precision is obtained by taking the minimum with d. [C20](CHECKS.md#c20) tests both the least sufficient exponent and the failure one digit below it. |

## CC · Closed choices and arithmetic cuts (`closed-choices.pdf`)

Source map (`closed-choices-sources.tsv`) · Numbered references (`closed-choices-links.tsv`) · [Research notes](../working/closed-choices-notes.md) · Review (`working/closed-choices-review.md`) · [Checks](CHECKS.md#c18)

| Claim | Argument | Inputs and qualifications |
| --- | --- | --- |
| CC1 | Theorem 2.2 constructs a simultaneous path selector preserving Σ₁ induction and the cuts of IB. | Use the original bounded Boolean comparisons. The chosen oracle and its jump have different induction properties. |
| CC2 | Section 3 transfers integer choices followed by closed diagrams by Π₃ conservation. | The record must exist in the specified cut. One extra argument above it suffices. Repeated choices are through a fixed finite number of stages. |
| CC3 | Section 4 retains the upper pressure comparisons at every sector. | Lower tests carry witnessed positive slack. Moduli for auxiliary comparisons are required at the actual integers. |
| CC4 | Section 5 optimizes successive one-sided readings on one closed domain. | The allowed score histories are bounded. Different signs require the continuity or witness hypotheses stated there. |

## OU · Simultaneous observations (`ordinary.pdf`)

Review (`working/ordinary-review.md`) · [Research notes](../working/ordinary-notes.md) · Original passages (`ordinary-sources.tsv`) · Numbered references (`ordinary-links.tsv`) · [Checks](CHECKS.md#c19)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§2–6 | On one ordinary price law, compare polynomial readings, projected local bounds, scalar lengths, held box records and shell probes. | Uses the cited local estimates and the algebraic inputs of SF. The scans and numerical tests do not reprove these. |
| §§7–8 | Lemma 7.1 confines the diagonal to the sites of the new array and the holding. Lemma 8.1 gives penalized degree cutoffs and a finite obstruction to simultaneous upper bounds. | A retained letter and independent indices are required. The penalty argument gives no general uniform approximation to each raw pressure. |
| §§9–10 | At the actual charge the budget and word estimates use the same price. Lemma 10.1 retains all specified component supports. Theorem 10.2 gives the integer record and nonempty levels of one closed tree in IΣ₁. | Requires the numerical data in §10.1. Corollary 10.3 uses one upper argument beyond the relevant cut for the full solution. |
| §§11–12 | Theorem 11.13 gives the finite word inequalities from ordinary inputs and (11.4) with its certificates. Theorems 12.4 and 12.6 concern a closed system of marked prices. | Construction of the charged packets and compatibility with the arithmetic arrows still require proof in each application. |
| §§13–14 | One can add finite observations to the same law, resample on the components and attach factors to coefficient identities with the indicated accessible labels. | A new mean need not agree with the old sample. An identity on a sum of labels need not persist after changing a factor. |

## EQ · [The Birch and Swinnerton-Dyer rank comparison in Peano arithmetic](../../../releases/bsd-rank-v1.0.0/rank-equality.pdf)

Review (`working/rank-equality-review.md`) · [Notes](../working/rank-equality-notes.md) · Original passages (`rank-equality-sources.tsv`) · Numbered references (`rank-equality-links.tsv`) · Additional locations (`rank-equality-locations.tsv`) · [Checks](CHECKS.md#c21)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1 and 5.1, Theorem 1.1 | Use ML 1.1 at the deleted level, RA 2.2, 3.1, 3.3 and 4.3 for the finite predicates and RC 1.1 to choose the least success. Deduce U and W separately by II 14.22. | Proposed PA proof. Depends on verification of the cited project arguments, including the arithmetic rules for a fixed finite number of extensions. |
| §2, Theorem 2.1 and Proposition 2.11 | Retain original point rows and incidences on one list, average on one common part of a station, use SG 1.2 at L=0. | Application review (`teams/27/uc-joint-review.md`) details the uses of PU, LW, UC, SG and the volumes. Relative estimates on the same four translates are needed. |
| §3, Propositions 3.9 and 3.11 and Theorem 3.10 | The actual strict support price, a common positive minor and two successive selections give the data of LW 7.1 with AX 3.8. | Supply review (`teams/25/pa-supply-review.md`). Requires the full cusp assertion for the prime interval and all the indicated common inputs. The least index is a number parameter. |
| §4, 4.2–4.8 | Activation, signed word, ordinary return, support, comparison of two heights and a common Gram bound give independent points. | Terminal review (`teams/25/pa-exit-review.md`). Requires the original inputs and simultaneous occurrence identities from §3, together with the specified scale increases. |
| §5.2, Lemma 5.1 and Theorem 1.2 | Combine the two determinant bounds with CE §§2, 3 and 8, then saturate a maximizing tuple. | The height bound uses the early scale, with the full allowance at discriminant primes and both marks. The checks of antecedents in §3 and §4 apply here too. |
| §5.3 | Isolate existence of a precision at the computed index. | The stronger proof-strength objective for IΣ₁ remains open. |
| §6, 6.1–6.6 | Choose the original list and band, test ordinary rows, then compare all the translates on the full inverse images. | Upper review (`teams/11/upper-audit-review.md`) and [checks](CHECKS.md#c23). |
| §7, 7.1–7.4 | Identify the metric on the selected positions and both prefixes before activation. | Metric review (`teams/16/supply-audit-review.md`). Requires the original measured input. |
| §8, 8.1–8.4 | Transport the initial cost through the simultaneous comparisons without dependence on the witness precision. | Height review (`teams/08/height-audit-review.md`). This includes the cost before the discriminant refund. |
| §9, 9.1–9.11 | Interpret the two selections and the final prefixes. Perturbation at prescribed strikes replaces a list assumption in 4.3. | Choice review (`teams/11/tower-audit-review.md`). Fixed logical depth in PA with the stated numerical presentations. See [F34](FINDINGS.md#f34). |
| §10, 10.1–10.9 | Show why unrestricted iteration of exact choices fails. Give an admissible numerical procedure, preservation of measured histories and a single strict price for the placement search. | Review of the numerical operations (`teams/11/hull-audit-review.md`). Requires the original joint presentations. |
| §11, 11.1–11.11 | Check products by comparison on two copies and a rank test. Insert a second cycle and commute the new projections with the old operators by a fresh position. | Review of the successive selections (`teams/11/selections-audit-review.md`). Uses the joint inputs of §3 before the two choices. See [C27](CHECKS.md#c27). |
| §12, 12.1–12.9 | Refine all active grades at once, reach one action on the indexed walls, and realize four path types by regular rational substitution. Compare the mixed determinant on joint products. | Grid review (`teams/11/grids-audit-review.md`). Requires the unphased restrictions and original arithmetic comparisons. Exact cycles are taken only after selection. [C30](CHECKS.md#c30). |
| §13, 13.1–13.10 | Compute the first color fraction and the square ratio in raw units. Obtain strict levels from one-sided brackets, projected lengths by two upstairs tests, and zero-price representatives ordered by predecessors. | Measurement review (`teams/11/price-audit-review.md`). Uses the original charge, specialization and progression comparisons. [C33](CHECKS.md#c33). |
| §14, 14.1–14.10 | Freeze old calls before sampling. Extend ranks at visible limits, recover fixed section targets by penalties, separate external factors and propagate the three square progressions to the actual upper tests. | Domain review (`teams/11/domain-audit-review.md`). Retains the numerical window, action, old profile and path hypotheses. [C35](CHECKS.md#c35). |
| §15, 15.1–15.5 | Order the cell comparisons, fix common low boxes, charge aggregate and individual errors separately and compare the modified calls on neutral copies. | Return review (`teams/11/return-audit-review.md`) under the activation hypotheses in §4. |
| §§16–18 | Upper lists for old sections, both mesh errors, strict margin for the vertical offset, exact shift cancellation, repeated rows and the Schur estimate. | Independent review (`teams/06/domains-review.md`) uses the original comparisons. [C39](CHECKS.md#c39). |
| §19, 19.1–19.6 | Record tie decisions at an individual prime and retain the original local observations before comparing profiles. Use the selected tilted products in the mixed pairing. | Input review (`teams/11/input-audit-review.md`) with the strict induced estimate retained. [C43](CHECKS.md#c43). |
| §20, 20.1–20.11 | Compute the signed sum on split widths. Pass to the limiting degrees and the actual induced solution. Quantify the effect of approximate periodic and axis measurements. | Kernel review (`teams/11/kernel-audit-review.md`), [C46](CHECKS.md#c46). The estimate on scalar data assumes observations on the same system. |
| §21, 21.1–21.10 | Make the pressure estimate with the original losses. Retain the lower term for each bottom in a quotient. Check the order of the cyclic readings and the boundary argument. | Review (`teams/11/neutral-audit-review.md`), [tests](CHECKS.md#c48). The two successive claims on the old and selected columns have different hypotheses. |
| §22, 22.1–22.7 | Separate the positive comparison, covariance and sparse costs. Fix one list of possible columns before multiplicities. | Review (`teams/11/wave-audit-review.md`), [tests](CHECKS.md#c50). The assertion concerns the first reference only. |
| §23, 23.1–23.15 | Order the two implications separately. Carry the old probes and the initial numerical lists through their own comparisons. Use an ordinary upper convolution for the last mixed estimate. | [F63](FINDINGS.md#f63), [C52](CHECKS.md#c52), review (`teams/16/quantifier-review.md`). The initial systems and the moving upper estimates remain inputs. |
| §24, 24.1–24.4 | The old state is fixed before the new reference. Normalize after partitioning into positive pieces and use clamped initial intervals. | Choice of reference (`teams/11/blank-audit-review.md`). The old vertical representation and approximations remain inputs. |
| §25, 25.1–25.7 | Return and read the points at rational labels. Retain all test labels for the divisor. | [F66](FINDINGS.md#f66), point review (`teams/11/landing-audit-review.md`). A common finite realization of the completed system is not asserted. |
| §26, 26.1–26.10 | Pressures on numerical selectors, changes of width, refinements and costs in the two interpretations. | [C55](CHECKS.md#c55), ambient review (`teams/16/ambient-audit-review.md`). The signed degree is a statement on the limiting system. |
| §27, 27.1–27.14 | Bound the kernel degree in the upper and lower arguments before adjusting the maps. Use the two neighbours or a common approximation of the kernel and image of a strict limiting map. | [F67](FINDINGS.md#f67), [C56](CHECKS.md#c56), kernel review (`teams/16/kernel-degree-review.md`). Application to the original joint diagrams in PA. |

## FD · Local flags and the slopes of a rational tensor factor (`discrepancy.pdf`)

Review (`working/discrepancy-review.md`) · [Notes](../working/discrepancy-notes.md) · Original passages (`discrepancy-sources.tsv`) · Numbered references (`discrepancy-links.tsv`) · [Checks](CHECKS.md#c22) · [F33](FINDINGS.md#f33)

| Claims | Argument | Scope |
| --- | --- | --- |
| Lemmas 1.1, 2.1 and Corollary 2.2 | Maximize polygonal area and split against a rational flag. Shift the regularization index to pay the intersection excess. | Requires exactly the arithmetic hypotheses of §2.1. The last comparison needs growth of the cost in the index. |
| Theorem 1.2, §3 | Compare the sorted increments to the polygon, or delete selected local jumps in the ordering argument, paying for the actual dimensions on each interval. | Numerical implication in IΣ₁ by CC 1.1. Arbitrary additional generic tilts are allowed. A complete basis after the deletions is needed on each quotient for the second estimate. |
| Lemmas 4.1–4.2, Theorem 4.3 and Corollary 4.4 | Primitive polynomial lattices and determinants give the local inequalities. The line of the rational normal curve attains the error. | The example concerns the abstract inequalities. The weighted case uses a single height multiplier on all the terms. |
| Proposition 4.5, Corollary 4.6 | Transfer to generic terms by paying the measured excess, or approximate by a split term independently at each place. | Upper tests must cover all the required competitors. |

## HC · Successive choices and convex constraints in weak arithmetic (`horizons.pdf`)

Review (`working/horizons-review.md`) · [Notes](../working/horizons-notes.md) · Assembly (`horizons-sources.tsv`) · Numbered applications (`horizons-links.tsv`) · [Tests](CHECKS.md#c24)

| Claims | Argument | Scope |
| --- | --- | --- |
| §2, 2.1–2.3 | Compare the least binned energies of earlier and later candidates by a common midpoint. | Primitive recursive Ramsey bound for simultaneous finite problems. |
| §§3–4, 3.1–3.4 and 4.1–4.4 | Thin in reverse order, separate coded arrays of intervals and evaluate winning strategies on the chosen domains. | Model argument over IΣ₁. Moves at different stages use different cuts. Whole later block codes are held fixed in decisions on earlier blocks. |
| §5, 5.1–5.6 | A left rejection is kept while solving on the right subtree. A positive-part update supplies the finite searches from weighted tests. | IΣ₁ with the given predicates. All energies used in a traversal must have a joint numerical table. |
| §6, 6.1–6.7 | Apply the midpoint comparison to the two upper prices. Compute the exact correction for a mixture of laws. Prove the cost and distance comparisons on rational flags. | Requires the indicated common setting, mixed law and bounds. Different centers can have incompatible requirements. |
| §7, 7.1–7.4 | Use the sums at strikes 0, c and 2c. Minimize at the middle coefficient of three objectives. | A subspace is available given layer prices or an admissible subspace of the required cost. The larger linear test must use the original data. |
| §8, 8.1–8.3 | Average measurements on a probability law, preserving the sign test within each experiment. Apply EQ 3.6. | The common product marginal of the labels is required. A determinant of an average does not suffice. |
| §9, 9.1–9.4 | A rational intersection table has a fixed jump on either side of its diagonal. Score averaging meets the tests on that example. | No conclusion that this obstruction occurs in the elliptic rank proof. |

## GT · Finite tests for the growth of elliptic L-functions (`growth.pdf`)

Review (`working/growth-review.md`) · [Notes](../working/growth-notes.md) · Assembly (`growth-sources.tsv`) · Numbered applications (`growth-links.tsv`) · Citations (`growth-locations.tsv`) · [Tests](CHECKS.md#c25)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–4, 1.1–4.3 | Select a single matrix for a specified field and resolution. Obtain sufficient masks for one given signed record. | A numerical failure is obtained before the sign proof. The selection does not bound the resolution. |
| §5, 5.1–5.5 | Realize the simultaneous parameters. Use domination on the same spliced tap before the product estimate. | Uses the ordinary comparison and all listed estimates. Only the numerical claims pass to IΣ₁. |
| §§6–8, 6.1–8.3 | Use a finite inverse product, construct a normalized trace on a partial eigenspace, and pass to a prescribed list of good primes. | IΣ₁. The full determinant proof uses the Frobenius and geometric action arguments. |
| §§9–10, 9.1, 10.1–10.2 | Change variables at a positive value. With the actual cusp form use the second cusp and a positive weight. | A single precision suffices for one success. The index estimate in §10 needs the good Euler coefficients on the full series. |
| §§11–13, 11.1–13.2 | Use the chosen auxiliary equation, pass between its models, shorten the list and give the failed-mask alternative for the original equation. | Lifting and comparison inputs remain under review. The extraction statement is external. |
| §14, 14.1–14.16 | Compare signed winding numbers directly, give two numerical failure implications and control a quotient by a denominator list at one radius. | Requires the linear ray and disk inputs. The two numerical implications are distinct. |

## LO · Integral orders and the lifting tests at three and five (`orders.pdf`)

Review (`working/orders-review.md`) · [Notes](../working/orders-notes.md) · Source table (`orders-sources.tsv`) · Citations (`orders-locations.tsv`) · [Tests](CHECKS.md#c26)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–5 through 5.4 | Calculate the charts, integral substitutions, special actions and interpolation before taking the interval. | Requires the principal and Kummer tables, selected free modules and descent. |
| §§6–7, 6.1–7.4 | Use a constant first minimum to bound the number of unequal layers at each end. Form the common scalar subring before taking the tangent test. | The marked order must have both tests with their stated signs. |
| §8, 8.1–8.3 | Test coverage by finite eigenspaces in the appropriate selected summand. Compare with two choices on the full integral lattice. | An improvement for the indicated covering test. Its application requires trace expressions at the chosen exponent. |
| §§9–11, 9.1–11.4 | Exhibit nonintegral sections, keep track of precision for morphisms and give an alternative for the dual identity. | The precision result assumes the existence of the orders. |
| §12, 12.1–12.9 | Integral comparison and divided difference for the mixed direction, including an alternative at height four. | Separate residual case. The defining equations are for the joint entries. |
| §13, 13.1–13.13 | Compute the exact sum-zero defects. Choose the common summand, pass to the truncated image and obtain the signed determinant implication. | Uses the stated pairing and actions. A kernel after reduction may be larger. |

## GD · Frobenius tests and finite descent for elliptic curves (`descent.pdf`)

Review (`working/descent-review.md`) · [Notes](../working/descent-notes.md) · Source table (`descent-sources.tsv`) · Citations (`descent-locations.tsv`) · [Tests](CHECKS.md#c28)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–2, 2.1–2.13 | Cyclic Frobenius classes, original traces, first digit of disagreement and integral vector tests. | Uses DZ1 and the indicated ML and MI action hypotheses. Strict equivalence needs irreducibility in 2.7. |
| §§3–4, 3.1–4.2 | Preserve a nonzero entry after changes of level. Keep the correct simultaneous subquotients on both sides. | Uses the stated orders, full actions and pairing inputs. |
| §5, 5.1–5.4 | One height for each direct or switched comparison. Conserve the two closed numerical implications. | Requires existence of the initial systems. |
| §6, 6.1–6.5 | Word bases on a localized lattice, common kernel and preliminary elementary divisors. | Distinguishes scalar relations from actual vectors. |
| §7, 7.1–7.4 | Select rows on the original lattice. Use the algebra as a module over itself for the exact order. | Commuting matrices. The lifted word must act on the full augmentation. |
| §8, 8.1–8.2 | Rational trace costs and least polynomial projector denominators. | Uses the indicated simultaneous semisimplicity. |

## BG · Search bounds and simultaneous comparisons (`games.pdf`)

Review (`working/games-review.md`) · [Notes](../working/games-notes.md) · Source table (`games-sources.tsv`) · Citations (`games-links.tsv`) · [Tests](CHECKS.md#c29)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–2, 2.1–2.4 | Simultaneous intervals for signed monotone bits and games on any fixed finite table. | One owner of each variable range within a game. |
| §3, 3.1–3.4 | Positive witnesses on unbounded existential moves, earlier approximate minimum and joint alternatives. | A strategy must keep the same response on common prefixes. |
| §4, 4.1–4.2 | Take the number of remaining rounds as another decreasing bound. A later comparison can lose a round. | The history and all required joint measurements have to survive the actual move. |
| §5, 5.1–5.4 | Exact bound for ordered intervals, price comparisons and positive trials. | A common level in correlated lists requires the indicated joint probability. |
| §6, 6.1–6.4 | Match lists of possible continuations by backward recursion on tables. | The observations required of a given start have a known finite range at that position. |

## RP · Propagation of rank estimates through a finite sequence of averages (`propagation.pdf`)

Review (`working/propagation-review.md`) · [Notes](../working/propagation-notes.md) · Source table (`propagation-sources.tsv`) · Citations (`propagation-links.tsv`) · [Tests](CHECKS.md#c31)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–2, 2.1–2.3 | Concentration of a shifted product average, choice of starting level, direct lower bound and upper contradiction. | Nonnegative shifts and rank monotonicity with step errors as in (2.3). |
| §3, 3.1 | A one-sided triangular spike and the bound on the largest convolution weight. | Optimal order for the numerical assumptions. |
| §4, 4.1–4.3 | Propagate the rank remaining outside an extra threshold test. Place a window on the resulting call deficit. | Common original measurements. The statistical transitions commute with level shifts. |
| §5, 5.1–5.2 | Explicit mesh, band subdivision, first-coordinate volume and rounding. | Assumes the price, rank and addition comparisons on the stipulated inputs. |

## SS · A quantitative search among high Gaussian levels (`search.pdf`)

Review (`working/search-review.md`) · [Notes](../working/search-notes.md) · Source table (`search-sources.tsv`) · Citations (`search-links.tsv`) · [Tests](CHECKS.md#c32)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–2, 1.1–2.2 | Uniform parameters and optimization over a common grid of prefixes. | Rational table of rank increments on the preceding cuts. |
| §§3–5, 3.1–5.3 | Estimate hits in each bin, count candidates, and control the random starting point by fixing target totals. | Uses disjointness and prescribed completions on each path. |
| §6, 6.1–6.2 | Tilt the law separately for a fixed witness, then sum over witnesses. Compare upper tails and clipped increasing payoffs. | The joint Gaussian prefix laws and the grading comparison must hold for the actual join. |
| §§7–8, 7.1–8.1 | Finite rational elimination gives one mixed plan. Discretization and primitive recursive error budgets implement the search. | Mean over scales for tables specified independently of the chosen scale. |

## AC · Integral actions and wild descent in the lifting argument for elliptic curves (`actions.pdf`)

Review (`working/actions-review.md`) · [Notes](../working/actions-notes.md) · Source table (`actions-sources.tsv`) · Direct references (`actions-locations.tsv`) · [Tests](CHECKS.md#c34)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§2–7 | Simultaneous starting system, bounded character labels, the two components and ordinary local grids, fixed covers and the change of lifting prime. | Ordinary systems (`teams/21/actions-audit-review.md`) on the specified levels and actions. |
| §§8–9 | Compute the chart different and intrinsic tangent conditions. Descend on an interval using 82 conjugates. | Local hypotheses (`teams/16/local-audit-review.md`) include a compatible exact order and the required special comparisons. |
| §10, 10.1–10.5 | Order cosets in the ramification groups, bound the final group by character weights and attain equality by a line. Recover tensor coefficients in some descended bases. | The criterion is sharp for semilinear lattices. Distinguish the separate bound for semilinear maps. |
| §11 | Return to the full module before projecting the operator, then check the conductor 243 chart and signed kernel. | Marked and terminal hypotheses (`teams/16/terminal-audit-review.md`). The multiplicity input remains that of AH1. |

## AE · Tests chosen after the scales (`adaptive.pdf`)

Review (`working/adaptive-review.md`) · [Notes](../working/adaptive-notes.md) · Source table (`adaptive-sources.tsv`) · Citations (`adaptive-links.tsv`) · [Tests](CHECKS.md#c36)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§2–3 | Repeat the entry on the unused labels. Sum the clipped rate over the remaining fractions of capacity. | Every scale, positive charts. |
| §4 | Compare full and probe optima at one reference. Continue every initial segment by a more accurate suffix. | Requires lower bounds on reference means at the continuations in dimension greater than one. |
| §5 | Transfer the graded tail bound to a mean on the same join. | Assumes the upper bound on the join rank and the stated simultaneous readings. |
| §6 | Round heights and ranks on fixed chains and use contraction at each operation. | The number of chains and leaves must be bounded before sampling. |

## FR · Finite Fricke tests (`fricke.pdf`)

Source review (`teams/21/residue-audit-review.md`) · Integration review (`working/fricke-review.md`) · [Notes](../teams/21/residue-audit-notes.md) · Sources (`fricke-sources.tsv`) · Citations (`fricke-locations.tsv`) · [Tests](CHECKS.md#c37)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§2–4 | Pass to a common faithful quotient, estimate the logarithmic derivative and round the prime and reference terms together. | The cyclic analytic and Dedekind results are inputs. |
| §§5–6 | Convert between rational cross differences and the original numerical records, in both directions at the same twist. | Keeps the full original local factors and the original field when checking a record. |
| §7 | A deficient matching gives a positive integral on a union of intervals. Select a mask by bounded prime calculations. | Resolution bounded at each requested precision. Sign supplied separately by GT 5.4. |
| §§8–9 | Recover the relative phases, the cusp identities and then the first ordinary vector. Use interpolation for a single argument per precision. | Uses the ordinary and local hypotheses listed in 8.3. Does not perform the subsequent lifting. |

## EC · Integral coefficients from approximate transformations (`coefficients.pdf`)

Review (`working/coeff-review.md`) · [Notes](../working/coeff-notes.md) · Sources (`coefficients-sources.tsv`) · Citations (`coefficients-links.tsv`) · [Tests](CHECKS.md#c38)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–2 | Use the coefficient left inverse and subtract the action of a prime on cusp periods. | Integral basis and period comparison of MI. |
| §3 | Solve for the period identities in the rational span of the tree and cycle relations. | Tests use all intermediate arguments in the prescribed products. |
| §4 | Differentiate with a periodic Cauchy kernel. Pair the ordinary edges of the modular region and use the first Fourier coefficient on a strip. | Bounds the error below the separation of unequal integers. |
| §5 | Replace the transformed differences by tests on a grid and bound the omitted Fourier tails. | Finite numerical implication in restricted induction. |
| §6 | Multiply by theta, use central Frobenius and compare through the Hecke generating range. | The given eigenvalues are asserted on the specified finite range. |

## VP · Simultaneous period equations (`vector.pdf`)

Review (`working/vector-review.md`) · [Notes](../working/vector-notes.md) · Sources (`vector-sources.tsv`) · Citations (`vector-links.tsv`) · [Tests](CHECKS.md#c40)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–2 | Use a common reduction of a central Hecke list to preserve the action equations, then solve for the period rows. | Characteristic zero. |
| §3 | Use the energy estimate of EC on the projected primitives and pair a strip of any prescribed width with the translated copies. | The lower bound can be a comparison with a formal series on the strip. |
| §4 | Impose generator relations and transport them through induction and passage to a larger subgroup. | Detection gives an injection on an irreducible source. |
| §5 | Approximate the finite grid and the moment by explicit truncations. | Arithmetic implication on finite numerical data. |

## CP · Compact modular transformations and integral cusp coefficients (`compact.pdf`)

Review (`working/compact-review.md`) · [Notes](../working/compact-notes.md) · Sources (`compact-sources.tsv`) · Citations (`compact-links.tsv`) · [Tests](CHECKS.md#c41)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–4 | Keep the required root numbers in the contour comparison. Estimate every suffix argument in the group words and their reflections. | Uses the signed linear character inputs of FR and the prime bounds of GD. |
| §§5–7 | Project integral coefficients, allow scalar twists with the actual inertia invariants and choose a finite resolution and precision. | The graph selection precedes any failure. |
| §§8–9 | Estimate the periods of a Hecke difference on finite paths and the transformations for two local types. | Additional exact projections require a detected period observation. |
| §10 | Apply the EC test and compute the reduced vector from the first coefficient table. | One comparison per range. The conclusion for all primes uses the sign for all the indicated comparisons. |

## GP · The residual sign and the first Taylor index (`estimates.pdf`)

Review (`working/estimates-review.md`) · [Notes](../working/estimates-notes.md) · Sources (`estimates-sources.tsv`) · Citations (`estimates-links.tsv`) · [Tests](CHECKS.md#c42)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–2 | Average the calibrated comparisons with their signed discrepancies down a single finite tree. | The local laws of AH1 and the adelic theorem enter before averaging. |
| §§3–5 | A positive polynomial filter concentrates the coefficient lower bound in a shorter prefix. | One finite agreement suffices for a rational success. Identifying the Taylor coefficient uses growth. |
| §6 | A positive gap can decrease at most its initial size before a meeting. Compactness gives the exact obstruction to a primitive recursive bound on a meeting. | The exclusion of the obstruction and the upper inequality remain geometric tasks. |

## OS · One quaternionic direction outside the span of rational points (`orbit.pdf`)

Review (`working/orbit-review.md`) · [Notes](../working/orbit-notes.md) · Sources (`orbit-sources.tsv`) · Citations (`orbit-links.tsv`) · [Tests](CHECKS.md#c44)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–3 | Recover each map from four left linear components. A maximum Gram determinant gives a sparse normalized direction with small old readings. | Initial rational Gram floor and single-mark estimates. |
| §4 | Saturate the tuple, bound the coordinates by a height count and normalize its Gram matrix. | Numerical normalization places no new denominator in the translation. |
| §5 | Estimate the positive and negative ends of a two-marker pencil and pay the exceptional dimensions. | Geometric inputs (`working/orbit-review.md`) on the same filtration. |

## MR · A single numerical comparison for the residual modularity of an elliptic curve (`residue.pdf`)

Review (`working/residue-review.md`) · [Notes](../working/residue-notes.md) · Sources (`residue-sources.tsv`) · Citations (`residue-links.tsv`) · [Tests](CHECKS.md#c45)

| Claims | Argument | Scope |
| --- | --- | --- |
| §§1–6 | Detect a trace discrepancy by a quotient of order at most 72. Recover the good Hecke equations and reduce to scalar local tests. | Ordinary input and finite group cases (`teams/06/modthree-review.md`). |
| §§7–10 | Match the Hecke representatives, recover one integral cusp form and project its first coefficient at the active primes. | Precisions and lowering (`teams/06/residual-review.md`). The split case uses the unramified line. |
| §§11–12 | Sample below height one. Select a single scalar twist by normalized rational grid errors before constructing masks. | The whole list is used in the preliminary calculations. |
| §13 | Obtain the defect with the numerical sign estimate, then apply lifting, descent and the switch at five where needed. | G and one nonzero coefficient under the stated inputs. U and W remain separate. |
| §§14–16 | Transport each operator at the common multiple of the levels and reverse the transport using the ordinary rank equality. Choose a row before the auxiliary prime. | Local tests (`teams/21/residue-audit2-review.md`). The argument uses the modified quotient of §2. |
| §17 | Keep one moving product in the weighted sign calculation. | Review (`teams/08/weighted-audit-review.md`). The individual estimates require the fixed analytic presentations. |
| §18 | Prove totality of construction and evaluation separately from the universal assertion for accepted evaluations. | Graph audit (`teams/16/graphaudit-review.md`), [F58](FINDINGS.md#f58), [C47](CHECKS.md#c47). Imports include the lifting and descent arguments. |
| §§19–22 | Common list of corrections, phase averages, local prices and budgets for the scalar sign comparison. | Review (`teams/21/signinputs-review.md`). Uses the indicated analytic and local results at their original inputs. |
| §§23–24 | Choose the equation before the auxiliary comparison. Return to the actual companion at five before applying the last comparison. | Arithmetic check (`teams/04/switch-audit-review.md`), [F62](FINDINGS.md#f62). |
| §§25–26 | Recover the exceptional tests at precision $3^{216}$ on the six base comparisons. Use bounded descents on both fixed cubics. | [C51](CHECKS.md#c51). The precision applies to these six comparisons alone. |

## AP · Finite adelic comparisons and simultaneous polynomial evaluations (`adelic.pdf`)

Review (`working/adelic-review.md`) · [Notes](../working/adelic-notes.md) · Sources (`adelic-sources.tsv`) · Citations (`adelic-links.tsv`) · [Tests](CHECKS.md#c54)

| Claims | Argument | Scope |
| --- | --- | --- |
| AP1 | Theorem 4.2 gives an ordinary adelic inequality on the prescribed list. | The height inequality of Er supplies the plane. Auxiliary extensions need their own witnesses. |
| AP2 | Theorem 5.3 and §§6–7 give the angular estimates, field choices and Gauss comparison. | Use the circle comparison of §11 and check each coefficient before specializing. [F65](FINDINGS.md#f65). |
| AP3 | Proposition 8.1 gives simultaneous rational values and numerical certificates in IΣ₁. | Conservation applies to the arithmetical conclusions. |
| AP4 | Proposition 17.1 gives a common numerical radius. | Additional requests use the indicated power tails. No claim for arbitrary additions of bodies after this choice. |
