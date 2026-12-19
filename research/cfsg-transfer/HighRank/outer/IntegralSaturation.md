# From integral word equations to actual words in each characteristic

This is the point where applying a generation theorem to the name of a catalogue tag could give the wrong implication. In [v2, §§23–24](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex) the carrier of an integral tag consists of matrices satisfying the *reductions of the integral equations*. A point of such a fibre is not given with a word. This note gives a direct saturation argument using matrices, homogeneous binary forms and finite rank tests. It avoids a specialization assumption on the ideal.

## 1. A homogeneous test over every field

Let $F_j(u,v)$ be homogeneous binary forms of prescribed positive degrees $d_j\le d$, including zero forms. Take $d\ge1$. Form a matrix whose columns are the coefficients in degree $2d-1$ of
$$
         u^a v^{2d-1-d_j-a} F_j,\qquad 0\le a\le 2d-1-d_j.
$$
All $2d$-rowed minors vanish if and only if the forms have a common projective root over a splitting field. If there are too few columns the condition on minors is empty.

A common root kills the columns by a nonzero evaluation. Conversely suppose there is no common root. Multiply each form by all monomials making its degree $d$. This does not add a common root. Choose one resulting nonzero form $P$ of degree $d$ and split it. At its at most $d$ distinct projective roots the other forms are not all zero. Over a field of size greater than $d$, a linear combination $Q$ misses all these roots, since at most $d$ proper hyperplanes in the scalar space cannot cover it. If necessary enlarge the splitting field. Then $P,Q$ are relatively prime. The $2d$ columns formed by multiplying these two by the degree $d-1$ monomials are independent. Indeed $AP+BQ=0$ implies $P\mid B$ by cancelling the linear factors one after another with multiplicity, and $B$ has smaller degree. These columns lie in the tested span. The rank is unchanged by extension, proving the test. Over the rationals one may use the same proof over a finite splitting extension, or just the forward implication.

In positive characteristic the existence of a root requires at most one extension of degree $d$ at a step, in the sense that the necessary degree is bounded above by $d$. Take the point at infinity if it works. Otherwise take a single irreducible factor of a nonzero dehomogenized form having a common root. Divisibility by it can be checked in the ground field. If every form is zero no extension is needed.

## 2. Adding one simple letter

Work in the determinant-inverse matrix coordinates of v2. Suppose $X$ is cut out by finitely many integral polynomials and, over every field in question, is stable on the left under the upper triangular subgroup of some integral matrix copy
$$
       \rho\colon\operatorname{SL}_2\longrightarrow\operatorname{GL}_m.
$$
The map need not be injective. Assume its entries on determinant-one matrices are integral polynomials. The assertion below refers to the point sets over splitting extensions, and gives the precise extension bound over the finite field of the given point.

The condition $g\in\rho(\operatorname{SL}_2)X$ is existence of a projective first column $(u:v)$ such that $\rho(r)^{-1}g\in X$ for a determinant-one completion $r$ of a vector on that line. Two such completions differ by right multiplication by an upper triangular matrix. In the patch $u\ne0$ take
$$
       r=\begin{pmatrix}1&0\\ v/u&1\end{pmatrix},
$$
and in $v\ne0$ take
$$
       r=\begin{pmatrix}u/v&-1\\1&0\end{pmatrix}.
$$
Substitute in the equations of $X$, homogenize each separately in its patch and multiply once more by $u$ or $v$ respectively. The extra factor makes each equation vacuous off its own patch. Together they give exactly the condition of §1. All coefficients are integral polynomials in the matrix coordinates, since the two inverse matrices are integral polynomial expressions in the displayed ratios. The output is the list of maximal minors of §1.

For repeated use the following interpretation is sufficient. The equations of the next step detect membership in the previous saturation over a finite extension. It is enough for upper triangular stability to hold *after* passing to a common extension. The proof only uses the equality of the already constructed zero sets there with the indicated sets. More explicitly, by induction an earlier equation list vanishes over a field exactly when the indicated factorization exists over some finite extension. Membership in such a union is stable under changes of completion if these factorizations are stable after extending. Vanishing descends since the coefficients lie in the smaller field. Membership ascends by the bounded root choice at the new step followed by the earlier bounded choices. Thus one does not need the intermediate word factorizations to be rational over the original finite field.

