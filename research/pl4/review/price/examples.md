# Four adversarial tests for the sweep and pin calculation

Original mathematical note and reproducible diagnostics, 17 December 2026 UTC. Stable IDs PR-X01–PR-X05. The review is of A0 and the changes specified in [the support note](support.md) and [the sweep note](sweep.md). These are supplementary checks. The paper proofs require no computation from this note.

## PR-X01. Full constant pin data can admit a pole

In the convention of `pins.tex` 43–60 and `pole:paired`, take independent $x,y,X,Y$ over $k=\overline{\mathbb Q}$ and an algebraic closure $F$ of their rational function field. In $F((s))$ put
\[
                   S=s^{-1}+\frac{x^2}{2}s .
\]
Use the three triples of full traces $(a,b,d)$
\[
            (S,y,S),\qquad (X,Y,y),\qquad (X,S,Y).
\]
Solve $c^2-ab c+a^2+b^2-2-d=0$ in each row. In rows one and three the discriminant $(a^2-4)(b^2-4)+4(d-2)$ has leading term respectively $(y^2-4)s^{-2}$ and $(X^2-4)s^{-2}$. Both are nonzero. Either square root of the leading scalar extends to a Laurent root with initial exponent $-1$, by division by twice that scalar root in the coefficient recursion. The middle root is constant. One can realize actual determinant-one pairs over this field of Laurent series. The discriminant $a^2-4$ has a square root for the same reason in the first row and has a constant root in the other rows. Diagonalize the first generator, solve for the two diagonal entries of the second using $b,c$, choose upper right entry $1$, and recover the lower left entry by its determinant. In particular every further word has a Laurent reading and the full word identities hold.

Now all incidence matches are equalities of power series with finite principal parts. The **nine zeroth coefficients of the paired legs** are exactly the specified pin entries because
\[
            P_A=S^2=s^{-2}+x^2+\frac{x^4}{4}s^2
\]
on the first bar. Every ordinary $f(L)$ allowed at the pin survives. But the allowed mixed test
\[
           b_{A,0}^{\,2}-4b_{A,-2}b_{A,2}
\]
vanishes, and the pole persists. This refutes the weakening in which the $Q$ part of `cl:pinlist` is removed before taking support. It does not obstruct applying ordinary fractions **after** the vacuum step, where the negative modes vanish. The example tests the distinction between the constant coefficient of a paired product and the product of the two separate constants.

For the finite diagnostic choose $x=1,3,4,7/11,-13/7$ separately and $(y,X,Y)=(5/2,10/3,247/48)$. These rational inputs only test the identities. The independent general example above uses transcendentals. The two leading roots and the constant discriminant root can now be chosen as $3/2,8/3,229/18$ and their negatives. The code expands each nonconstant discriminant root through order 17 and checks the cubic equation through order 12. All possible missing factors start above that order since the other factor has pole order at most one. Adding $s^4$ to the third trace must break the identity, even though $z^2=uvw$ alone still holds. Both signs in each row give 30 tests, all of which detect this perturbation. The mixed test vanishes for each of the five assignments.

## PR-X02. Determinant identity for the four matrix columns

There is a direct verification of `cl:fourmatrix` in `cloud-regular.tex` 404–472. For raw matrices $A,B$ write $a=\operatorname{tr}A,\ b=\operatorname{tr}B,\ c=\operatorname{tr}(AB)$ and $d=\det A,\ e=\det B$. In the coordinate order $11,12,21,22$,
\[
\begin{split}
       \det[1,A,B,AB]&=\det(AB-BA)\\
                      &=abc-a^2e-b^2d-c^2+4de .
\end{split}
\]
For the first equality pass to the fraction field of the polynomial ring in eight independent entries and diagonalize $A$ after adjoining one root. Conjugation on the column space has determinant one, since left multiplication has determinant $(\det U)^2$ and the right multiplication contributes its inverse. With eigenvalues $\lambda,\mu$ and off-diagonal entries $r,s$ of $B$, both determinants are $(\lambda-\mu)^2rs$. Polynomial identity gives the first equality before any choices of frame. For the second use $\operatorname{tr}(AB-BA)=0$, so the determinant equals $-\operatorname{tr}((AB-BA)^2)/2=\operatorname{tr}(A^2B^2)-\operatorname{tr}((AB)^2)$. Expanding the squares by Cayley–Hamilton gives the expression displayed.

