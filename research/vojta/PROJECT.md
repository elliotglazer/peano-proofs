# Vojta’s conjecture over number fields

**VO-1 · Scope of the PA manuscript.** This brief fixes the target of [the paper](../../releases/vojta-v1.0.0/vojta.pdf). The [inventory](CHECKS.md) and [findings](REVIEW.md) describe the proof and its checks. The [research handoff](RESEARCH.md) preserves the working mathematics. The applicable standard is [Protocol A, edition 2 with the 16 December 2026 amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md).

## VO-PA · One arithmetic program assertion

The aim is **one informal proof in first-order Peano arithmetic**, with numerical codes even for inputs whose size, dimension or degree varies. The formula is displayed at the start of §8.1 of the [TeX](../../releases/vojta-v1.0.0/vojta.tex). Its geometric interpretation uses the following data.

* A number field $K$, a smooth proper integral variety $X/K$ of dimension $n\ge0$, a reduced effective divisor $D$ with geometric normal crossings (possibly empty) and a big line bundle $A$. Geometric irreducibility is unnecessary.
* An integer $r\ge1$, rational $\epsilon>0$ and finite set of excluded places containing the archimedean ones. A further specified finite set may also be omitted from the contact test.
* Heights of $L=K_X+D$ and $A$ in absolute normalization. Use differences of projective heights of generating lists on an integral projective modification $f:Y\to X$, with the displayed bundle identifications. Give an affine nonempty inverse open $U$ off $D$. On projective $X$ one may take the identity and let the program find the open.
* For contacts, supply a model with a closed test of generic support $D$ off the exclusions, or homogeneous equations of support $f^{-1}D$ on $Y$. In the first option a witness gives an integral affine lift with the indicated generic point. In the second, use the lift on the inverse open, normalizing its coordinates and the coefficients of each nonzero form separately. Count distinct places. The ordinary model interpretation assumes properness.

The geometric hypotheses in arithmetic are the number predicates on finite diagrams in §§1, 7.1 and 8.1. These include ring, transition and generating identities, the common function field, differential bases, local equations and a finite family of invertible Jacobian neighbourhoods giving logarithmic coordinates. Bigness can be given by independent ratios, equivalently by section growth on $X$ with the supplied projective modification. Auxiliary witnesses for the promises are existential in the assertion. They need not be inputs of the program. The program is required to work under those promises. Deciding arbitrary geometric validity is outside the claim.

For each valid input require the program to halt and return an integer $C>0$ and a proper closed $K$-subset $Z$ containing $D$. In positive dimension allow a prescribed integer $C$ of **either sign** in place of the positive output. The code for $Z$ may give its complement as a nonempty principal open inside $U$. In the projective case one may output a homogeneous cut. For each $x\notin Z$ with $F=K(x)$ and $[F:K]\le r$, require some finite list $W$ of distinct witnessed contacts satisfying

$$
h_L(x)\ \le\ \frac{\log|\operatorname{Disc} F|}{[F:\mathbb Q]}+
\frac{1}{[F:\mathbb Q]}\sum_{w\in W}\log\#\kappa(w)+\epsilon h_A(x)+C.
$$

Use the absolute field discriminant. The order of a contact, the number of branches met and the ramification index never duplicate its term. In dimension zero use the empty exceptional set and an upper bound from the finitely many embeddings. A fixed rational interval comparison expresses each weak inequality by an arithmetic formula.

## VO-G · Ordinary interpretation

For the ordinary geometric inputs and a real $\epsilon>0$, require one proper closed set over $K$ and an additive $O(1)$ for all points in the degree range. Allow different representatives of the height classes and different finite exclusions without changing that set. The error constant may depend on those choices. Use the usual full truncated sum. A field of definition containing $K(x)$ may replace it in both the discriminant and the count. The multiplicity count also gives the inequality in proximity form. These are the number field targets in [Vojta, §2](https://swc-math.github.io/aws/1998/98Vojta.pdf#page=5). This part includes the comparison between the finite presentations and the geometric conventions.

## VO-S · What is covered

There is no deliberately conditional mathematical premise beyond the stated data. The argument uses [earlier linked Peano paper proofs](SOURCES.md) for specified internal steps. The two external research projects supply statements and methods. Their conclusions and any proof-assistant computations are outside the premises.

The result sought allows every bounded-degree input $r$, with the output depending on $r$. It does not give one exceptional set for unbounded degrees, an elementary or primitive recursive complexity estimate, an efficient computation, the function field conjecture, or a strong Bombieri–Lang statement. The mathematical generator of the search is given in §8. The fixed initial proof enumeration has not been expanded. The author checks concern paper proofs, with no claim of a formal PA proof file, proof compilation or external refereeing.

## Edition

The review of 18 December 2026 covered [the source and PDF](../../releases/vojta-v1.0.0/) and the evidence in this directory. The public edition preserves the paper as reviewed. The [record of checks](COMPUTATIONS.md) distinguishes the original full comparison from the local replay for this edition. The findings for earlier publications remain attached to the versions cited.
