# Author verification of TZ, Theorem 1.1

**Scope and disposition.** I read trace-zero.tex through line 2703, including the branches unused in the PA rank comparison. I find a uniform proof in \(\mathrm I\Sigma_1\) for nonsingular integral short equations and integer \(N\ge1\). The witness is an ordinary prime \(p>\max(N,3)\) of good reduction with \(p+1\) points on the reduced curve. The estimates give a primitive recursive upper bound as a function of \(A,B,N\). I found no required edit. NOTES.md gives the independent argument for the proof obligations most likely to affect the induction strength, including the rational sign test and the order-\(p^2\) case.

This is mathematical source review and finite verification. No formal proof checker or build was used. The statements about named analytic inputs are interpreted for the specified primitive recursive families, with input bounds as in TZ 771–795, 1435–1439 and 1709–1730. They give no uniform evaluator for unrestricted program codes. The proof of the integer theorem needs only the explicit families of the paper and rational lattice parameters.

## Source and dependency boundaries

All paths below are relative to work/bsd-rank. The hashes use UTF-8 and LF.

| Source | Lines | SHA-256 |
| --- | ---: | --- |
| trace-zero.tex | 2703 | 86568b14e7534d6a542bf1992fe1df776d02aa197343f85cde122b7db4036a02 |
| teams/11/finite-release/rank-arithmetic.tex | 1645 | 7516550f8fa27b271aca48271e71a8bdd6752f73a124f7b501e0006cc9fa2eea |
| point-rows.tex | 7273 | f4ed674c16aa3407012b4f0f977e5d790873689c7da8043d2405dbbc43649669 |
| modularity.tex | 62337 | f40bfde220fb1d03f68ccbc4224702529a60b019101c15f02e5e9150ddba3ee5 |
| teams/11/corrected/rank-equality.tex | 28676 | b4c5117d60b8db5f3629a28afe44313f075b0871e49bd9284e212ce19d1c4f3f |

The direct proof of TZ uses the manuscript itself. The two links at TZ 58–60 provide historical context. I used neither reference for a mathematical inference and make no bibliographic verification claim. The source has no external input files or citation commands. The arithmetic conventions needed are finite list coding, bounded search and primitive recursion, with the computation traces justified by \(\Sigma_1\) induction. The reverse-failure argument for \(\Pi_1\) induction is explicit in NOTES.md.

For the PA use, RA 112–113 acknowledges the short-equation calculations and proves the requisite point-law and degree steps at 132–170 and 575–655. PU 272–276 uses just the degree inequality of TZ 1.29. ML 5490–5495, 5961–5966, 7628–7699, 9296–9302, 10625–10631, 36132–36139 and 46517–46549 refer to the degree, derivative, torsion, lattice and quotient calculations. The denominator degree for odd \(m\) coprime to the characteristic follows from the pair recursion and unit speed exactly as at TZ 321–358. The translated sum defining the quotient works for any finite odd kernel in characteristic zero. For a translated lattice the chord formula applies at nonzero shifts, and the tangent formula requires \(2v\ne0\). These are the pertinent scope conditions when reusing the intermediate results. The reviewed PA route through EQ 1363–1375 and 3157–3177 does not require choosing a trace-zero prime. This review does not certify other papers' applications of that prime or the full ML argument.

## Verification by line range

| TZ | Checked argument |
| --- | --- |
| 55–127, 1.1–1.2 | The last differing signed digit separates all roots. The rational floor stays close enough to the greatest root. Sign, coprimality and Frobenius on the split sums prove termination of the auxiliary search with the displayed bound. |
| 129–358, 1.3–1.4 | The ideal identities prove associativity. Finite local charts justify specialization. The coprime triple, derivative and pair recursion give all \(\ell^2\) torsion points and the polynomial square root of the denominator. |
| 360–472, 1.5–1.6 | Pole cancellation gives the target coefficients. The mismatch of orders at a putative multiple root proves smoothness. Translation and the invariant derivative prove additivity. Distinct translated poles prove the field statement. Double summation gives the dual map with the stated scaling. |
| 474–608, 1.7 | The determinant over the torsion algebra counts each subgroup \((\ell-1)/2\) times. The two exceptional families have invariant orders three and two at their special values, removing the possible poles. Two monic algebras followed by interpolation justify the quotient identities over truncated rings. |
| 609–761, 1.8 and conclusion of 1.3 | Unique simple lifts yield inverse return branches up to order \(n+1\). Equal orders in the two-element orbits force a fixed subgroup for odd total order. The degree identity excludes the positive square. The field and local order bounds are given before the induction. |
| 762–1017, 1.9–1.12 | The finite trigonometric calculation controls the geometric sums and the sine denominator. The lattice reindexing uses bounded boxes. The odd-period cosecant sum, fixed-row errors and joint tail justify the two Eisenstein normalizations. |
| 1019–1290, 1.13–1.17 | Pairing opposite vectors and differentiating with controlled remainder give the two Laurent coefficients. The integral coefficient congruences, series norm and finite shortest-vector argument give a denominator bound. The two finite meshes give a rational approximation to the invariant on either real interval. |
| 1292–1493, 1.18–1.19 | The common pole separation and explicit tail estimates give uniformly bounded series at every rational center after cancellation. The circle argument proves constancy using only finite differences at the indicated radii. |
| 1495–1603, 1.20–1.22 | The differential and chord remainders have zero principal parts. The tangent identity precedes division by the ordinate. Its use with the polynomial Bézout identity gives uniform separation. The two translated Taylor coefficients agree with the quotient formulas. |
| 1605–1731, 1.18 and 1.23 | The odd multiplication step uses both signs. At \(n=\ell\) the denominator vanishes without dividing. All earlier inversions, the Vandermonde inverse and the quotient discriminant have positive lower bounds. The strip assertion follows by the stated finite coefficient estimates and is stronger than needed for 1.1. |
| 1733–1805, 1.24 | The determinant gives integrality in the Laurent variable. The finite first-discrepancy test at \(t=e^{-2\pi m}\) justifies coefficient comparison before the degree is known. The lower triangular calculation modulo \(\ell\) gives the square congruence. |
| 1807–1861, 1.25 | Both unpaired factors have the same sign on each vertical interval. Closed nonpositivity suffices after the mesh approximation. Two small rational increments at a zero force even order and a negative leading coefficient. This yields strict negativity of \(P\) even at roots of \(R\). |
| 1863–2067, 1.26–1.27 | The finite adjunction procedures, trace-dual bound, maximal ideal lifting and bounded exit computation construct the required discrete order and all residue extensions. No compatibility choice through an infinite sequence is used. |
| 2069–2209, 1.28 | The point-ideal proof also treats repeated ordinates. The local slope and origin charts commute with reduction. Local parameters with bounded truncations handle composition at exceptional arguments of the rational maps. |
| 2211–2365, 1.29–1.30 | The general homogeneous triple includes characteristics two and three. The rational, conjugate and repeated ordinate cases contribute respectively two, zero and one pole at finite rational abscissas. The pole at infinity is simple. Polarizing degree and testing the remainder against itself give the Frobenius relation. |
| 2367–2500, 1.31–1.32 | The coefficient argument or the trace recurrence provides \(p\)-torsion. The zero derivative and degree bound give cyclicity after adjoining a single preimage. An auxiliary point outside two explicitly bounded bad sets proves that congruent inputs have congruent images. |
| 2502–2636, 1.26 and 1.33 | The normalized good model has discriminant denominator one. Two applications of congruence to the same lift give \(p^2\mid n^2+\ell\). This rules out the ramified case \(p=\ell\) as well as the nonsquare case. The field, polynomial and substitution tests have fixed primitive recursions. |
| 2638–2703, conclusion of 1.1 | The two special invariants are handled directly. The general case uses the positive signed value, reciprocity and a monic factor at the chosen residue. The chosen bound excludes both exceptional characteristic-zero roots. The search bound depends only on the original numerical inputs. |

