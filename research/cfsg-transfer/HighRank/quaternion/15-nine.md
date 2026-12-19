# The field of nine elements

**Proposition.** Under [07-tori](07-tori.md) with \(q=r=9\), two of the root groups at different letters of a split four-group commute. In particular [12-three](12-three.md) and [13-cubic](13-cubic.md) apply.

The support and the use of rows of degrees \(80,81\) follow the suggestion in [P. Fong, II, §6, (6F), p. 78](https://doi.org/10.1017/S0027763000013696). We give the local arguments, use both central signs, derive the class product formula and finish by a congruence. No assumption on the possible orders or irreducible degrees in the ambient simple group enters the proof.

## 1. Two kinds of torus

Suppose there is no such pair. Put \(H=H_i=C_G(i)\), \(J=J_i,\ K=K_i\), and \(Q=9^2=81\). By [14-no-pair, §1](14-no-pair.md) the field image is trivial. Thus
\[
 H=(JK)\rtimes\langle d\rangle,\qquad J\cong K\cong{\rm SL}_2(9),
 \qquad J\cap K=\langle i\rangle,\qquad |H|=720^2 ,
\]
where the two factors commute and \(d\) is a diagonal involution inducing a projective involution of nonsquare determinant on each. There is one involution class in \(G\). Set \(n=[G:H]\), its size.

For a split four-group \(E=\{1,i,j,k\}\), take aligned root subgroups \(X\le J,\ U\le K\). Then \(P=XU\) is elementary abelian of order \(Q\), Sylow at three in both \(H\) and \(G\), with \(N_G(P)\le H\), by [14-no-pair, §1](14-no-pair.md). Counting Sylow subgroups in both groups yields the stronger conclusion
\[
                              n\equiv1\pmod3 .                     \tag{1}
\]
Both \(j,k\) invert \(P\). The split tori \(R_i=C_J(E),\ V_i=C_K(E)\) are cyclic of order eight.

For a diagonal four-group \(E_*\), let \(A\) be the odd part of its torus. It is a product \(C_5^2\), Sylow at five in \(H_l\) for every \(l\in E_*^\#\). The odd parts of the six tori \(R_l,V_l\) are six distinct lines in \(A\). Indeed [14-no-pair, §1](14-no-pair.md) gives faithful projections onto both projective tori at each *other* letter, and at a common letter the two lines meet trivially. Thus every order-five element of \(A\) lies in one of the two factors \(J_l,K_l\) for some \(l\). Call an element of order five in a single factor at a given letter **pure at that letter**.

## 2. A centralizer at five

Let \(u\in J\) have order five. Choose a diagonal four-group \(E_*\) through \(i\) with \(u\in A\), by conjugating in \(J\). We claim
\[
         C_G(u)=C_H(u),\qquad
         Z(C_G(u))\text{ has unique involution }i .                 \tag{2}
\]
The same argument works with \(J,K\) interchanged.

Put \(C=C_G(u)\). If \(i^c=l\ne i\) commutes with \(i\) for \(c\in C\), then \(u\in J_i\cap J_l\) centralizes the four-group \(\langle i,l\rangle\). Its split type has no such order-five elements, and the diagonal type is excluded by distinctness of the lines. Thus Part III, r01:isolated gives \(C=O C_H(u)\), \(O=O(C)\) the odd core. The subgroup \(C_O(i)\) is odd and normal in \(C_H(u)\), so centralizes its normal factor \(K\) because \(K\) has trivial odd core. In \(H\) the centralizer of \(K\) is \(J\), by the simultaneous determinant signs and the central kernel. The order-ten torus \(C_J(u)\) now gives \(C_O(i)=\langle u\rangle\), using also \(u\in Z(C)\).

At either of the other letters \(l\in E_*^\#\), \(u\) has nontrivial order-five projections in both projective factors. Each element of \(C_O(l)\) lies in \(J_lK_l\) by oddness. It centralizes \(u\), hence lies in \(A\). Indeed in the projective factors centralizing a semisimple element of order five requires preserving the two eigenlines individually. In the central product the preimage of these two preserving tori is \(R_l V_l\) inside \(J_l K_l\), with odd part \(A\). It follows that \(C_O(l)\le C_O(i)\). Coprime generation under \(E_*\) gives \(O=\langle u\rangle\) and \(C=C_H(u)\). Any central involution then centralizes \(K\), so belongs to \(C_J(u)\), proving (2).

Also every order-three element of \(C_G(u)\) lies in \(K\), since it belongs to \(JK\) and its first projection must centralize \(u\). In particular any transporter between two elements pure at \(i\) belongs to \(H\), by the characteristic involution in (2).

## 3. Centralizers at three

Every element of order three in \(H\) can be put in \(P\). Call it pure if it belongs to a single factor, mixed otherwise. For \(x\in P^\#\) direct calculation gives
\[
 C_H(x)=
 \begin{cases}
        J\times U & x\in U^\#,\\
        X\times K & x\in X^\#,\\
        P\times\langle i\rangle & x\text{ mixed}.
 \end{cases}                                                       \tag{3}
\]
A projective matrix commuting with a nontrivial translation belongs to the translation group, so no nonsquare determinant occurs. The central signs in the two factors agree on \(i\). In particular \(C_H(x)\) has unique involution \(i\). Any Sylow two-subgroup there is Sylow also in \(C=C_G(x)\), because its normalizer fixes \(i\) and lies in \(C_H(x)\). The two-parts of \(C\) in the pure and mixed cases are therefore \(16\) and \(2\), respectively. This distinguishes the cases under \(G\)-conjugacy, even when purity is measured at a different letter.

Again r01:isolated gives \(C=O C_H(x)\), \(O=O(C)\). Here \(C_O(i)\) equals the odd core of \(C_H(x)\), since \(C_H(x)/C_O(i)\cong C/O\) has trivial odd core. By (3) this is \(U,X\) or \(P\), respectively. Moreover \(C_O(i)\) is Sylow at three in \(O\), since \(P\le C\) is Sylow in \(G\) and \(P\cap O=C_O(i)\).

The split \(E\) normalizes \(O\) because \(j,k\) invert \(x\). For \(l=j,k\) the subgroup \(B=C_O(l)\) has \(C_B(i)=1\), by inversion of \(P\) by \(l\). Hence it is abelian and \(i\) inverts it. Its Sylow three-subgroup, being characteristic, is \(i\)-invariant. It lies in an \(i\)-invariant Sylow three-subgroup of \(O\) by Part I, c02:invariant. All such Sylows are conjugate by \(C_O(i)\), so there is only the one, namely \(C_O(i)\) itself. Therefore \(3\nmid |B|\). As \(B\le H_l\) has odd order, it is a five-group.

If \(x\in U^\#\), the cyclic group \(R_i\) of order eight fixes \(x\) and centralizes \(E\), so it normalizes \(B\). Project \(B\) into both projective factors at \(l\). A nontrivial projection is cyclic of order five with an unordered pair of eigenlines preserved by \(R_i\). Since \(i\) is a square in \(R_i\), it fixes each line and centralizes that projection. This contradicts inversion. Hence both projections are trivial, giving \(B=1\) by oddness. The argument for \(x\in X^\#\) uses \(V_i\).

If \(x\) is mixed and \(B\ne1\), take \(u\in B\) of order five. By Sylow conjugacy in \(H_l\) there is a diagonal four-group through \(l\) with \(u\) in its torus of order \(25\) on the odd part. Thus \(u\) is pure at some letter by §1. But then the last paragraph of §2 makes \(x\) pure at that letter, contradicting the two-parts computed from (3).

Coprime generation under \(E\) now gives \(O=C_O(i)\) in every case. We have proved
\[
           C_G(x)=C_H(x)\text{ has unique involution }i
                   \qquad (x\in H,\ |x|=3).                       \tag{4}
\]
Consequently any transporter between two elements of order three in \(H\) lies in \(H\).

## 4. Special support and the rows

Take \(\mathscr D\) in \(H\) to be the union of the following three sets.

* All elements whose cyclic subgroup contains \(i\).
* All elements of order divisible by three.
* All elements of order five pure at \(i\).

Any transporter in \(G\) between two members of \(\mathscr D\) belongs to \(H\). First use (4) on their order-three powers when applicable. In the remaining even case use the unique involution in the cyclic subgroup. In the remaining odd case use (2). In particular, a class function supported there retains its values there under induction to \(G\), by the induction formula. By reciprocity induction is isometric on these functions. Also if a product of two involutions belongs to \(\mathscr D\), then each involution belongs to \(H\) since each conjugates the product to its inverse.

Let \(\Theta\) be the tensor of the two degree-nine characters obtained by subtracting one from the projective point permutations. These representations are defined on the projective groups, and their tensor pulled back to \(H\) is irreducible already on \(JK\). Its degree is \(Q\). Its value at \(i\) is \(Q\), and on pairs of regular semisimple projections of the same type the value is one, since the factors give \(+1\) on split elements and \(-1\) on nonsplit elements.

On the first copy of \({\rm SL}_2(9)\) take a degree-ten split principal series character and on the second a degree-eight nonsplit cuspidal character, or reverse the two choices. On a generator of the respective special linear tori the parameter exponents, taken up to sign, are
\[
 \begin{array}{c|cc}
   \text{central sign }\delta& C_8 & C_{10} \\ \hline
                  +1& 2 & 2,4\\
                  -1& 1,3 & 1,3 .
 \end{array}                                                       \tag{5}
\]
Here is the construction from Part IV, f03:table with the linear sign, \(c=8\). Extend the indicated torus label to the general linear torus and use the respective row \(P_\theta,C_\phi\). All labels restrict to characters distinct from their inverses. The determinant twists fixing the general linear row are therefore trivial. Indeed a twist preserving the label forces triviality by surjectivity of the determinant on the torus, and a twist interchanging the labels would give a self-inverse restriction. Thus restriction to the special linear group has squared norm one by reciprocity, and different entries of (5) give different rows. Their central signs are the parities shown, and they vanish at regular elements of the other type also in the general linear group.

Match the central signs in the two factors. Each tensor descends to \(JK\) and has two distinct extensions \(\Xi\) to \(H\). For this and for evaluating outside \(JK\), use the concrete model
\[
 H\cong
 \{(D_1,D_2)\in {\rm GL}_2(9)^2:\det D_1=\det D_2\}
/\{(cI,cI):c\in\mathbb F_9^\times\}.                              \tag{6}
\]
Indeed \(JK\) embeds with the central relation indicated. For \(d\) choose trace-zero matrices giving its two projective actions, scaling them to have the same nonsquare determinant. Their squares are then the same scalar. They give an involution in (6), outside \(JK\), with the correct action because a lift of a projective action on a perfect group through its center is unique. The subgroup \(JK\) has index two in (6) by determinant square class. On the tensor space take the operators of these two matrices in the general linear representations, tensored together. The square of this operator is scalar. Normalize to square one and choose either sign. A scalar root for this normalization exists among roots of unity after doubling the common modulus, since the nonscaled operator has finite order. The two extensions differ by sign on the other coset and are inequivalent by irreducibility on \(JK\). Their vanishing on that coset whenever one factor has the wrong type follows from the general linear table. Formula (5), the two orientations and the two extensions give eight distinct \(\Xi\) for \(\delta=+1\) and sixteen for \(\delta=-1\). All have degree \(Q-1\) with \(\Xi(i)=\delta(Q-1)\).

For every such row
\[
                             F_\Xi=1-\Theta+\Xi                    \tag{7}
\]
is supported on \(\mathscr D\). Indeed \(F_\Xi(1)=0\), and it suffices to test elements of order prime to three, so both coordinates in (6) are semisimple. On two regular coordinates of the same type one has \(\Theta=1,\ \Xi=0\). Inside \(JK\) take special linear representatives. A noncentral split member has order four or eight while a nonsplit member has two-part at most two. When the types differ, or a split member is paired with a central member, the cyclic subgroup contains \(i\). When one coordinate is central and the other nonsplit the element is in a single factor, hence is pure of order five or has \(i\) as a power. Two central coordinates give \(1\) or \(i\).

Outside \(JK\) the determinants are nonsquare, so no coordinate is scalar. If one coordinate is split, its fortieth power is \(I\). If the other is nonsplit with eigenvalue \(\beta\), then \(\beta^{10}\) is its nonsquare determinant and \(\beta^{40}=-1\). Thus for different types the fortieth power represents \(i\). This proves the support assertion. In particular at every noncentral involution of \(H\) the two coordinates are regular of the same type, so the values are \(1,0\) for \(\Theta,\Xi\), respectively.

## 5. A common constituent and the order

Put \(\eta_\Xi={\rm Ind}_H^G F_\Xi\). By §4 these have degree zero, squared norm three, mutual inner product two and coefficient one at the principal character. Therefore
\[
                  \eta_\Xi=1-\rho+\xi_\Xi
\]
for a common signed irreducible \(\rho\) and distinct signed irreducibles \(\xi_\Xi\) off the two fixed coordinates. Indeed after subtracting one, each vector has two entries of absolute value one. Any two of their supports meet in one place, since their inner product is one. At least four distinct such pairs must have a common place. Without that place there could only be the three edges of a triangle. Their signs at the common place agree.

Write
\[
         x=\rho(1),\qquad t=\rho(i),\qquad
         \xi_\Xi(1)=x-1,\qquad
         \xi_\Xi(i)=t-Q+\delta(Q-1).
\]
These degrees are signed and nonzero. The last equation uses (7) and the unchanged values on \(\mathscr D\).

Let \(\mathcal I=i^G\), and sum \(\eta_\Xi(ab)\) over \(a,b\in\mathcal I\). Squaring the involution class sum and taking traces gives
\[
 n^2\left(1-\frac{t^2}{x}
       +\frac{(t-Q+\delta(Q-1))^2}{x-1}\right).                    \tag{8}
\]
By induction and §4 this is \(n\) times the corresponding sum of \(F_\Xi(ab)\) over involutions in \(H\). The two noncentral involution classes there have sizes \(Q(9+1)^2/2\) and \(Q(9-1)^2/2\), by [14-no-pair, (1)](14-no-pair.md). Their total is \(Q(Q+1)\). Thus the sum of all involutions of \(H\) acts by scalars \(Q^2+Q+1,\ Q+2,\ \delta\) on the principal, \(\Theta,\Xi\) representations, respectively. The local sum is
\[
                 (Q^2+Q+1)^2-Q(Q+2)^2+(Q-1)
                    = Q(Q+1)^2(Q-1).                              \tag{9}
\]
It is independent of the sign. Comparing the two choices in (8) forces \(t=Q\). Multiplying out (8) and (9) now gives
\[
               n(x-Q)^2=Q(Q+1)^2(Q-1)x(x-1).                     \tag{10}
\]

By (1), \(3\nmid n\). Put \(s=\nu_3(x-Q)\), which is finite since the right side is nonzero. Equation (10) gives \(s\ge2\), whence \(3\mid x\) and \(2s=4+\nu_3(x)\). If \(s<4\) one has \(\nu_3(x)=s\), and if \(s>4\) one has \(\nu_3(x)=4\), both impossible. Thus \(s=4\). Write \(x=Q(z+1)\), \(3\nmid z\). Cancelling \(Q^2\) gives
\[
           n z^2=(Q+1)^2(Q-1)(z+1)\bigl(Q(z+1)-1\bigr)
                                  \equiv z+1\pmod3 .
\]
But \(n z^2\equiv1\) by (1), a contradiction. This proves the proposition.

## 6. Comparison and bounds

The independent published comparison in [QuaternionNine, §2](../outer/QuaternionNine.md) has the correct hypotheses. In [Fong II, p. 39](https://doi.org/10.1017/S0027763000013696), the common involution, the two commuting copies and the index in condition \((*)\) are furnished by \(i,J,K\) and (6). The element \(d\) itself is the involution required in \((**)\). The alternative \(G=C_G(i)O(G)\) is excluded by simplicity and the two displayed orders there both have three-part at least \(9^6\), contradicting \(|G|_3=81\) from §1. These printed consequences are consistent with the direct proof. The argument at (6F) in that paper is an outline. In particular multiplying (10) by \(|H|=720^2\) gives exactly its numerical coefficient \(2^{14}3^85^3 41^2\). Here the additional family in (5) forces the trace, and (1) avoids a search over degrees.

The direct proof uses only tables of subgroups, finite projections, cyclotomic list operations and class sums as in Parts I, III and IV. For a group table of size \(N\), powers, centralizers, Sylows and transporter tests range over the original table and its subgroup masks. The auxiliary general linear groups and all torus labels in (5) have fixed size. A common cyclotomic modulus may be enlarged by a fixed factor by Part I, c03:enlarge. Signed degrees have absolute value at most \(N\), and (10) and its valuations use integers of polynomial size in \(N\). No external fixed-order transfer is needed.
