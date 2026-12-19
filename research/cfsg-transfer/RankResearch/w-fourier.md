# Integral Fourier vectors for the wreathed base

Continue [w-local.md](w-local.md). We work in row coordinates, writing the same symbol for an integral virtual character and its coefficient vector on an orthonormal list of signed irreducibles. The local map $I$ is extended linearly to the subspace $\mathcal L$ there. The dot of real integer vectors is their ordinary inner product. When expanding a dot involving formal complex columns we use its bilinear expansion and insert conjugations explicitly.

The key calculation is to change the column at each nonzero point of the three axes of $B$ to its split regular value **before** taking Fourier differences on $B$. The resulting Gram matrix has entries independent of $q$. Integrality requires a separate argument because this change has been made on three lines at once. Compare the [Fourier section method](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Wreathed/ConditionalFourierColumnsSections.lean) of the reference development.

## 1. Local vectors

Use $i'=i+M$ for $M=m/2$ and $\mu_{ij}(x,y)=\zeta^{ix+jy}$ in the coordinates of [w-local.md §4](w-local.md). Put
$$
 \begin{aligned}
       \Delta_{ij}&=A_i-B_i+C_j\qquad (j\text{ odd}),\\
       D_i&=A_i+B_{i'}-P_{i i'},\\
       L_s&=\sum_{2i=s}B_i+\sum_{i+j=s,\ i<j}P_{ij}+[s\text{ odd}]C_s,
           \qquad W_s=L_s-L_0 .
 \end{aligned}
\tag{1}
$$
All indices are residues modulo $m$, and the order in the unordered pair sum is any fixed order on the residues. The displayed $\Delta_{ij},D_i,W_s$ lie in $\mathcal L$. To verify this, every noncentral involution of $Y$ has the type of the diagonal involution with opposite signs, by the plane model. Its centralizer is $U$. A member of the prohibited noncentral involution-power type is therefore conjugate into $U$, with 2-part $(x,y)$ whose coordinates have unequal orders. On regular members of $U$ the $\Delta_{ij}$ vanish and $D_i$ takes the value
$$
                     \mu_{ii}(x,y)(1-(-1)^x)(1-(-1)^y).
\tag{2}
$$
Each $L_s$ there takes the value
$\sum_{i+j=s}\mu_{ij}(x,y)=m[x=y]\zeta^{s y}$. These evaluations give the required vanishing, also at odd regular members of $U$. On odd regular members of $V$ the $\Delta_{ij},D_i$ vanish and each $L_s$ takes the value $-2$. At a nonidentity translation the first two vanish and each $L_s$ takes the value $M-1$. Finally the first two have degree zero and the degree of $L_s$ is independent of $s$, since
$$
                2h+(M-1)(h+1)=M(h+1)+(h-1).
$$
This proves all assertions. Notice also that $L_s$ have disjoint supports with squared norm $M+1$.

For $b=(x,y)\in B$ define the local column
$$
    R(b)=\sum_i\mu_{ii}(b)(A_i+B_i)
                  +\sum_{i<j}(\mu_{ij}(b)+\mu_{ji}(b))P_{ij}.
\tag{3}
$$
For $b$ regular with involution power $z$ this is the actual column in row coordinates. For $b=d^r$, $r\ne0$, it differs from the actual column by
$$
                 (\rho(d^r))_\rho-R(d^r)
                       =(h-1)\sum_s \zeta^{sr} L_s .
\tag{4}
$$
This difference lies in $\mathcal L$, since $\sum_s\zeta^{sr}=0$. Thus $R(b)$ lies in $\mathcal L$ in both situations by [w-local.md (3)](w-local.md). Directly from (3), with $\tau$ the swap, we have
$$
                R(b)\cdot\overline{R(c)}
                        =m^2([b=c]+[b=c^\tau]).
\tag{5}
$$

## 2. Integrality after the change on the axes

For each nonzero $b\in B$, move $b$ by the $S_3$ action to $b_0$ with involution power $z$ and put
$$
                          F(b)=I R(b_0).
$$
The choice is immaterial by swap invariance. The coordinate at a selected ordinary global row $\chi$ equals $\chi(b)$ off the three axes and equals
$$
                 \chi(b)-(h-1)\sum_s\zeta^{sr} n_s(\chi)
                 \qquad\text{on } b=r v,\quad v=d,-a_1,-a_2,\quad r\ne0,
\tag{6}
$$
where $n_s(\chi)$ is the sum of the signed multiplicities against the local rows in $L_s$. This follows from (4) and the equality of values in [w-local.md (3)](w-local.md). All coordinates outside the selection are set to zero.

At zero use the auxiliary value
$$
                     F_\chi(0)=\chi(1)-3(h-1)\sum_s n_s(\chi)
\tag{7}
$$
on the selection. Then every Fourier coefficient of every $F_\chi$ on $B$ is an integer. Indeed start with the genuine character restriction. The change on each of the three full cyclic lines is a sum of linear characters on that line extended by zero, multiplied by $-(h-1)$ with integral multiplicities. Such an extension has Fourier coefficients zero or $1/m$ by the line index, and $m\mid h-1$. Formula (7) ensures all three changes are counted at their common origin.

