# Parity of a successful catalogue answer

**Claim.** In the finite-table interpretation of $I\Sigma_1$ in the [v2 paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex), if $X$ is nonabelian simple and $C(X)$, then $|X|$ is even. Here $C$ means existence of an accepted answer under §3, including the signed transition derivations for tag 3. No assumption on the parity or solvability of arbitrary simple or odd-order groups is used.

This is a paper proof with small, reproducible finite calculations. It uses the catalogue definitions and their matrix properties in §§23–24. [parity.py](parity.py) performs the additional constant-size checks and [parity.txt](parity.txt) records their results. The code is a replay aid. It has no role as an axiom or trusted rule of an arithmetic proof system.

## 1. How to use the claim

For an even table $G$, it suffices to assume that every **odd-order nonabelian simple** section $V/W$ with $W\triangleleft V<G$ has a successful answer. This follows in particular from $K_C(G)$ in §6. Then **every odd-order subgroup of $G$ is solvable**.

Indeed, otherwise take a nonsolvable section of odd order minimizing its order among those $V/W$. The list is nonempty by taking the trivial denominator in an odd nonsolvable subgroup, necessarily proper by evenness. Its smaller subgroups and proper quotients have the same form by taking preimages. All are solvable. A nontrivial proper normal subgroup and its quotient would therefore be solvable, forcing the section to be solvable by adding derived lengths. Thus the section is nonabelian simple. Instantiating the assumed answer only now, the parity claim gives a contradiction. The same argument shows every odd-order section with $V<G$ is solvable.

In fact every odd-order section of an even $G$ is then solvable, including quotients with top group $G$. For any surjection $V\to J$ with $J$ odd, choose a subgroup $D\le V$ of least order still mapping onto $J$. Write $L$ for the kernel in $D$. A Sylow 2-subgroup $S$ of $D$ lies in $L$, so $D=L N_D(S)$ by Sylow conjugacy in $L$. Minimality gives $S\triangleleft D$. The extension of the odd group $D/S$ by $S$ splits. To see this by induction on $|S|$, when $S\ne1$ factor by the nontrivial elementary abelian characteristic subgroup $E$ of elements killed by 2 in $Z(S)$. Lift a complement modulo $E$ to $T\le D$ with $TS=D$ and $T\cap S=E$. The extension $T$ of $T/E$ by $E$ splits by the averaging calculation in OddSpan §3, applicable at 2 since $|T/E|$ is odd. Its complement is also a complement to $S$ in $D$. If $S\ne1$ this contradicts minimality of $D$. Thus $D$ is odd and $J$ is a quotient of an odd subgroup. This strengthening is optional for B4.

For the original input O of §5, evenness follows from the given eight. Denote by $P(G)$ the property that all odd subgroups are solvable. Run [OddSpan.md](OddSpan.md) with the following change to §§1,3. Require $P$ of each ambient table in the bounded minimization. A smaller normalizer inherits $P$, as does the quotient by a compatible normal subgroup since its kernel is odd and the preimage of an odd subgroup is odd. Prime deletion leaves the ambient table unchanged. The smaller inductions on actions in §§2–3 use solvable odd groups and their subquotients. The applications of solvability in §§5–7 concern odd subgroups of the current table. [Normalizer.md](Normalizer.md) assumes solvability only of its supplied group. These are all the uses, so $P(G)$ suffices for the same conclusion. Together with [OddCores.md](OddCores.md) this proves
$$
 \bigl(\text{hypotheses of O on }G\bigr)\land K_C(G)
 \quad\Longrightarrow\quad
 \forall t \text{ of order }2,\quad O_{2'}(C_G(t))=1 .
$$

This version removes B1 from the *even, component-free induction step* whenever its proper sections are available. It has the extra $K_C$ hypothesis compared with B4 as stated in §30. Use it in §6 at the one-group step, where $K_C(G)$ has already been obtained before invoking row 5. This specializes that step to the four-tag catalogue and leaves the section list and induction invariant unchanged. The separate argument in OddSpan proves the original implication B1 $\Rightarrow$ B4 without $K_C$. The odd simple branch of the full assembly still needs a proof.

## 2. What the answer must certify

Tag 0 is abelian. In tag 1 the permutation $(0\,1)(2\,3)$ is an involution in the candidate at every allowed index, so its order divides $|X|$. For tag 2 write $H$ for the finite group of fixed matrices, with output $H'/Z(H')$. We will exhibit
$$
 A,B\in H',\qquad A^4=1,\qquad AB\ne BA.                 \tag{*}
