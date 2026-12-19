# Three different signs on a ternary triple

**Theorem.** Let $G$ be finite nonabelian simple and $H$ strongly 3-embedded in $G$. There is no surjection from $H$ to
$$
                   \mathcal D=(C_3)^3\rtimes (C_2)^2
$$
where the four-group acts on the three coordinates by its three distinct nonprincipal signs.

In particular neither the characteristic-two nor the local containment hypothesis is needed. A Sylow 3-subgroup in $H$ need not be abelian, and the kernel of the proposed quotient may contain both twos and threes.

## 1. Aligning the three grids

Embed $\mathcal D$ in $S_3^3$ by the three indicated coordinate actions including the translation on each coordinate. This is the subgroup where the product of the three signs equals one. Every pair of coordinates projects onto $S_3\times S_3$. Write $\eta_i,\mu_i,f_i=\mu_i-1-\eta_i$ for the sign, the degree-two row and the virtual rotation function on coordinate $i$, inflated to $H$. Set
$$
              F_i=(-f_i)^G,\qquad B_i=(-f_i\eta_j)^G\quad(j\ne i).
$$
The latter does not depend on the choice of $j$, since on the support of $f_i$ the other two signs agree. Superscript $G$ means induction.

Apply the [Grid theorem](Grid.md) to each pair. In the grid on $i,j$ let $X_i^{(j)}$ denote the signed character corresponding to $\eta_i$. It occurs with positive coefficient as a signed term of $F_i$ and of $B_j$. We claim that $X_i^{(j)}=X_i^{(k)}$ where $i,j,k$ are distinct. If these are different they are the two nonprincipal terms of $F_i$, since each includes its sign as a term of that column. Choose $h\in H$ projecting to the identity in coordinate $i$ and nonidentity rotations in the other two. Both signed characters have value one there by (1) of Grid, yet $F_i(h)=0$ and its principal coefficient is one. This is impossible.

Write $X_i$ for this common signed character and $d_i=X_i(1)$. In the grid on $i,j$, the term for $\eta_i\eta_j$ is the signed intersection of $B_i,B_j$. But $X_k$ belongs to both columns, with precisely that sign. Thus the degree array of (2) in Grid, with coordinate $i$ in the columns and $j$ in the rows, is
$$
           \begin{pmatrix}
               1&d_i&d_i+1\\
               d_j&d_k&d_j+d_k\\
               d_j+1&d_i+d_k&D
             \end{pmatrix},
                   \qquad D=1+d_1+d_2+d_3.                         \tag{1}
$$
Moreover $X_i$ has value $\eta_i$ on **every** element projecting to a nonidentity rotation in some coordinate.

## 2. Congruences and absolute lower bounds

All entries of (1) are degrees of signed rational-valued irreducibles. Indeed each signed irreducible of a grid is determined as the unique common signed term of two rational-valued virtual characters by Grid, §§1–3. The automorphisms of the splitting cyclotomic field permute the ordinary irreducibles and fix the two columns, hence fix this term. Equivalently for the application here, one can restrict to complex conjugation, using the invariance of the columns and uniqueness to see each row is real-valued.

Every entry other than $1$ has absolute value at least six. Each nonprincipal representation is faithful since $G$ is simple. A Sylow 3-subgroup of $H$ has a quotient of rank three. If it had elementary rank at most two this by itself would not exclude the quotient, since [B6, Lemma 2](../../B6/B6.md) only bounds the sectional rank by three. We therefore give the degree argument without assuming a triple in $H$. Over a splitting field of characteristic zero, restrict a faithful real-valued row to that Sylow subgroup. Nontrivial irreducibles there come in distinct conjugate pairs by odd order. To see this directly take the image of a nontrivial irreducible, which has a central scalar of order three and thus differs from its conjugate. The degrees are powers of three by induction using normal abelian weights as in [Square, §1](Square.md). Thus a nonlinear constituent already costs six dimensions. If all constituents are linear, faithfulness forces the Sylow subgroup to be abelian, and its quotient of rank three requires at least three independent pairs. This gives the assertion.

In fact
$$
                             d_i\equiv1\pmod9.                       \tag{2}
