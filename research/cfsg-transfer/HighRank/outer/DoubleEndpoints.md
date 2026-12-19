# Four fixed centralizers and the two presented groups

## 1. Exact input and dependence on published theorems

[The reduction](DoubleCover.md) leaves a finite nonabelian simple group $G$ with an involution $t$ in the center of a Sylow 2-subgroup and
$$
                     C_G(t)=2.A_m,\qquad m\in\{8,9,10,11\}.
$$
This is the genuine perfect double cover. To see that the notation specifies a single group, take the unique order-three lifts $p_v$ of $(1\,2\,v)$. By [Covers §2](../standard/Covers.md) they generate the group and satisfy $(p_vp_w)^2=t$ for $v\ne w$. The abstract group on these generators and $t$ with these relations, $p_v^3=1$ and $t$ central of order dividing two has order at most $m!$ by the coset bound of [Alternating §5](../standard/Alternating.md) modulo $t$. Its maps onto the perfect double covers, each of order $m!$, are isomorphisms.

Here are the ordinary finite theorems used at this endpoint.

* The two degrees nine and ten are impossible. W. Feit, [The current situation in the theory of finite simple groups](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf), ICM Nice, vol. I, p. 67, Theorem 4.4.5, gives degrees eight and eleven under the displayed central-involution hypothesis. Compare D. Gorenstein, [The classification of finite simple groups I](https://doi.org/10.1090/S0273-0979-1979-14551-8), pp. 81–82, Theorems 3 and 4. The separate degree-nine and degree-ten references are [Janko](https://doi.org/10.1016/0021-8693(71)90057-3) and [Lyons](https://doi.org/10.1016/0021-8693(72)90072-5). Only the exclusions in these two fixed degrees are used here.
* At degree eight $G\cong\mathrm{McL}$. G. Michler, [Theory of Finite Simple Groups II, Introduction](https://assets.cambridge.org/97805217/64919/excerpt/9780521764919_excerpt.pdf#page=8), p. 8, states the existence and uniqueness result of Kratzer, Lempken, Waki and Michler, Theorem 11.3.1, with Schur's covering group $2A_8$ as the centralizer of a 2-central involution of a simple group. The 2-central hypothesis was included above precisely to apply this version.
* At degree eleven $G\cong\mathrm{Ly}$. See Havas and Sims, [author text](https://staff.itee.uq.edu.au/havas/TR0416.pdf), Theorem 1, and [published chapter](https://doi.org/10.1007/978-3-0348-8716-8_14), Theorem 14.1. See also [Grüninger, Theorem 6.13](https://msp.org/iig/2010/11-1/iig-v11-n1-p03-p.pdf) for uniqueness.

These are imports of ordinary theorem statements. I checked the published statements in Feit and Gorenstein, Michler's own description of his theorem and the Havas–Sims text. This does not constitute independent verification of every step in the original classification papers or a reproduction of the computational proofs. In particular the check of the degree-eight hypothesis uses the author's introductory statement.

## 2. Matching the McLaughlin presentation

The [catalogue rule](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L497-L562) chooses [the transcribed relators](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Presentation.lean). Catalogue tag 3, zero-based index 10, uses [McLaughlin, lines 151–219](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/McLaughlin.lean#L151-L219). Its external input is John Bray's **full** [ATLAS presentation McLG1-P1](https://brauer.maths.qmul.ac.uk/Atlas/v3/pres/McLG1-P1).

I compared all fifteen words with the [full source text](https://brauer.maths.qmul.ac.uk/Atlas/spor/McL/mag/McLG1-P1.M), SHA-256 `84A601B1AECB12C3AB3B96A9F5009E94BEC5FE6E1988F9F12CFDE37512C59583`. The source letters $x,y$ correspond to $a,b$ in order. Its commutator $(r,s)$ is $r^{-1}s^{-1}rs$, expressed as `commInvInv` in the row. The auxiliary syllables are $ab^j$ for $j=1,2,-1,-2$. Thus, for example, the long twelfth relator becomes
$$
       (ab)(ab^2)(ab^{-2})(ab)(ab^{-1})(ab^2)
             (ab^{-2}ab)^2(ab^2ab^{-2}ab^2)^2.
$$
The summary omits the three redundant relations R0, R1, R2, which occur as words 8, 10, 15 in both the full source and the row. This accounts for all differences in the displayed counts.

The ATLAS demonstration gives index $22\,275$ over a subgroup centralizing $a$, then excludes the triple cover by the order of the product of the lifted standard generators. I take the full presentation result as an external finite theorem. Checking words on generators alone would establish only a surjection.

## 3. Matching the Lyons presentation

Tag 3, index 22, uses [Lyons, lines 387–514](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Lyons.lean#L387-L514). Use the original 39-generator 86-relation presentation of [Havas and Sims, Theorem 2](https://staff.itee.uq.edu.au/havas/TR0416.pdf), Theorem 14.2 in the published chapter. I compared the rendered pages 2–5 of the author text, SHA-256 `F86F7664CA00FCE8B84CC064BB474E78AFC67349D8C7E03E08384A12C2BD504A`, with the definitions and the final transcribed list. The alternate shorter presentation is unnecessary.

Retain $a,b,c,d,e,z$ in that order. The equations (6)–(10) and (45)–(72) define $5+28=33$ auxiliary symbols in terms of the retained symbols or earlier definitions. Each assignment of the retained symbols therefore has a unique extension satisfying these equations. Eliminating the 33 definitions by substitution gives an isomorphic presented group, with inverse defined on each omitted generator by its defining word. Keep (29) as a relation involving $e$. What remain are (1)–(5), (11)–(28), (29)–(44) and (73)–(86), exactly $5+18+16+14=53$ words, in order.

The conventions are $x^y=y^{-1}xy$, $(r,s)=r^{-1}s^{-1}rs$, and $r=s$ is recorded as $rs^{-1}$. In particular (26) ends with $c_4^{-1}$ on the printed right side, (32) uses $c_2 c_1^{-1}$, and (33) contains $c_3^{-1}$. In (52) the second $b^2$ follows $a^{-1}b^{-1}a^{-1}$. The tail of (53) is $dcb^{-2}dcbc$ and (56) defines $x_{129}=d^{-1}b^{-1}$. The apparent ambiguities in extracted text disappear on the printed pages. These checks use the presentation **theorem**, including the authors' identification of the presented group. I did not repeat the underlying coset enumerations.

## 4. The arithmetic step

The fixed-instance argument requires a true ordinary statement for each of the four centralizer sizes. A closed bound on $|G|$ from the centralizer size leaves only finitely many tables in each instance. For each positive table the recognition theorem and the presentation comparison give an isomorphism from the specified presented group. Choose generator images and a word $u_h$ for each element, with empty word at the identity. For every signed letter $a$, the two words $u_h a$ and $u_{h\bar a}$ represent the same element, so there is a finite sequence of the presentation moves connecting them. This is precisely the congruence assertion in the [catalogue test](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L519-L562). There are only finitely many required sequences in the entire fixed instance. Their existence gives the requisite closed witnesses for the bounded-table transfer argument. This makes no assertion that a bound on derivations for arbitrary input presentations is available.

Thus the fixed-instance imports are confined to §1 and the two full presentation theorems in §§2–3. The uniform reduction to the displayed input in §1 uses none of those imports. This note does not supply the gigantic numerical derivation lists themselves.
