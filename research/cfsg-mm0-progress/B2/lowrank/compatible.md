# A compatible twist of the section projection

Use [sections.md](sections.md). Suppose the involutions of a finite group $G$ are one conjugacy class. For each involution $i$ let $\lambda_i$ be a linear character of odd order on $H_i=C_G(i)$, transported by conjugation from a single character of $H=H_z$. This transport is well defined because linear characters are invariant under inner automorphisms.

Assume for every two distinct commuting involutions $i,j$ that
$$
                 \lambda_i|_{H_i\cap H_j}
                      =\lambda_j|_{H_i\cap H_j}.
\tag{1}
$$
In both shapes of [fusion.md](fusion.md), it suffices to require invariance of $\lambda_z$ on the centralizer of one four-group $E$ containing $z$ under $N_G(E)$. Indeed all noncentral involutions of $H$ are conjugate in $H$. In SD the noncentral involutions in $S$ are a single rotation orbit. In W, the normalizer acting on $V/Z$ inside $H$ interchanges the two types by [fusion.md §3](fusion.md). Sylow conjugacy in $H$ then gives the assertion. The action on $E$ is the full $S_3$ in both shapes, using in W the four-group of involutions in the base.

For every odd-order element $u$ with even centralizer define $\lambda(u)=\lambda_i(u)$ using any involution commuting with $u$. This is well defined. In $C_G(u)$ every involution is conjugate to one in a fixed Sylow subgroup at two. In that Sylow all commute with a central involution, so (1) gives equality. The resulting function of $u$ is conjugacy invariant.

## 1. A projected set of rows in $G$

There is an orthogonal projection $P^\lambda_G$ onto a subset of the ordinary irreducible characters of $G$, with the following property. If $a\ne1$ is a 2-element, $i$ its involution power and $C=C_G(a)$, then for every irreducible $\chi$ of $G$ and every odd-order $u\in C$,
$$
          (P^\lambda_G\chi)(au)
             =\big(\lambda_i|_C\cdot P_C
                    (\overline{\lambda_i}|_C\cdot\chi|_C)\big)(au).
\tag{2}
$$
The right side selects precisely the twists of the ordinary selected rows of $C$ by $\lambda_i|_C$. Projection still preserves the space of class functions supported on any specified union of 2-sections.

Here is a finite construction. Take the central group algebra element
$$
 b=\sum_{\substack{u\in G,\ |u|\ {\rm odd}\\|C_G(u)|\ {\rm even}}}
                   \overline{\lambda(u)}u.
$$
Choose a reduction modulo a maximal ideal over two of a finite integral ring of coefficients, as detailed in §3. On the irreducible rows of $G$, $b$ acts by algebraic integers, since these scalars are eigenvalues of its regular matrix with cyclotomic integral entries. Select the rows with nonzero reduced eigenvalue. Construct an interpolation polynomial $h$ as in [B3.2 §2](../../B3/SectionAverages.md) with the two lists partitioned according to zero or nonzero reduction. Include as well all eigenvalues of the untwisted odd-element sums on every $C_G(a)$ with $a\ne1$ a 2-element. These latter scalars are rational integers. Only differences between the two parts occur as denominators, and hence all denominators have nonzero reduction. Then $e=h(b)$ is the central idempotent of the asserted projection.

Under reduction followed by restriction to $C$, $b$ gives the reduction of
$$
            \sum_{u\in C,\ |u|\ {\rm odd}}
                    \overline{\lambda_i(u)}u.
$$
This follows from the definition and $C\le H_i$. On each irreducible of $C$ the scalar for this latter sum is the integer used in [sections.md](sections.md) for its twist by $\overline{\lambda_i}|_C$. Thus the retained reduction of $e$ gives the reduction of the central idempotent of the right side of (2), by orbit multiplication. The traces in [sections.md §§1–2](sections.md) now apply unchanged, using this local idempotent and $e$ in place of $f,e_X$. Although the coefficients may be nonreal, each idempotent is self-adjoint under conjugation of coefficients and inversion of group labels. This follows from its real zero-one eigenvalues on all simple rows. Thus the same two squared norms prove (2). The calculation with two nonconjugate 2-elements proves the section support assertion.

## 2. Induction from the involution centralizer

Let $\mathcal U$ be any space of selected class functions on $H$ supported where the unique involution power is $z$. For every $w\in\mathcal U$,
$$
         P^\lambda_G\operatorname{Ind}_H^G(\lambda_z w)
                =\operatorname{Ind}_H^G(\lambda_z w).
\tag{3}
$$
Induction is isometric on this space after twisting. Indeed conjugations between points of the support belong to $H$. At every contributing 2-part $a$ we have $C_G(a)\le H$. Apply (2) there and [sections.md (1)](sections.md) to the restriction of $\overline{\lambda_z}\chi$ in $H$. This gives pointwise agreement with the twisted projection in $H$. Reciprocity proves (3).

If the principal character of $H$ does not belong to the twisted selection, then the principal character of $G$ does not belong to $P^\lambda_G$ by (2) at $z$. This will hold for a nonprincipal twist in the semidihedral calculation. Indeed the only selected linear characters of $H$ in [sd-local.md §§3–4](sd-local.md) are $1$ and the determinant sign. At $q=3$ the additional local degrees have absolute values $2,3,4$ and do not change this statement.

## 3. Finite coefficients

Here are details to make the choice of reduction and trace operations in §1 arithmetic. Take the ordinary cyclotomic field for all the groups in use, including the roots for the odd-order projector calculations. Its conductor can be taken to be $4|G|$ with the conventions of v2. Generate a subring $A$ of that field over the integers by the root of unity and the scalar eigenvalues of $b$ on the rows of $G$. These scalars are given explicitly by the weighted class sums divided by degrees. They satisfy monic integer equations. For example, multiplication by the regular matrix of $b$ on the group basis tensored with the integral polynomial basis of the cyclotomic ring has an integer matrix, and its characteristic polynomial annihilates $b$. Reducing powers by the monic equations gives a finite additive generating list for $A$, bounded by the products of the equation degrees.

All ring operations and relations on this list are finite calculations. To see this directly, clear a common denominator in the rational coordinate matrix of the list. Decide membership in its integer span by choosing maximal independent columns. For each remaining column some nonzero maximal minor in the independent columns times that column lies in their integer span by Cramer's rule. Hence test finitely many residues for the coefficients of the remaining columns modulo the absolute minor, and solve in the independent columns by rational elimination. This also tests membership in $2A$, and hence equality in the finite ring $A/2A$ represented by binary combinations of the additive list. This ring is nonzero, since $1/2$ is not integral while all members of $A$ are integral. A maximal proper ideal of this finite ring is found by subgroup masks and multiplication tests. Its quotient is a finite field. Denominators reducing to a nonzero element may be inverted formally by fraction arithmetic, precisely as in [sections.md §1](sections.md). All the steps, including enumeration of the finite ring and ideal masks, have primitive recursive bounds in the table and ordinary character data. The proof does not posit a completed valuation ring or a global choice of places.