$$
Let $P$ be a Sylow 3-subgroup of $H$ and $P_0$ the kernel on the three coordinates, so $P/P_0$ is elementary of order $27$. The virtual character $X_i|_P-1$ vanishes on $P\setminus P_0$ by §1. Its irreducible coefficients are consequently constant on the orbits under twisting by the $27$ linear characters of $P/P_0$. If an irreducible of degree $3^j$ has stabilizer of order $3^a$, then $3^a\le3^{2j}$ since each such linear character occurs in the tensor product with the dual, by adjunction. The degree sum over this orbit is $3^{3-a+j}$, a multiple of nine since $0\le a\le3$, $a\le2j$. This proves (2), including for negative signs. Consequently
$$
       d_i\ge10\quad\text{or}\quad d_i\le-8,\qquad
                        D<0\ \Longrightarrow\ D\le-14,              \tag{3}
$$
where $D\equiv4\bmod9$ and $|D|\ge6$ have been used.

## 3. The three class equations

Fix any involution $y\in G$. Such elements exist already in $H$. Put $m=[G:H]$. For each $i$ let $h_i$ count the cosets $Hg$ with $g y g^{-1}\in H$ projecting to a reflection in coordinate $i$. They are positive by [Dihedral](Dihedral.md). Put
$$
   r_i=1/d_i,\qquad p_i=\sqrt{1+r_i},\qquad
     \alpha_i=\sqrt{m/2}\left(1-\frac{X_i(y)}{d_i}\right).
$$
The normalized trace is that of the underlying irreducible without sign. It is strictly less than one by faithfulness, so $\alpha_i>0$. These positive square roots are convenient for the estimates and can be eliminated by squaring positive quantities.

For distinct $i,j,k$ the identities are
$$
\begin{aligned}
      \alpha_i&=p_i h_i,\\
      (\alpha_i-\alpha_j)^2&=(r_i+r_j)(h_i-h_j)^2,                  \tag{4}\\
 \left(\frac{h_i}{p_i}-
           \frac{d_j\alpha_j+d_k\alpha_k}{d_j+d_k}\right)^2
            &=\frac{D(h_j+h_k-h_i)^2}{2(d_i+1)(d_j+d_k)} .          \tag{5}
\end{aligned}
$$
To verify the constants, at every coset counted in some $h_i$ exactly two signs are nontrivial. Thus in the grid of (1) the counts of Grid, §1 are
$$
                u=(h_j+h_k-h_i)/2,\quad
                v=(h_i+h_k-h_j)/2,\quad
                w=(h_i+h_j-h_k)/2.
$$
Use (4) and (5) of Grid on the three columns of (1), multiplying the averages by $m/2$. The first column gives $\alpha_j^2/(1+r_j)=h_j^2$. The second gives
$$
         \frac{d_i d_k}{d_i+d_k}(\alpha_i-\alpha_k)^2
                        =(u-w)^2=(h_k-h_i)^2.
$$
This yields (4) by permutation of the coordinates. On the third column, the normalized scaled differences from one of the first two entries are $d_i\alpha_i/(d_i+1)=h_i/p_i$ and $(d_j\alpha_j+d_k\alpha_k)/(d_j+d_k)$ by additivity of the traces. The average is $-2u^2$ in the scaled convention. This gives (5).

## 4. Ordering and signs

By (3),
$$
           -1/8\le r_i\le1/10,\qquad p_i>9/10 .
$$
If $h_i=h_j$ then $\alpha_i=\alpha_j$ by (4), forcing $r_i=r_j$. Otherwise $r_i+r_j\ge0$ and for some signed $c$ we have
$$
           |c|=\sqrt{r_i+r_j}<9/20,\qquad
                          (p_i-c)h_i=(p_j-c)h_j.                   \tag{6}
$$
Thus a larger $h_i$ corresponds to a smaller $r_i$. With $h_i>h_j$ the difference satisfies
$$
             \frac{h_i-h_j}{h_i}
                =\frac{r_j-r_i}{(p_i+p_j)(p_j-c)}
                <\frac{9/40}{(9/5)(9/20)}<\frac13 .
$$
In particular if $M=\max h_i$, every $h_i>2M/3$. Thus each $h_j+h_k-h_i$ in (5) is strictly positive, and $D$ has the sign of $(d_i+1)(d_j+d_k)$ for every $i$.