## Exact arithmetic checks

I used rational and integer arithmetic. These checks test the identities and constants independently of the universal argument.

1. I evaluated the 64-term lower sum for \(\pi\) and the exponential section through degree nine at \(75/14\). The results exceed \(25/8\) and 200 respectively. The two rational sums at \(1/40\) give majorants below 10 and 41. At \(1/160\) the discriminant error is below \(1/4\) and the \(E_4\) majorant below 3. At \(1/2000\) the \(E_4-1\) majorant is below \(1/8\).
2. For \(B_0=5,7\) I built the signed sum polynomial recursively by replacing \(F(X)\) by \(F(X+\sqrt m)F(X-\sqrt m)\) at \(m=W^{2i}p_i\). For the discriminant, group ordered pairs by the nonempty set \(S\) of differing signs. Its absolute contribution is \(2^d |F_S(0)|^{d/2^{|S|}}\), where \(F_S\) is the corresponding sublist polynomial. Multiplying gives discriminants of 456 and 3143 bits. Both signed values are negative, are 1 modulo \(M\) and meet the claimed bound. Their absolute values have 3780 and 50720 bits. The first admissible auxiliary primes by independent search are 71 and 311. I stopped the larger signed-norm experiments before completion and make no claim for them.
3. For the diagonal I computed \(A(q)=qJ(q)\) by integral series division through \(2\ell^2\). In the product of NOTES.md §4 let \(C(t)=A(t^\ell)-t^{\ell-1}A(t)\). The power sum at order \(k\) over the roots of unity is \(\ell\sum_{j\le2\ell}[t^{j\ell}]C(t)^k q^j\). I recovered the product by Newton recursion with exact division, multiplied by the remaining factor, and removed successive powers of \(J\) from the leading end. Every resulting diagonal was monic of degree \(2\ell\), with the stated residue polynomial. Repeated gcd with the derivative gave the odd part. For example, at \(\ell=7\) it was \(X^2-16578000X-55962140625\). The case \(\ell=3\) is an additional numerical check of the formulas.
4. For primes \(5\le p\le250\) satisfying the reduction alternative and every nonexceptional residual root of the computed odd part I counted points on the model with \(t=j/(1728-j)\), \(A=3t,B=2t\), and its quadratic twist by the first nonsquare. All 512 counts were \(p+1\). In particular the case \(\ell=p=13\) has \(j=5\) and one model \(y^2=x^3+4x+7\).

| \(\ell\) | 3 | 5 | 7 | 11 | 13 | 17 | 19 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Degree of odd part | 2 | 2 | 2 | 4 | 2 | 4 | 4 |
| Curve counts checked | 48 | 54 | 94 | 102 | 48 | 60 | 106 |
| Of these at \(p=\ell\) | 0 | 0 | 0 | 0 | 2 | 2 | 2 |

5. On all smooth general Weierstrass coefficient tuples over fields of sizes 2, 3 and 5 I checked the Hasse inequality, the two unequal-abscissa roots and the equal-abscissa identities at TZ 2240–2267. There were 16, 162 and 2500 equations, with 76,478 ordered affine point pairs in total. For every smooth short equation over fields of sizes 5, 7, 11 and 13 I also checked \(t_2=t_1^2-2p\) by counting the quadratic extension with the norm character. These are 20, 42, 110 and 156 equations.
6. The source contains 56 distinct labels, no duplicate label and 88 reference commands with 44 distinct targets. All targets are present. I left the pinned source unchanged.
