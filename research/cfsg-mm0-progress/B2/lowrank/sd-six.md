# Six torus characters and four equal global degrees

Use [sd-layer.md](sd-layer.md) through (7), with $a=|A_z|>1$. Thus the normal-layer premise (C) and the smaller SD identification used in [sd-cover.md](sd-cover.md) are in force. No coprimeness between $a$ and $e=[O:A_z]$ is assumed.

Write $K=A_z\times T_z$ with $|T_z|=k=(q-\delta)/2$, and use the action of the four-group normalizer on $K$. We prove a numerical consequence for **each** nontrivial character $\alpha$ of the cyclic group $A_z$. Let $n_\alpha$ be the degree of the $y$-invariant irreducible of $O$ matched with $\alpha$ in §1. Then $G$ has four different ordinary irreducibles of the same degree
$$
        \boxed{\quad d=\frac{|h+1|\,n_\alpha^2\, r}{h^2 e^2}.\quad}
\tag{8}
$$
Here $r=[G:H]$ as in [sd-columns.md](sd-columns.md). The calculation uses ordinary characters and the reduction of one explicit idempotent. Compare the [six-character orbit](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/Principal/FreeSixCharacterDefectFour.lean) and [order identity](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/Principal/DefectKleinFourExactOrder.lean) in the reference development.

## 1. Odd-kernel correspondence

For each $y$-invariant irreducible of $O$ take an extension to $O\rtimes\langle y\rangle$. Such an extension exists by the multiplicity-one argument of [sections.md §3](sections.md), which works for a cyclic quotient also of even order. There are two choices differing by the quotient sign. Every other irreducible of the extension restricts to two conjugate distinct rows and vanishes on $yO$ by the interchange of the two spaces.

Every element of $yO$ is conjugate under $O$ to a unique $y b$ with $b\in A_z=C_O(y)$. Indeed its involution power can be conjugated to $y$ by Sylow conjugacy and its remaining odd part then lies in $A_z$. The remaining conjugations are by $A_z$, abelian. Each of these coset classes has size $e$. The row of values $b\mapsto\gamma(yb)$ of any chosen extension is an integral virtual character of $A_z$, by taking the difference of the two $y$-eigenspaces. It has norm one by ordinary orthogonality on the group and on $O$, and these virtual characters from different invariant rows are mutually orthogonal. They span all class functions on this coset by restricting the full character list. They are therefore precisely the linear characters of $A_z$ up to signs. Choose the extension sign giving the actual linear character.

Write $\gamma_\alpha$ for the chosen extension with values $\gamma_\alpha(yb)=\alpha(b)$, and $n_\alpha=\gamma_\alpha(1)$. In particular $n_\alpha$ is odd since $\gamma_\alpha(y)=1$, and $n_{\bar\alpha}=n_\alpha$. The principal character corresponds to the principal row. Each of these extensions extends further to $H$ by killing $D_z$. Indeed $H=O D_z\langle y\rangle$ by [sd-layer.md (5)](sd-layer.md). The product $O D_z$ is central over its two factors, which commute. On their common central subgroup $B$ from [sd-layer.md (1)](sd-layer.md), the invariant irreducible acts by a scalar character fixed by $y$. This character is trivial even in the exceptional case, since $y$ then inverts $B$ and its order is odd.

## 2. The orbit and its local characters

Write $w_i$ as in [sd-layer.md §2](sd-layer.md). Conjugation on $K$ factors through $N_G(E)/C_G(E)\cong S_3$, since $C_G(E)=E\times K$ is abelian. Choose a character $\theta$ of $K$ trivial on $A_z$, whose transport by the transposition exchanging $z,y$ restricts to the prescribed $\alpha$ on $A_z$. This is possible since $A_y$ embeds into $K/A_z$, a cyclic group, and characters of a cyclic subgroup extend by assigning a suitable root to a generator. The action of $w_z$ inverts $\theta$. Thus $\theta$ is nontrivial on both $A_y$ and $A_{zy}$, since $w_z$ interchanges those groups. Its orbit $\Omega$ has size six. Indeed any stabilizer fixes $z$ because $A_z$ is the unique one of the three groups killed, and $w_z$ does not fix the nonprincipal odd-order character.

