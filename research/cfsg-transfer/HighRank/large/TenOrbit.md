# The class orbits at width ten

Use [Ten](Ten.md), with \(D=D_v\) the nine-dimensional space of binary matrices or Hermitian matrices over \(\mathbf F_4\), and with marked vectors \(t\in\mathcal A\) the matrices of rank one. Write \(E=X_v/\langle v\rangle=D^*\), identified with the dual matrix space by \(\operatorname{tr}(ab)\). This trace is binary even in the Hermitian case by transposing and conjugating. Its off-diagonal terms there are field traces, so the pairing is nonsingular. Ranks on both matrix spaces are invariant under the action of \(\Gamma_v\), transitive in each nonzero rank by the linear subgroups in Ten.

**Theorem.** The numbers of class vectors in \(\mathcal O\) are 1395 in plus type and 891 in minus type. In either case \(D_v\) is regular on the class vectors pairing to one with \(v\). The class vectors in \(v^\perp\) are as follows.

* In \(X_v\) there is \(v\), and there are both lifts over each rank-one member of \(E\).
* For \(t\) of rank one in \(D_v\), the fiber of \(p\mapsto(p,-)|_E\) at \(t\) contains precisely the sixteen points of \(I_t\) pairing to one with \(v\) in the **second** form \(\beta_t\).
* There are no class vectors in the fibers at higher ranks.

Here and below evaluation on \(E\) is defined on \(v^\perp\) since the original pairing vanishes on the line of \(v\).

## 1. The points in \(X_v\)

Take \(t=e_{11}\). The map \(T(-,t)\) of [Tensor](Tensor.md) is the contraction of the polarized determinant. Its image is the lower two-by-two block in \(E\), since the quadratic determinant of that block has nonsingular polarization. More generally the contraction at rank \(i=1,2,3\) has rank \(4,6,8\), respectively. To check this at diagonal representatives the diagonal part gives rank two in each case. Each nonzero diagonal entry gives a nonsingular off-diagonal pair on the other two labels, by the field trace pairing in the Hermitian case. This accounts for the other \(2i\) dimensions.

The image found at \(t\) is \((W_t\cap X_v)/\langle v\rangle\), by Tensor (2). Indeed all differences from \(v^\perp\) are in \(X_v\), including the line of \(v\), and the difference on a dual vector is outside. On this four-space there are 9 or 5 nonzero residues with class lifts, by [Movement (4)](Movement.md) and the type of \(v^{\perp_{\beta_t}}/\langle v\rangle\). Both lifts of each occur, also immediate by the additions in \(D\). Inside the two-by-two block the numbers of matrices of ranks one and two are \(9,6\) in plus type and \(5,10\) in minus type. For example the rank-one Hermitian matrices are the five projective points, represented by \(aa^*\), with \(a^*=\bar a^{\,T}\). Transitivity in each rank on the full dual space therefore gives all rank-one residues as class residues and excludes rank two.

### 1.1. A trace-zero subspace test

We record the action of the linear subgroup of Ten stabilizing the identity matrix in \(E\). On \(D\) it acts by conjugation, as \(\mathrm{GL}_3(2)\) or by the special unitary three-group over \(\mathbf F_4\). In each case the trace-zero hyperplane is irreducible over the binary field.

For the binary assertion any nonzero invariant subspace has a nonzero vector fixed by the upper unitriangular group by parity. Commuting with \(e_{12},e_{23}\) forces a matrix to be scalar plus a multiple of \(e_{13}\). Trace zero removes the scalar. The conjugates of \(e_{13}\) span all off-diagonal units and all diagonal differences, the latter by conjugating an off-diagonal unit by an opposite elementary addition and subtracting the other off-diagonal terms.

In the Hermitian case the vectors \(aa^*\) for **norm-one** columns \(a\) span \(D\). To see this, a form vanishing on all such columns has zero diagonal by the coordinate columns. At columns \((1,r,s)\) with \(r,s\in\mathbf F_4^\times\) this gives
\[
            \operatorname{Tr}_{4/2}(c r+d s+e\bar r s)=0
\]
for the three off-diagonal parameters. Sum first over \(s\), then separately over \(r\), using that the three units sum to zero and that three is odd. This gives \(c=d=0\), and then \(e=0\). Thus a nonzero member of an invariant subspace has a unitary conjugate with nonzero diagonal, since the special unitary group is transitive on norm-one columns by orthonormal completion and adjustment on the complement. Averaging over the diagonal determinant-one group of order nine removes the off-diagonal entries and preserves the diagonal. A trace-zero diagonal so obtained has exactly two ones. The invariant subspace therefore contains \(1+aa^*\) for every norm-one column. The annihilator of their span consists just of scalars. Indeed a form \(b\) in it satisfies \(a^*ba=\operatorname{tr}(b)\) for every such column, so \(b+\operatorname{tr}(b)1\) is zero by the spanning assertion. This proves irreducibility.