$$
Then the image of $A$ in the output has order two or four, as required. Computing only in $H$ would leave two issues, membership in $H'$ and survival modulo its center. We address both. Throughout this note $[x,y]=xyx^{-1}y^{-1}$, and node indices start at zero.

For tag 3, the assigned generators generate $X$ by the supplied words $u_h$. Moreover any finite assignment $\rho$ satisfying the same relators induces a map on $X$ by $f(h)=\rho(u_h)$. Evaluation is constant along each derivation, so the transition checks give $f(h\bar a)=f(h)\rho(a)$ for each signed letter $a$. Induction on a word $v$ gives $f(h\bar v)=f(h)\rho(v)$. In particular $f$ is a homomorphism by putting $v=u_k$, and $f(\bar v)=\rho(v)$ because $u_1$ is empty. Finding a word with even order under $\rho$ suffices. No order or faithfulness proof for the entire permutation action is needed.

## 3. Six classical families

Use the transvection chains of §24. Their lengths in types $A,{}^2A,B,C,D,{}^2D$ are respectively
$$
 r,\quad\lfloor(r-1)/2\rfloor,\quad r-1,\quad r-1,\quad r-1,\quad r-2 .
$$
On a chain of length at least two, all elementary transvections in the indicated coordinates belong to $H$, first on adjacent coordinates in both directions and then along intervals. For distinct indices $[x_{ij}(t),x_{jk}(1)]=x_{ik}(t)$ puts them in $H'$. The representations in §24 detect the original coordinates by the natural block, the first block paired with the contragredient or graph image, or the degree-one block of the exterior action.

On a single adjacent pair over a field $F$ put
$$
 x(t)=1+tE_{12},\quad y(t)=1+tE_{21},\qquad
 w(s)=x(s)y(-s^{-1})x(s).
$$
Here the two local positions are numbered 1 and 2. If $|F|>3$, then $w(s)w(-1)=\operatorname{diag}(s,s^{-1})$ for $s\ne0$. Choose $s^2\ne1$. Commuting with this diagonal multiplies the two parameters by $s^2-1$ and $s^{-2}-1$ respectively, putting all these letters in $H'$. In any case where the letters are in $H'$, use $A=w(1)$ and $B=x(1)$. Direct multiplication gives $A^4=1$ and a unit entry in $AB-BA$ over the integers. These identities persist in every characteristic.

The cases with chain length less than two require the following details.

* $A_1$ and $B_2$ have $q>3$ by the index rules. No low-length $C,D,{}^2D$ occurs.
* In $\,{}^2A_r$ for $r=3,4$, take the first pair of coordinates over $\mathbb F_{q^2}$. For each matrix $g$ generated by that pair form $g\sigma(g)$ where $\sigma$ is the graph map after $q$-power. The two blocks are disjoint and commute, $\sigma^2(g)=g$, and both factors lie in the carrier by the chart formulas. This is a faithful homomorphism into $H$ detected on the first block. Even $q=2$ therefore supplies a field of size greater than three for the scaling argument.
* In $\,{}^2A_2$ choose $c=a-a^q$ with $a\in\mathbb F_{q^2}\setminus\mathbb F_q$. Use $1+ctE_{02}$ and $1+c^{-1}tE_{20}$ for $t\in\mathbb F_q$ as in §24. These are products of adjacent letters by the three-index identity and are fixed since the graph map negates the corner parameters and $c^q=-c$. The pair is diagonally conjugate to the ordinary one. For $q>3$ scaling applies. At the remaining $q=3$ use $A=[x(1),y(1)]$ and $B=[x(1),y(-1)]$. In ordinary coordinates these are $\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$ modulo three. They satisfy $(*)$.