Partition this orbit into three pairs under $w_z$, choosing representatives $\theta_j$ with $1\le j\le3$. Their restrictions $\alpha_j$ to $A_z$ are $1,\alpha,\bar\alpha$ in some order, since $w_z$ fixes $A_z$ pointwise and inverts the original $\theta$. Their restrictions $\beta_j$ to $T_z$ are all nontrivial since no orbit member is fixed by $w_z$. Write $n_j=n_{\alpha_j}$, so $\prod_j n_j=n_\alpha^2$.

In the quotient $Y=H/O$ from [sd-local.md](sd-local.md) the torus $U$ is the image of $E T_z$ and may be identified with $E\times T_z$. For each $\mu\in\operatorname{Irr}(E)$ put
$$
                    R_{j,\mu}=\gamma_{\alpha_j}\cdot P_{\mu\beta_j}
$$
on $H$, inflating the second factor from $Y$. These are twelve distinct signed irreducibles, of signed degrees $n_j(h+1)$. The torus labels are nonfixed because $\beta_j$ is nonprincipal and inverted by the swap. For irreducibility, the first factor restricts irreducibly to $O$ while the second kills $O$. Intertwining maps for the same first factor are consequently just the intertwining maps of the second factors by the scalar endomorphism property on $O$. Different first factors are distinguished already on $O$. This proves both assertions using the torus pairs of [sd-local.md §2](sd-local.md).

## 3. A common selection of rows

Let $f$ be the sum of the twelve ordinary central primitive idempotents of $H$ at these rows. Its group algebra coefficients are integral at two, and vanish on every even-order element. Indeed the coefficient at $g$ is
$$
             \frac{h+1}{|H|}
                \sum_j n_j \sum_\mu R_{j,\mu}(g^{-1}) .
$$
At elements with odd image in $Y$, the four rows for any fixed $j$ have identical values, providing a factor four. At the even elements, the local table gives zero after summation. On a torus each nonidentity 2-part sums to zero by orthogonality on $E$, on a signed unipotent with involution part $z$ the sign $\mu(z)$ sums to zero, and the other regular torus has zero values. Since $|H|_2=4m$ and $(h+1)_2=m$ in absolute value, the coefficient is integral at two.

On $b t\in K$ with $b\in A_z,\ t\in T_z$, the reduction of this coefficient in the finite coefficient ring of [compatible.md §3](compatible.md) is
$$
                      \sum_{\omega\in\Omega}\omega((b t)^{-1}).
\tag{9}
$$
Indeed $4(h+1)n_j/|H|$ reduces to one. The factor $\gamma_{\alpha_j}(b)$ reduces to $\alpha_j(b)$ since subtracting the negative eigenspace instead of adding it does not affect reduction. The other factor on $t$ is $\beta_j(t)+\beta_j(t)^{-1}+(h-1)[t=1]$, whose last term disappears. This gives precisely the two orbit members for $j$.

It follows that there is a central projection in $G$ onto ordinary rows such that, for every irreducible $\chi$,
$$
          \chi(z f)=[\chi\text{ selected by this projection}]\,\chi(z).
\tag{10}
$$
To give the construction, transport $f$ to each involution centralizer by conjugation. For an odd-order $u$ with even centralizer, the reduced coefficient of $u$ in the transported idempotent is independent of the involution commuting with $u$. For two distinct commuting involutions this follows from (9), since their joint centralizer has odd part conjugate to $K$ and (9) is invariant under the normalizer of the four-group. For arbitrary involutions in $C_G(u)$ use its Sylow subgroup and a central involution there as in [compatible.md](compatible.md). On each such class of odd elements choose a common lift of this reduced coefficient and set all other coefficients to zero. This gives a central group algebra element $b_G$ integral at two.

Use the interpolation of [compatible.md §1](compatible.md) on its eigenvalues, adjoining zero and one to the respective lists. Denominators of $b_G$ can be taken odd and rational by the displayed formula for $f$, and multiplying through by a common odd denominator leaves its reduction unchanged. The retained reduction at $z$ is the idempotent $\bar f$, so interpolation leaves it unchanged by the zero and one tests. The squared-norm trace proof of [sections.md §2](sections.md) gives (10) and more generally agreement at $zu$ for every odd $u\in H$. In particular every induction from a linear combination of these twelve rows supported on the 2-section of $z$ uses only selected global rows, by reciprocity. This selection is local to the present argument and need not coincide with the ordinary selection of [sd-local.md](sd-local.md).