All three negative is impossible since $D$ would be negative and this product positive. If two are negative, say $-l,-k$, and one positive $d$, then $d\le l,k$ by (4) and strict ordering, with equality impossible because none of the entries of (1) is zero. The product at $d$ is negative while that at $-l$ is positive, impossible. If just one is negative, write the signed degrees as $d,e,-k$ with $10\le d\le e$. Again $k>e$ by (4). The product at $-k$ gives $D<0$, so
$$
                          k\ge d+e+15                              \tag{7}
$$
by (3). We now treat the two remaining signs.

## 5. All positive

Use (5) with $d_i=d$ the least degree. Then $h_i$ is least and $h_j+h_k-h_i\ge M$. For either other index $j$ we have
$$
    |\alpha_i-\alpha_j|
         \le\sqrt{2/d}\, |h_i-h_j|
         \le \frac{\sqrt{2/d}}{2(1-\sqrt{2/d})}\frac M d
         < \frac{M}{2d}
$$
by (6), since $p_i,p_j\ge1$, $|r_i-r_j|\le1/d$ and $\sqrt{2/d}<1/2$. Moreover $|h_i/p_i-\alpha_i|=h_i/(d p_i)\le M/d$. A positive weighted average of $\alpha_j,\alpha_k$ in (5) therefore gives
$$
         \frac{3M}{2d}>
            \left|\frac{h_i}{p_i}-
           \frac{d_j\alpha_j+d_k\alpha_k}{d_j+d_k}\right|
                     \ge\frac M{\sqrt{2(d+1)}} .
$$
This is impossible for $d\ge10$ since $2d^2>9(d+1)$.

## 6. One negative

Use subscripts $d,e,-k$ for the three labels from (7), distinguishing the first two even if $d=e$. Put $l=k-e\ge d+15$. We have $h_d\le h_e\le h_{-k}=M$. For $j=d,e$, formula (6) for the pair $j,-k$ has $|c|\le1/\sqrt j<8/25$, $p_j+p_{-k}>19/10$ and $p_j-c>17/25$. Hence
$$
 |\alpha_j-\alpha_{-k}|
     \le\frac{8/25}{(19/10)(17/25)}
                   \left(\frac1j+\frac1k\right) M
     < \frac14\left(\frac1j+\frac1k\right)M.
$$
Since $k>2d$ the bound is less than $3M/(8d)$ at $j=d$, and less than $M/(2e)$ at $j=e$. The signed weighted average in (5) at $d$ equals
$$
                  \alpha_{-k}+\frac e l(\alpha_{-k}-\alpha_e).
$$
Thus (5) and $h_e+h_{-k}-h_d\ge M$ give
$$
      \frac{11}{8d}+\frac1{2l}>
                   \sqrt{\frac{l-d-1}{2(d+1)l}} .                  \tag{8}
$$
The left side decreases and the square of the right side increases as $l$ increases. Already at $l=d+15$ the reversed strict inequality holds. After squaring and multiplying by positive denominators it reads
$$
               448d^2(d+15)>225(d+1)(d+11)^2 .
$$
The difference is $223d^3+1545d^2-32175d-27225$, at least $3775d^2-32175d-27225>0$ for $d\ge10$. This contradicts (8) and proves the theorem.

## 7. Boundary checks

The exponent in (2) is important. The elementary quotient has rank three, but a nonlinear constituent stabilized by twists can have an orbit contributing a multiple of nine rather than twenty-seven. No assumption that a linear character of the quotient is faithful on an arbitrary subgroup has been used. The sign alignment in §1 was needed before identifying $d_k$ across grids. The exact lower bound fourteen in (3) makes the first negative test work even with $d=e=10$. At $d=10$, $l=25$ the upper bound in (8) is $63/400$ whereas the square of its lower bound is $7/275$. One has $3969\cdot275<7\cdot160000$.

All squared inequalities use rational quantities after choosing signs. The orbit, kernel and class sums are finite operations as in Volume I. This theorem addresses one family of quotients of $H$ in the strong-embedding alternative. It does not assert that such a quotient must exist for any particular 2-rank of $H/O_{3'}(H)$.