For each nonzero $S_3$-orbit $o$ on the exponent triples $(i,j,-i-j)$, define
$$
            V_o=\frac1{m^2}\sum_{b\in B}
                           (\overline{\mu_{ij}(b)}-1)F(b).
\tag{8}
$$
This is an integral vector, independent of the representative, and its definition does not use the value at zero. Principal entries of all $V_o$ are $-1$ since the principal row has no contribution in (4). Also $V_o$ is orthogonal to the degree vector. For $b\ne0$ this holds already for $F(b)$, since $R(b_0)$ belongs to $\mathcal L$ and its image vanishes at one. Complex conjugation on global rows carries $V_o$ to $V_{-o}$, by (3) and inversion of the exponent characters. In the same way it carries $I\Delta_{ij}$ to $I\Delta_{-i,-j}$.

For a selected **signed** global row use the same definitions with its chosen sign. The values at nonzero $b$ are recovered by
$$
                    F_\chi(b)=\sum_{o\ne0} V_o(\chi)
                                      \sum_{(i,j,-i-j)\in o}\mu_{ij}(b).
\tag{9}
$$
Indeed the common subtracted constant over all Fourier coefficients contributes only at zero. In particular,
$$
 \chi(1)\equiv\sum_{o\ne0}|o|V_o(\chi)
                    +3(h-1)\sum_s (I W_s)(\chi)\pmod {m^2}.
\tag{10}
$$
To see this, (7) differs from the first sum by $m^2$ times the constant Fourier coefficient. Also $n_s-n_0=(I W_s)(\chi)$, so the change from $\sum n_s$ to the sum of differences costs $3m(h-1)n_0$, a multiple of $m^2$.

## 3. The Gram formulas

Suppress $I$ on the vectors of (1) from now on. For a nonzero exponent orbit $o$, let $m_s(o)$ be the multiplicity of $-s$ in the exponent triple. Write
$$
 o_i=\{(i,i,-2i)\text{ and its permutations}\}\quad(i\ne0).
$$
These are precisely the nonzero orbits with a repeated entry and have size three, since three is a unit modulo $m$. All other nonzero orbits are free, of size six. There are $(m-1)(m-2)/6$ free orbits.

For nonzero orbits $o,o'$ we have
$$
 \begin{aligned}
 V_o\cdot V_{o'}&=6+|\operatorname{Stab}(o)|[o=o'],\\
 V_o\cdot\Delta_{ij}&=0,\\
 V_o\cdot W_s&=m_s(o)-m_0(o)+3\qquad(s\ne0).
 \end{aligned}
\tag{11}
$$
Here $|\operatorname{Stab}(o)|$ denotes the size of a point stabilizer, one or two. For the first formula (5) becomes
$$
                     F(b)\cdot\overline{F(c)}
                              =m^2\sum_{\sigma\in S_3}[b=c^\sigma]
                                  \quad(b,c\ne0).
$$
Indeed both representatives have involution power $z$, so only the order-two stabilizer of that involution can relate them. Apply (8), allowing zero in the sums since its coefficient vanishes. Fourier orthogonality gives the formula. The second follows from (3). For the third, $L_s\cdot R(x,y)=m[x=y]\zeta^{s y}$, so only the three axes contribute. Their three exponents under $\mu_{ij}$ are $i+j,-i,-j$. Summing over the lines gives $m_s(o)-m_0(o)+3$ as stated.

The remaining pairings needed here are
$$
 \begin{aligned}
 V_o\cdot D_0=V_o\cdot D_M&=-3-[o=o_M],\\
 V_o\cdot D_i&=[o=o_i]+[o=o_{i'}]-[o=f_i]\qquad(i\ne0,M),
 \end{aligned}
\tag{12}
$$
where $f_i$ is the free orbit of $(i,i',-i-i')$, the same for $i,i'$. These free orbits are distinct for different pairs $\{i,i'\}$, since a triple with distinct entries cannot contain two different pairs separated by $M$.

For verification the pairing with $R(b_0)$ is (2) at $b_0$. Among the three choices of axis for the involution power, at most one contributes, since (2) is zero unless both coordinates are odd, in which case the involution power is $z$. Thus as a function on all $B$ the pairing with $F(b)$ for $b\ne0$ is the sum over $S_3$ of (2) at $b^\sigma$, divided by two for the swap. Formula (2) at zero is zero as well. Expanding it gives
$$
                  \mu_{ii}+\mu_{i'i'}-\mu_{ii'}-\mu_{i'i}.
$$
Each nonzero repeated pair contributes its orbit sum once after this symmetrization, and the two cross terms together give the negative of a free orbit sum if $i\ne0,M$. At $i=0,M$ the result is three times the constant minus the orbit sum at $o_M$. Taking the Fourier differences yields (12).

## 4. A useful consequence of the formulas

Every actual column of selected global values at $z$ is obtained from (6), (9) and the vector
$$
       (h-1)\sum_{s\ne0}(-1)^s W_s .
\tag{13}
$$
In particular the unrecorded individual $n_s$ never have to be determined. All these Fourier differences, Gram products and the congruence (10) are ordinary character identities. They use only the $m^2$ points of $B$, the cyclic exponent pairs and the signed local list of [w-local.md](w-local.md).