## 4. The same four rows occur three times

For $c\in E^\#$ put
$$
           V_j^c=\sum_{\mu}\mu(c)R_{j,\mu},\qquad
           m_j^c(\chi)=\big\langle\chi,\operatorname{Ind}_H^G V_j^c\big\rangle .
$$
For fixed $j$ all three integers $m_j^c(\chi)$ have the same parity since the coefficients are signs. By the local table $V_j^z$ is supported on the 2-section of $z$ in $H$. In fact the signed unipotents there and central or split torus elements with 2-part $z$ are the only possible nonzero classes. Thus its induction is isometric and lies in the selection of §3. Each has squared norm four and value zero at one, so has four distinct constituents with coefficients $\pm1$. Different $j$ give orthogonal vectors.

By the same table $V_j^y$ is supported on the 2-section of $y$ in $H$, and at $y b t$ with $b t\in A_z T_z=K$ takes the value $4\theta_j(b t)$. Indeed the swap on $E$ sends $y$ to $zy$, so only the first of the two torus terms survives this signed sum. The representatives $y k$ for $k\in K$ are distinct classes since $C_H(y)=E\times K$ is abelian. Hence
$$
             m_j^y(\chi)=\frac1{|K|}\sum_{k\in K}
                                  \chi(y k)\overline{\theta_j(k)}
                      \equiv \langle\chi|_K,\theta_j\rangle\bmod 2 .
$$
The congruence subtracts twice the negative $y$-eigenspace multiplicity on restriction to $K$. The right side is independent of $j$ by conjugacy in $G$. Thus $m_j^z(\chi)$ has the same parity for all $j$, so the three induced vectors use exactly the same four rows.

Their columns of signs are mutually orthogonal. The coordinatewise product of all three is a fourth perpendicular sign column. The positive degree vector of their four constituents is perpendicular to the first three, so is constant, of some value $d>0$, and the fourth column is a constant sign $\eta$. Write the entries of the first three columns as $c_{ij}$ with $1\le i\le4$. For the four actual irreducibles $\chi_i$, (10) yields
$$
                  \chi_i(z)=(h+1)\sum_{j=1}^3 c_{ij} n_j .
\tag{11}
$$
Indeed the value of $R_{j,\mu}$ at $z$ is $n_j(h+1)\mu(z)$, and the signed sum of their multiplicities in $\chi_i|_H$ is $c_{ij}$ by reciprocity.

## 5. The order equation

Take the trace of the squared average of the involutions of $G$ in $\operatorname{Ind}_H^G V_j^z$ as in [sd-columns.md §2](sd-columns.md). Formula (11), the zero column sums, pairwise orthogonality and the triple product $\eta$ give
$$
        \sum_i c_{ij}\frac{\chi_i(z)^2}{d}
           =\frac{8\eta(h+1)^2}{d}\prod_{\ell\ne j}n_\ell .
$$
For the local count, grouping products by their unique involution power leaves just the pairs of noncentral involutions of $H$ with the evaluation in $V_j^z$. There are $e h(h+1)$ such involutions, all conjugate. The value $R_{j,\mu}(y)=\mu(y)+\mu(zy)$ uses $\gamma_{\alpha_j}(y)=1$. Thus the same trace equals
$$
        \frac{e^2 h^2(h+1)^2}{r}
             \sum_\mu \mu(z)\frac{(\mu(y)+\mu(zy))^2}{n_j(h+1)}
         =\frac{e^2 h^2(h+1)^2}{r}\frac{8}{n_j(h+1)} .
$$
Equating and using $d>0$ proves (8).

The proof uses the ordinary list on the input and its subgroups, three columns of four signs, and the finite residue calculation of [compatible.md §3](compatible.md). Character extensions here are selected by finite tests on the ordinary list, and the scalar adjustments in the idempotent have explicitly odd denominators. Thus the proof has the same existential trace bounds as those notes.