In the normalized columns divide the determinant by $a^2b^2$. The product of the last expression with the expression of opposite mixed sign equals
\[
          (de)^2\big((t_1+t_2+t_3-4)^2-t_1t_2t_3\big),
          \qquad (t_1,t_2,t_3)=(a^2/d,b^2/e,c^2/(de)).
\]
A product unit implies each factor is a unit. Thus the four displayed matrices give the desired basis over the ordinary localization itself. The proof in `cl:fourmatrix` obtains this result by local frames and finite free extensions. Either argument avoids needing a representation-theoretic projectivity theorem.

The program independently expands the columns by permutations and computes the trace expression. It records a monomial by the integer whose base-eight digits are the exponents of the eight entries. All total degrees are at most four, so no carries occur. The determinant has 17 nonzero monomials. Reversing the sign of the mixed term leaves 15 nonzero coefficients in the failed equality.

## PR-X03. Euler shifts of adjacent tiles

The affine sweep proof `cl:tiles` uses the shift $m-1$ at a face with $m$ contact intervals. With no proper intervals the shift is $-1$, covering both birth and death. For a trivalent tiling, $m$ counts transitions from absent to present in the cyclic list of neighbors. For two adjacent faces $i,j$, let $u,v$ be the two old neighboring statuses immediately before and after their common edge. Both faces see the same two statuses, possibly in reverse order, by trivalence. Adding $i$ changes the number of present runs at $j$ by $1-u-v$ and conversely for $j$ before $i$. Thus the two accumulated shifts agree, including an all-full or all-empty list. This is the degree comparison. Equality of the actual arrows uses the one-disk positive test and parking argument of the paper.

In a four-by-four brick torus with alternating half offsets, the transversal circle has period eight and positions of parity equal to the row. The neighbors in order are the two previous-row tiles at offsets $-1,1$, the same-row tile at $2$, the two following-row tiles at $1,-1$, and the same-row tile at $-2$. For every adjacent pair, exhaust the statuses of all their other neighbors. Both addition orders agree in all 12,288 cases. Computing the second shift with the original status of the first tile is wrong in 6,144 cases. In the two bend rows the shifts are $-1,-1,1,1$ and $1,1,-1,-1$, and both intervening rows have shift zero at each step. This also tests the last tile of a moving row, whose contact with the previous row and both side edges is one connected interval.

## PR-X04. Reflected passage test

For upward strands the shifts of $A$ at the two crossings have odd $h$, those of $I$ even. Strip the two mutually reflected saddle symbols from the off-diagonal entries. With $z=w_i-w_j$, write
\[
 d_+(z)=\begin{pmatrix}0&-z\\1&0\end{pmatrix},\quad
 d_-(z)=\begin{pmatrix}0&1\\-z&0\end{pmatrix},\quad
 P(z)=\operatorname{diag}(-z,1),\quad
 F=\operatorname{diag}(-1,1).
\]
The signed dual sends the off-diagonal scalar pair $(b,c)$ to $(-c,b)$, since the dual differential on degree $h$ has sign $(-1)^{h+1}$. The bottom labels exchange in the reversed chart, so its parameter is $-z$. The identities $F d_+(z)^\vee=d_-(-z) F$, $d_-(z)^\vee=d_+(-z)$ and $P(z)^\vee=P(-z)F$ show that the reflected map is again the normalized writhe-increasing passage. The first change of basis fixes the oriented through summand. All 25 integer differences from $-12$ to $12$ pass. Omitting the diagonal sign from the last comparison breaks it at all 24 nonzero differences. These tests concern the local reflected chart. They require the actual mating convention and chart transports of the manuscript.

## PR-X05. Reproduction

The [program](check_laurent.py) and [output](check_laurent.txt) are original supplementary calculations. All inputs are in the source. They use only standard-library integer and rational operations. I ran them twice in Python 3.9.6 and compared the results bytewise. Run from this folder.

```sh
python3 -I -B check_laurent.py | cmp check_laurent.txt -
LC_ALL=C shasum -a 256 check_laurent.py check_laurent.txt
```

| File | SHA-256 |
|---|---|
| `check_laurent.py` | `b8f8d02c84d4c981ab3423e62c833f4312716cada8890d62578489c4da8ecba4` |
| `check_laurent.txt` | `4659e475716700165c239c7acf123d8c7e57f0111817e58f57317a816ca28e6e` |

The torsion, motion, lift and full filtration arguments have to be checked by proof. The program does not construct the four-manifold or decide the PL sentence.
