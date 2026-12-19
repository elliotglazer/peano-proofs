# Bounding the six classical parameters by the output order

**CL-K5 · Working argument, 18 December 2026 UTC.** Write $H$ for the fixed points of any of the six [matrix models](README.md) and $N=|H'/Z(H')|$. Then
$$
 q\le \max(3,N),\qquad r\le \max(4,2N).
$$
These are enough to recognize the output of *some* such parameter choice by primitive recursion in a given group table. No formula for $|H|$ or identification with a classical simple group is used.

## 1. Long chains of elementary matrices

For the six families take the following number $\ell$ of chain nodes.

| Family | $\ell$ |
| --- | --- |
| $A$ | $r$ |
| ${}^2 A$ | $\lfloor (r-1)/2\rfloor$ |
| $B,C,D$ | $r-1$ |
| ${}^2 D$ | $r-2$ |

Suppose $\ell\ge1$. Inside $H$ we can realize the adjacent transvections
$$
 x_i(t)=I+tE_{i,i+1},\qquad y_i(t)=I+tE_{i+1,i},\qquad
 0\le i<\ell,\quad t\in\mathbb F_q
$$
of matrices of side $\ell+1$, preserving all their multiplication relations and detecting nonidentity. The following homomorphisms on the ambient small matrix group give the required realisations on those generators. Only products of the indicated generators are claimed to lie in $H$.

* For A use the natural matrices. For C use $\operatorname{diag}(M,(M^{-1})^{\mathsf T})$. These send the generators to the corresponding positive and negative chart values.
* For B, D and ${}^2 D$, extend $M$ by an identity on any remaining coordinates of a space of dimension $r$, and use its action on **all** exterior degrees. The entries are the minors with equal-size row and column sets, zero otherwise. Multiplicativity follows by expanding the alternating products of columns, since terms with repeated indices vanish and collecting the permutations of each subset gives the two determinants. Singletons recover $M$. On $x_i(t)$ the only change is replacing $i+1$ by an absent $i$ in a subset with coefficient $t$. These are exactly the chain charts, with the corresponding reverse arrows for $y_i(t)$. In D the node for this arrow has index $r-1-i$. For ${}^2 D$ these indices are at least two, hence fixed by the fork exchange.
* For ${}^2 A$ put $M$ on the first $\ell+1$ coordinates and identity elsewhere, giving $B(M)$. Use $B(M)\gamma_A(B(M))$. The blocks are disjoint since $2(\ell+1)\le r+1$, so the formula is multiplicative and preserves the first block. Each generator maps to a product of two chart values interchanged by $\gamma_A$, and all parameters are in $\mathbb F_q$. Hence the products are fixed.

## 2. The derived subgroup and the central quotient

If $\ell\ge2$, the displayed generators all lie in $H'$. For three distinct indices write $x_{ab}(t)=I+tE_{ab}$. Using the convention $[x,y]=xyx^{-1}y^{-1}$ one has
$$
 [x_{ab}(s),x_{bc}(t)]=x_{ac}(st).
$$
All $x_{ab}(t)$ for $a\ne b$ are products of adjacent generators, by taking successively longer intervals in either direction with one parameter $t$ and the others 1. To express any desired $x_{ac}(t)$ as a commutator now choose any third index $b$. This proof works in every characteristic.

For $i\ne j$, $x_i(1)$ commutes with $y_j(1)$ by matrix-unit multiplication. For $t\ne0$, $x_i(t)$ fails to commute with $y_i(1)$ as the two products have different diagonal entries. As $y_i(1)\in H'$, the $\ell$ elements $x_i(1)$ and the identity are in pairwise distinct cosets of $Z(H')$ in $H'$. Also, for fixed $i$, all $q$ elements $x_i(t)$ yield different cosets by subtraction of their parameters. Thus $N\ge\ell+1$ and $N\ge q$. In fact the products of $x_i(t_i)$ over the even chain indices give $N\ge q^{\lceil\ell/2\rceil}$. Those factors commute, and any nonzero parameter difference is detected by the matching $y_i(1)$.

## 3. Short chains

If $\ell\le1$, the table gives $r\le4$. For $q\le3$ nothing more is needed. Suppose $q>3$. For $\ell=1$ we already have one faithful pair of two-by-two transvection subgroups in $H$. The only case with $\ell=0$ is ${}^2 A$ at $r=2$. Here take $a\in\mathbb F_{q^2}\setminus\mathbb F_q$ and $c=a-a^q$. Then $c\ne0$ and $c^q=-c$. The matrices
$$
 I+ctE_{0,2},\qquad I+c^{-1}tE_{2,0},\qquad t\in\mathbb F_q
$$
lie in the carrier by the commutator formula using its adjacent root charts over $\mathbb F_{q^2}$. They are fixed under the twisted map because the graph factor negates each of these corner parameters. These are a diagonal conjugate of the ordinary two-by-two transvection subgroups, extended by one identity coordinate. This argument includes characteristic two.

Write the faithful two-by-two pair as $x(t),y(t)$. For $s\in\mathbb F_q^\times$ set $w(s)=x(s)y(-s^{-1})x(s)$. Then $h(s)=w(s)w(-1)$ acts as $\operatorname{diag}(s,s^{-1})$ in these coordinates. Choose $s$ with $s^2\ne1$, possible by $q>3$. The commutators with $h(s)$ multiply the additive parameters of $x(t)$ and $y(t)$ by $s^2-1$ and $s^{-2}-1$, respectively. Thus both subgroups are in $H'$. The same noncommutation test gives $N\ge q$.

## 4. Bounded predicate

For $\ell\ge2$ the table gives $r\le2\ell+2\le2N$. The short-chain argument gives the remaining bounds. All calculations used finite tables, subset indices, determinants and bounded commutator or word lengths. Given an input multiplication table with $N$ elements, run CL-K1–K4 for each retained family, each $r\le\max(4,2N)$ and each prime $p$ and positive exponent $e$ at most $\max(3,N)$ with $p^e\le\max(3,N)$. Test isomorphism by bijections of tables of matching size. Both soundness and completeness for this six-family test follow, conditionally on the integral equation algorithm of H1–H5. In particular the induction predicate for recognizing a classical target in this sublist does not require an unbounded existential search for indices.