### 1.2. Excluding a full-rank residue

If a full-rank residue occurs we may take a class vector \(z\in X_v\) above the identity. Then \(v\in X_z\) by mutuality. The intersection \(D_v\cap D_z\) annihilates \(z\) and is invariant under the group in §1.1. Indeed lift each stabilizer of the residue through \(\Gamma_v\) and adjust by \(D_v\) to fix \(z\), without changing the action on \(D_v\). If nonzero, the intersection is the trace-zero hyperplane. This contains a rank-one element \(t'\), also in the Hermitian case by taking a column of weight two. But \(z\in I_{t'}\subset W_{t'}\) is then over a matrix of rank at most two, by the translated block computation of §1.

Thus \(D_v\cap D_z=1\), giving \(X_v=X_z\) by [Lift (1)](Lift.md), which uses only incidence. All full-rank residues occur by transitivity. Take another one equal to the block diagonal matrix with first entry one and lower block
\[
                      \begin{pmatrix}0&1\\1&1\end{pmatrix}.
\]
It and its difference from the identity have ranks three and two, respectively. A class lift belongs to \(X_z\), so its sum with \(z\) is a class vector by the additions at \(z\), contrary to the rank-two exclusion.

This proves the first part of the theorem. Put \(n_0=|\mathcal O\cap X_v|\). We obtain \(n_0=99,43\) respectively, since there are \(7^2\) or \((4^3-1)/3\) rank-one matrices.

## 2. Multiples in the other fibers

For a nonzero \(\mu\in D\) the fiber in \(v^\perp\) is a coset of \(X_v\), with 512 singular members since its norm is toggled by some element of \(X_v\). Write \(N_i\) for the number of class vectors in such a fiber with \(\mu\) of rank \(i\). This is independent of the choice by Ten. We claim
\[
                N_1=16a,\qquad N_2=64b,\qquad N_3=512c,\qquad
             1\le a\le31,\quad 0\le b\le8,\quad c\in\{0,1\}.             \tag{1}
\]

By Tensor (2) the differences under \(D\) modulo \(v\) have the ranks computed in §1 at \(\mu\). Thus every orbit has order divisible by the corresponding power of two. At rank three the only possible nonzero stabilizing member is \(\mu\), by alternation and the contraction rank eight. Write the singular member in the coordinates of Tensor (2) as \(p=\lambda v+a_\mu+d,\ d\in E\). Its difference under \(\mu\) is \((a_\mu,d)v=f_v(\mu)v\) by the norm equation. This is \(v\) at rank three. Hence the full group acts freely and the orbit fills these singular vectors.

For rank one take \(\mu=t\). In \(W=W_t\) the members of this fiber are exactly those with \(\beta_t(p,v)=1\). Indeed the difference \(a_t\) on a dual vector is one of these and projects to parameter \(t\). The kernel of the fiber map on \(W\) is \(W\cap X_v=v^{\perp_{\beta_t}}\). Of these 32 members of \(W\) precisely sixteen are class vectors, since addition of \(v\) toggles the second norm. All 32 are singular in the original form. This proves both bounds on \(a\).

**In minus type \(a=1\).** A class vector \(p\) of parameter \(t\) is fixed by \(t\) by the norm calculation above, so lies in \(F=W^\perp\). Suppose \(p\notin W\), and let \(z\ne0\) be its image in \(U=F/W\). This image is also that of \(p+a_t\in X_v\cap F\), so \(A_v z=0\) by [Clifford §4](Clifford.md). Write \(S=W\cap X_p\). As in [Movement (5)](Movement.md),
\[
                     S^{\perp_{\beta_t}}=(t-1)X_p\le S
\]
because \(t\) fixes \(p\). Hence \(S\) contains a maximal polar-isotropic three-space \(J\), by extending its radical in the symplectic quotient. The kernel of the second norm on \(J\) is a plane, since the form has minus type. Each nonzero vector \(u\) of this plane is a class vector in \(X_p\). Thus \(p\in X_u\cap F\) and \(A_u z=0\) by the same Clifford calculation. The vectors \(u\) together with \(v\) annihilating \(z\) span a totally singular space by the Clifford square identity. Its dimension is at most two. Consequently \(v\) lies on that plane, so \(p\in X_v\), impossible in a nonzero fiber.

## 3. A small Fourier bound

Let \(n=|\mathcal O|\), let \(B\) count class vectors pairing to one with \(v\), and put \(r=n-2B\). For \(z\in V\) let
\[
                  F(z)=\sum_{p\in\mathcal O}(-1)^{(p,z)} .
\]
It equals \(r\) on \(\mathcal O\). Summing its square over all \(V\) gives \(2^{20}n\), since distinct summands cancel on summing over \(z\) by nonsingularity. Keeping just the class vectors gives
\[
                                  |r|\le1024.                           \tag{2}
\]
Now choose \(z\in X_v\cap\mathcal O\) above \(e_{11}\) of \(E\). Both \(z,z+v\) are class vectors. Averaging the two values of \(F\), as in [Six (6)](Six.md), gives
\[
                   r=\sum_{p\in v^\perp\cap\mathcal O}(-1)^{(p,z)}.
\]
If \(h_i\) counts rank \(i\) matrices of \(D\), and \(j_i\) counts those of rank \(i\) with entry \(11\) equal to one, it follows that
\[
       r=n_0+\sum_i(h_i-2j_i)N_i,\qquad
       B=2\sum_i j_i N_i,\qquad n=n_0+\sum_i(h_i+2j_i)N_i.             \tag{3}
\]
Indeed the number in \(v^\perp\) is \(n-B\), and subtracting \(r=n-2B\) gives the second formula.

| Sign | \(h_1,h_2,h_3\) | \(j_1,j_2,j_3\) |
|---|---|---|
| plus | \(49,294,168\) | \(16,144,96\) |
| minus | \(21,210,280\) | \(16,80,160\) |

In plus type there are \(7\cdot6\cdot4\) invertible matrices. In minus type rank two gives a choice of 21 radical lines and ten nonsingular forms on the quotient. The remaining totals follow by subtraction. With entry \(11\) one there are sixteen choices for the other entries of the first row and column. Pivoting leaves an arbitrary two-by-two matrix of rank one less, giving the last column from §1.

In minus type use \(a=1\). Equations (1) and (3) give
\[
                r=-133+3200b-20480c.
\]
If \(c=1\) the closest choices \(b=6,7\) give \(-1413,1787\), both impossible by (2). Hence \(c=0\) and (2) gives \(b=0\). Then \(B=512\) and \(n=891\).

In plus type the formulas are
\[
 \begin{aligned}
           r&=99+272a+384b-12288c,\\
           n&=99+1296a+37248b+184320c.
 \end{aligned}
\]
Counting the incidences of \(\mathcal O\) with \(\mathcal T\) gives \(49n=35|\mathcal T|\). Thus
\[
                         4+a+3b\equiv0\pmod5.                          \tag{4}
\]
At \(c=1\), (2) forces \(b=8\) and \(a=30,31\), since even \(a=31,b=7\) gives \(-1069\). Both choices fail (4). At \(c=0\) the bound gives \(b=0,\ 1\le a\le3\) or \(b=1,\ 1\le a\le2\). Only \(a=1,b=0\) satisfies (4). This gives \(B=512\) and \(n=1395\).

In both cases freeness from Tensor §2 now gives regularity on the class vectors dual to \(v\). The lower bound from \(W_t\) in (1) is an equality and accounts for the whole first-rank fiber. This proves the theorem.

## 4. Checks and scope

The theorem uses [Ten](Ten.md), SHA-256 **6A4E9FEB5CE1EFA7CB18BBA8FCFE7CCC51ADA704736515CD8E0FB2575D20B753**, and its predecessors. The proof of §1.1 requires the norm-one orbit in the special unitary group, and the spanning argument includes only those columns. Formula (2) uses a sum over the whole 20-dimensional space, where the transform need not be constant outside the class. In (3) the average over the two lifts imposes perpendicularity to \(v\) without an assumption on the number of orbits on pairs. The upper bound \(a\le31\) uses actual missing class points in \(W_t\).

The numerical conclusions determine a pair of opposite charts. A group identification still requires comparing their two actions.