## 4. Seven integral exceptional families

Write $x_i(t),y_i(t)$ for the positive and negative letters of §23. Use the following table. In the last two columns an entry is a set of nodes, with singleton braces suppressed.

| Type | Fixed node $i$ | First set $D$ at $q=2$ | Second set $E$ at $q=2$ |
| --- | --- | --- | --- |
| $G_2$ | 1 | excluded | excluded |
| $F_4$ | 0 | 0 | 1 |
| $E_6,E_7,E_8$ | 0 | 0 | 2 |
| $\,{}^2E_6$ | 1 | 1 | 3 |
| $\,{}^3D_4$ | 2 | $\{0,1,3\}$ | 2 |

The node $i$ is fixed under the graph action. For $q>3$ the corresponding fixed torus parameter $s$ conjugates the two letters by $s^{\pm2}$ on their parameters by the weight shifts. Thus the argument with $s^2\ne1$ puts both letters in $H'$. For these seven constant matrix pairs the following tests prove $(*)$.

* Over $\mathbb Z$ take $A=x_i(1)y_i(-1)x_i(1)$ and $B=x_i(1)$. Multiplication gives $A^4=1$, with an entry $\pm1$ in $AB-BA$ in every row. Reduce to the desired field.
* For $q=3$ take $A=[x_i(1),y_i(1)]$ and $B=[x_i(1),y_i(-1)]$. In all seven cases $A$ has order four and $AB\ne BA$ over $\mathbb F_3$.
* For $q=2$ write $x_D=\prod_{j\in D}x_j(1)$ and likewise for $x_E,y_D,y_E$. The graph map permutes the factors within each set. They commute within each product, so all four products lie in $H$. Take $A=[x_D,x_E]$ and $B=[y_D,y_E]$. Over $\mathbb F_2$, $A$ has order two except for order four in $\,{}^3D_4$, and $AB\ne BA$ in all six cases.

To reproduce the finite calculations, generate root or weight lists by the reflections of §23, in order of discovery. Place zero-weight labels first for $G_2,F_4,E_8$. For $\,{}^3D_4$ the starting labels are 0, 1, 3, which just reorders the basis. On dimension 54 use the negatives as a second block with the negative arrow signs. Form the operators $N_i^\pm$ as in §23, divide the $j$th power by $j!$ entrywise over the integers, then substitute the indicated $0,\pm1$ parameters in the series before reducing. The checks include the list lengths, integrality and the zero terminating power. The log gives the first differing entry and the two product values after each comparison.

## 5. Four half-Frobenius cases

In the notation of §§23–24, put $w_i=w_i(1)=x_i(1)y_i(-1)x_i(1)$ and let $l$ be the last node. Write $X=U_+(1),Y=U_-(1)$. For the $F_4$ tables these are $x_0(1)x_l(1)$ and $y_0(1)y_l(1)$. For the Suzuki and Ree $G_2$ tables take the same products after conjugating the first letter by $w_l$ and the second by $w_0$, with conjugation here meaning $w x w^{-1}$. The two factors commute, and the endomorphism exchanges them at prime parameter 1.

In the three varying families §24 supplies additive $U_\pm(t)$ in $H$ and $J(c)\in H$ conjugating their parameters by $\lambda^{\pm1}$, with $\lambda=c^u,c^{u-1},c^2$ respectively and $u=e_0p^a$. The indicated exponents are strictly between zero and $q-1$. Thus some $c\ne0$ has $\lambda\ne1$ by the root bound. Commuting with $J(c)$ attains every parameter, in particular $X,Y\in H'$. For Suzuki and Ree $F_4$ use $(A,B)=(X,Y)$. For Ree $G_2$ use $(A,B)=(XY^2X,X)$. In all three cases the coefficient matrices give $A^2=1$ and $AB\ne BA$.

For Tits the torus argument is unavailable. In the 26-dimensional table over $\mathbb F_2$ calculate
$$
 V=w_1w_2w_1w_2=w_2w_1w_2w_1,\quad V^2=1 .
