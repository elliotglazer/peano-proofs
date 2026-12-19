# B3.3 · Abelian Sylow 2-subgroups of rank two

**Theorem.** Suppose $G$ is a nonabelian simple finite group, $r_2(G)=2$, and a Sylow 2-subgroup $P$ is abelian. Then $|P|=4$.

Together with [the rank-one exclusion](RankOne.md), this reduces the abelian Sylow case of B3 to the Klein four subgroup. The proof uses the [section-average lemma](SectionAverages.md) and [v2 §§2, 4 and 27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The comparison is with [the pinned homocyclic argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/Homocyclic/ExponentTwo.lean) and its [Gram identities](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/Homocyclic/ColumnGram.lean). All statements here are at paper level.

## 1. Fusion and local complements

Write $V=\{x\in P:x^2=1\}$. The rank and Sylow conjugacy give $|V|=4$. Since $P$ is abelian the action group $F=N_G(P)/C_G(P)$ has odd order. It is nontrivial by the normal-complement theorem and perfectness. Restriction to $V$ is faithful. Indeed an odd-order automorphism of $P$ fixing $V$ also fixes the elements of order dividing $2^j$ for all $j$, by induction. If it fixes $x^2$, its effect on $x$ is multiplication by an element of $V$. Its square fixes $x$, hence so does the automorphism.

Thus $F$ has order three and cycles the three involutions. It acts freely on $P\setminus\{1\}$ since fixing a nonidentity element would fix its last nonidentity 2-power. Let $\alpha$ generate $F$ and take $x$ of largest order $2^a$ in $P$. The subgroups $\langle x\rangle$ and $\langle\alpha x\rangle$ have trivial intersection because their involutions differ. They generate $P$, since each squaring fibre has size at most four and the exponent bound gives $|P|\le4^a$. Put
\[
       P=C_{2^a}\times C_{2^a},\qquad Q=|P|=4^a.
\]
The dual group $\widehat P$ has $Q$ characters by taking freely the two generator values among the $2^a$th roots. The action of $F$ on nontrivial characters is free as well. Indeed $x\mapsto(\alpha x)x^{-1}$ is bijective, so an invariant linear character is trivial.

Two elements $x,y$ in $P$ are conjugate in $G$ exactly when related by $F$. If $x^g=y$, then $P^g$ and $P$ are Sylow in $C_G(y)$, and one may adjust $g$ on the right by a member of that centralizer to normalize $P$. For $1\ne x\in P$ the group $C_x=C_G(x)$ satisfies $N_{C_x}(P)=C_{C_x}(P)$ since the stabilizer of $x$ in $F$ is trivial. The normal-complement theorem provides the characteristic odd complement $K_x$ of $C_x$.

## 2. Integral columns without a block decomposition

For a nontrivial linear character $\psi$ of $P$, define a class function
\[
       \Theta_\psi(g)=\sum_{\beta\in F}\psi(\beta x)-3
\]
where the 2-part of $g$ is conjugate to $x\in P$. This is well defined by fusion and vanishes at odd-order elements. The 2-part and odd part of an element are commuting powers obtained by the coprime decomposition of its order.

For $x\ne1$, elements with 2-part exactly $x$ form $xK_x$ since the odd-order elements in $C_x$ are precisely $K_x$. The set with 2-part conjugate to $x$ thus has size $[G:C_x]|K_x|=|G|/Q$. Each such conjugacy class of 2-parts is represented by three elements of $P$. For an ordinary irreducible $\chi$ put
\[
   A_x(\chi)=\frac{1}{|K_x|}\sum_{k\in K_x}\chi(xk),\qquad
   B=\{\chi:2\nmid\lambda_\chi\},
\]
using the integer of [B3.2](SectionAverages.md). That lemma gives $A_x(\chi)=[\chi\in B]\chi(x)$ and $1\in B$. Consequently
\[
\begin{aligned}
 \langle\Theta_\psi,\chi\rangle_G
 &=\frac1{3Q}\sum_{1\ne x\in P}
       \left(\sum_{\beta\in F}\psi(\beta x)-3\right)
       \overline{A_x(\chi)}\\
 &=[\chi\in B]\left(m_\chi(\psi)-m_\chi(1)\right), \tag{2}
\end{aligned}
\]
where $m_\chi(\psi)$ is the multiplicity of $\psi$ in $\chi|_P$. The second equality uses invariance of $\chi|_P$ under $F$, and the zero value of the parenthesized expression at 1. The multiplicities are integers, by simultaneous diagonalization of the two commuting cyclic generators or by averaging the character projections. In particular every $\Theta_\psi$ is an integral linear combination of irreducibles. Its trivial coefficient equals $-1$.

Take one representative $\psi_i$ from each nontrivial dual orbit and write $\Theta_i=\Theta_{\psi_i}$. The same count of elements with given 2-part, now applied to the product of the two functions, and linear character orthogonality give
\[
 \langle\Theta_i,\Theta_j\rangle_G
  =\tfrac13\left\langle
   \sum_{\beta\in F}\psi_i\circ\beta-3,
   \sum_{\beta\in F}\psi_j\circ\beta-3\right\rangle_P
  =3+[i=j]. \tag{3}
\]

## 3. Two common constituents

Suppose $a\ge2$, so $Q\ge16$ and $(Q-1)/3\ge5$. After removing the trivial coefficient, the column of each $\Theta_i$ has squared norm three by (3). Integrality gives three nonzero entries, each $\pm1$. Distinct columns have inner product two after removal. They must share exactly two entries with matching signs, since three signed products have odd sum.

The supports have two positions common to all. To check this, call the first two supports $\{a,b,c\}$ and $\{a,b,d\}$. A third support missing one of $a,b$ must contain $c,d$ and the other common position. If it exists, every support must lie in $\{a,b,c,d\}$, since a support containing $a,b$ must then contain $c$ or $d$. This would allow at most four supports. Thus all columns share $a,b$, with the same signs $\delta_1,\delta_2$. Write the corresponding characters as $\chi_1,\chi_2$. Then
\[
                    \Theta_i=-1+\delta_1\chi_1+\delta_2\chi_2
                                  +\epsilon_i\eta_i, \tag{4}
\]
with $\epsilon_i=\pm1$ and the $\eta_i$ distinct, outside the three common positions.

By (2), for $j=1,2$, every nontrivial linear character of $P$ occurs in $\chi_j|_P$ with multiplicity $m_{\chi_j}(1)+\delta_j$. This uses invariance on each dual orbit. Thus
\[
 \chi_j|_P=k_j\rho_{\mathrm{reg}}-\delta_j\,1_P,\qquad
 d_j=\chi_j(1)=Qk_j-\delta_j,\qquad d_j\ge Q-1. \tag{5}
\]
Here $k_j$ is a nonnegative integer. Zero would give degree at most one, impossible for a nontrivial irreducible of the perfect group $G$.

## 4. A short numerical contradiction

Select the orbit of an order-two character $\psi$ of $P$. Since $a\ge2$, every member of $V$ is a square in $P$, and $\psi$ kills $V$. Hence $\Theta=\Theta_\psi$ vanishes at 1 and at the involutions. It also vanishes on every product $st$ of involutions. Indeed $s$ inverts the 2-part $z$ of $st$ since $s$ inverts $st$. The subgroup generated by $z,s$ is a 2-group, so it is abelian by the Sylow hypothesis. Thus $z=z^{-1}$.

Write $\epsilon,\eta$ for the last sign and character in (4), and $d=\eta(1)$. Take $t\in V\setminus\{1\}$. Equations (4) and (5) at $t$ and 1 give
\[
 \epsilon\eta(t)=3,\qquad
 \epsilon d=1-\delta_1 d_1-\delta_2 d_2\equiv3\pmod Q. \tag{6}
\]
For $D=t^G$, the class sum acts on a simple module of character $\gamma$ by $|D|\gamma(t)/\gamma(1)$. Compute the trace of its square in (4). The sum of $\Theta(st)$ over $D\times D$ vanishes, so
\[
             1=\delta_1/d_1+\delta_2/d_2+9\epsilon/d.
\]
The first two summands have total absolute value at most $2/15$. Therefore $\epsilon=1$ and $135/17\le d\le135/13$, giving $8\le d\le10$. No such integer is congruent to 3 modulo $Q\ge16$. This proves $a=1$.

## 5. Arithmetic boundary

The subgroup, conjugacy, transfer and matrix operations are the finite operations of v2 §§2 and 4. The normalizer action has at most $|G|$ elements before quotienting. Both the ordinary character list of §27 and the local selection of B3.2 are finite arithmetic objects. Cyclic decomposition and all dual orbits are obtained by enumerating pairs of labels or powers in the common cyclotomic field. For the square-root and exponent arguments it suffices to iterate through $|G|$ powers. The support argument inspects finite integer columns, and the last inequalities use rational arithmetic with positive denominators. Each induction can be taken on the length of an orbit search, matrix operation, sum or list with a finite accepting trace.

The [replay](homocyclic.mjs) checks finite examples and the importance of the simple-group hypothesis. It does not serve as the proof of the universal assertion. Recognition in the $P=V_4$ case still requires a separate argument.