## 3. Saturating a triangular group

Suppose the following elementary matrix facts hold over the rationals and in all the relevant characteristics.

* The triangular subgroup $B=U T$ has integral membership equations giving precisely $B$ over every field. The matrices $\rho_i$ of §2 contain the signed simple letter pairs, and their upper triangular subgroups lie in $B$.
* $P_i=B\cup B n_i B=\rho_i(\operatorname{SL}_2)B$ is a group containing $B$. The group $L$ generated by the letters and torus has the Bruhat cells $B n_w B$ for a finite group of indices $W$. Along a reduced word the product of the indicated simple double cosets is its cell.

These facts are proved in [RootMatrices](RootMatrices.md) for the seven exceptional integral families and also for the underlying untwisted matrices of the four special tags. Apply §2 repeatedly, starting at $B$ and multiplying on the left by the $\rho_i(\operatorname{SL}_2)$. The previous set is always left $B$-stable because the product is equally a product of the $P_i$ followed by $B$. To avoid any subword lemma, concatenate $L_0$ copies of the list of all simple nodes, with $L_0$ the number of positive roots. Every reduced word has length at most $L_0$, hence occurs as a subsequence. Each factor contains identity. The resulting product is all of $L$ over every field in question.

Every final minor vanishes identically on every integral chart word. Indeed, substitute independent rational values in that word, with torus variables nonzero, and use the rational cell calculation and the forward implication of §§1–2. After clearing Laurent denominators the substitution is an integral polynomial zero on all such grids, hence the zero polynomial. It follows from the **defining word ideal** that every point of the integral carrier after reduction satisfies every final minor. By §§1–2 it belongs to $L$ over a bounded finite extension. Conversely every matrix word satisfies the defining equations. For a fixed point of a graph-field or half-Frobenius map we recover the required rational coordinates by the uniqueness of the cell coordinates, detailed in [FixedCells](FixedCells.md). No assumption that formation of the ideal commutes with reduction has been made.

For the short-root modules which v2 instead defines by prime-field word identities one can use the same argument over that prime field. In the test for a polynomial identity one takes the variables in a finite extension larger than the degree in every variable, with one extra nonzero value for a torus variable. This is also an independent way of using the generation assertion of v2 §23 there.

## 4. Finite bounds and arithmetic transfer

The number of saturation steps for the fixed rows is at most $8\cdot120$. Let $m$ be the representation degree and $c$ bound the degrees of the rank-one charts as polynomials in a single ratio on either patch, including inverses. For a list of $h$ equations of degree at most $D\ge1$ in the matrix and inverse-determinant entries, take
$$
 d=cD+1,\qquad h_{\rm new}\le 2^{4hd},\qquad D_{\rm new}\le 2dD.
$$
Indeed each patch adds at most one to the homogeneous degree, there are at most $4hd$ columns, and each entry has matrix degree at most $D$. Zero or redundant equations cause no difficulty. The charts have determinant one by their triangular generators or the rank-one decomposition. For an explicit arithmetic implementation, coefficient bounds can be tracked by the sum of absolute coefficients, with sums adding norms and products multiplying them. Determinants of size $2d$ increase the bound $M$ on entry norms to at most $(2d)!M^{2d}$. The product of the successive $d$ bounds the degree of the tower needed for a membership witness. Temporary splitting and rank tests may use a further splitting extension for one form at a time. These estimates measure existence, with no practical size claim.

The rational grid argument is local to a substituted word. For a word of length $\ell$ and given output degree, clear its displayed Laurent powers and use one more evaluation value than the resulting degree in each variable. For the finite ideal calculation one may equivalently use the finite word tests in v2's construction of the defining ideal. Thus no induction on a predicate asserting truth over all fields or all words is required. All fixed lists, substitutions, ranks, extension towers and products are bounded-table operations of I, Chapters 1 and 3. The intermediate extensions compare by transporting into a common finite splitting field. Only polynomial identities and matrix ranks descend.