$$
The equality of the two words puts $V$ in $H$, since $\tau$ reverses the node numbers on the prime parameters. Also $X,Y$ are fixed as above. The matrices $A=[X,V]=XVXV$ and $B=[Y,V]=YVYV$ give $A^4=1$ and $AB\ne BA$. Here and in the three varying tests one only substitutes prime-field constants into the [coefficient arrays](data/half-certificate.json). The formula $w_i^{-1}=w_i(-1)$ is checked in these calculations.

## 6. The 26 signed presentations

Use the actual numeric relators in [words.json](data/words.json), with letters $2j,2j+1$ for generator $j$ and its inverse. There are three checks.

1. For 22 rows assume $|X|$ odd. Discard all letters whose generators have already been proved trivial. If a relator then contains just one generator with signed exponent sum of absolute value $2^k$, including $k=0$, that generator is trivial too. [The log](parity.txt) lists the triples (generator number, relator number, absolute exponent sum), starting at zero for both indices. Following these triples leaves at most one generator in each of the 22 rows. Thus $X$ is cyclic, impossible.
2. For $J_2$ the relator with letters $0,2,0,3,1,3$ gives $aba=bab=\Delta$ for the two generators $a,b$. Then $\Delta a=b\Delta$ and $\Delta b=a\Delta$. Hence $\Delta^2$ is central and therefore trivial by nonabelian simplicity. Odd order would force $\Delta=1$, so $b=a^{-2}$, again impossible.
3. For the first three rows the permutations in [parity.py](parity.py) satisfy every listed relator. The table gives short even-order words. Apply §2.

| Row | Degree | Word | Order |
| --- | --- | --- | --- |
| $M_{11}$ | 11 | $ab$ | 8 |
| $M_{12}$ | 12 | $b$ | 6 |
| $M_{22}$ | 22 | $a^3 b$ | 8 |

For reproducibility the following are the image arrays of the two positive generators on zero-based labels, read as **right** actions in word order. For $M_{11}$ the script begins with the ordinary composition arrays from the [B3 witness](../B3/m11-proof.json) and inverts them. The other two arrays were found by searching small permutation actions. Checking the arrays suffices independently of the searches.


```
M11  5 8 10 0 1 6 9 4 3 2 7
     10 8 7 4 5 1 3 0 2 6 9
M12  0 1 4 2 7 3 9 5 6 10 11 8
     2 0 5 1 8 6 3 10 9 4 7 11
M22  0 2 3 4 6 8 1 12 9 13 5 7 17 10 18 19 11 16 20 14 15 21
     1 4 7 9 6 0 8 12 2 14 3 5 13 11 18 10 19 21 20 17 16 15
```

For each relator and starting label, scan its letters, applying the indicated array or its inverse. Require the result to be the starting label. For each probe word take the least common multiple of the orbit lengths over all labels. This verifies the table and completes the proof.

## 7. Arithmetic scope and provenance

The section minimum in §1 is over at most $2^{2|G|}$ pairs of masks. Solvability is a Boolean test by the derived series through the table order. So is $P$ by enumerating masks. No test involving nonexistence of an unbounded answer occurs in these minimizations. The single use of $K_C$ in §1 supplies an actual answer to which the claim applies. For tag 3 the only variable-length inductions used here scan supplied words and derivations. The actions have degree at most 22. For tag 2 the variable-size arguments are those for the displayed coordinates and finite fields of §§23–24. The extra matrix computations have dimension at most 248. All extra root and weight closures can stop with failure if the claimed size is exceeded, and all powers use fixed bounds or the degree of the table. These are fixed primitive recursive calculations admitting the trace interpretation of §2 of the paper.

Run the script using Python 3.10 or later with assertions enabled. It uses the standard library. The copied input bytes are checked by SHA-256 before interpretation. For comparison, the Git blob IDs in the v2 release are [8dc145b2… for the words](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/catalogue/words.json) and [ebd50206… for the half-Frobenius coefficients](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/lie/half/half-certificate.json). The relator data come from the Tau Ceti contributors under the [included license](data/LICENSE). The comparisons concern those specific tables. They do not verify a fresh transcription from the Lean sources, the underlying arithmetic compiler or the entire construction of the catalogue.
