# A torus orbit moved by a three-cycle

## 1. Statement

Use [01, §§2–4](01-eight.md), [02, §1](02-columns.md), and assume \(q>5\). Choose a four \(F\le P\) through \(t\) and an involution \(u\in P-F\) fixed by the subgroup of order three of the induced normalizer of \(P\) stabilizing \(F\). Choose its generator \(\mu\) as an actual order-three element in \(N_{L_u}(P\cap L_u)\). This is possible by the order twelve normalizer in \(L_u\), since the order-three elements fixing \(u\) in the induced group form the stabilizer of that point. We use the notation
\[
    W=[P,C_G(F)],\qquad |W|=d=(q-\epsilon)/4,\qquad
    C_G(P)=P\times R,\quad |R|=g .
\]
Thus \(W\) is a common odd torus in the three projective groups at \(F^\#\), \(C_G(F)=W P R\), and \(\mu\) normalizes \(W\) and centralizes \(R\). In \(L_t\), write \(D\) for the full cyclic torus containing \(W\), of order \(2d\), with involution \(a\) in \(F\). Accordingly \(F=\langle t,a\rangle\). Here \(d>1\).

**Claim.** Suppose the action of \(\mu\) on \(W\) is outside the image of \(R\) on \(W\). Then there is an ordinary irreducible degree \(b\) of \(G\) satisfying
\[
                       |G|=b\,q^3(q-\epsilon).                  \tag{1}
\]
In particular \(q^2\mid gr\) for \(r=[G:H]\). The comparison when \(g=1\) is [M. Enguehard, *Caractérisation des groupes de Ree*, Ch. 2 (8), pp. 73–74](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=25), following Janko and Thompson. We derive the necessary common four positions by parity and ordinary projections, allowing a nontrivial odd field group.

A faithful character of \(W\) has \(g\) distinct translates under \(R\). Indeed a nontrivial kernel of this action would give a prime-order field automorphism centralizing \(W\), impossible by the inequality in 01 §3. The same holds on the pair consisting of that character and its inverse since \(R\) is odd. The assumption on \(\mu\) gives three distinct \(R\)-orbits on such inverse pairs, cycled by \(\mu\). Indeed an automorphism fixing a faithful character is trivial and an automorphism inverting it is inversion, of even order. Take representatives \(\sigma_1,\sigma_2,\sigma_3\) for these orbits.

## 2. A local character calculation

Let \({\rm St}\) be the projective line augmentation character of \(L=L_t\). For a character \(\eta\) of \(D\) extending one of the chosen characters of \(W\), put
\[
       \lambda_\eta={\rm St}+\epsilon\,1_L+
                         \epsilon\,\operatorname{Ind}_D^L(\eta-1_D).
                                                               \tag{2}
\]
This is an irreducible character of degree \(q+\epsilon\). To check it, every nonidentity element of \(D\) lies in a unique conjugate of \(D\). Away from the involution this follows by the eigenlines. For the involution use the dihedral centralizer, whose cyclic subgroup of order \(2d>2\) is unique. The normalizer has quotient two acting by inversion. Thus the induction term without its sign vanishes off the conjugates of \(D^\#\), equals \(\eta+\bar\eta-2\) on \(D^\#\), and has norm squared
\(\tfrac12 \|\eta+\bar\eta-2\|_D^2=3\), since \(\eta\ne\bar\eta\). Its pairing with \({\rm St}+\epsilon\,1_L\) is \(-2\epsilon\) by restriction to \(D^\#\), where \({\rm St}=\epsilon\). Hence (2) is integral virtual of norm one and positive degree. On \(D^\#\) it takes value \(\epsilon(\eta+\bar\eta)\). Different inverse pairs of parameters give different rows by these values and the value at the identity.

Let \(\lambda_{j,+},\lambda_{j,-}\) use the two extensions of \(\sigma_j\) according as the value at \(a\) is \(1\) or \(-1\). These rows coincide at all odd-order elements, and are negatives on all even-order elements. Every such even element is conjugate into \(aW\) by the odd part of its involution centralizer. Set
\[
                   A_{j,\pm}=\operatorname{Ind}_{L}^{Y}\lambda_{j,\pm}.
\]
These are six distinct irreducibles. The representatives of \(Y/L\) may be taken from \(R\), which has odd order so lies in \(Y\). They normalize \(D\) since they normalize \(W\), and the formulas above transport to the corresponding translates of \(\sigma_j\). The translates for a fixed parameter are distinct, giving irreducibility by adjunction. The rows vanish off \(L\) and the signs give the same equality on odd elements and opposition on even ones as for \(L\).

## 3. Four common positions by parity

Use \(\rho\) as in 02. For \(j=1,2,3\) put
\[
             B_j=\operatorname{Ind}_H^G(1-\rho)(A_{j,+}+A_{j,-}).
\]
As in 02, this is isometric induction from the section \(tY_{\rm odd}\), with unchanged values there. The three integral virtual characters are orthogonal, each of degree zero and squared norm four, so each uses exactly four distinct signed positions.

For an ordinary irreducible \(\chi\) of \(G\), the integer \([B_j,\chi]\) is congruent modulo two to the multiplicity of \(\sigma_j\) on \(\chi|_W\). First, by adjunction and the two eigenspaces of \(t\),
\[
 [B_j,\chi]\equiv[A_{j,+}-A_{j,-},\chi|_Y]
             =[\lambda_{j,+}-\lambda_{j,-},\chi|_L]\pmod2.
\]
The last pairing is supported on the even section in \(L\). Summing on \(aW\), with denominator \(4d\) from the involution centralizer, gives
\[
 \frac{1}{4d}\sum_{w\in W}2\epsilon(\sigma_j(w)+\bar\sigma_j(w))
                                  \overline{\chi(aw)}
       =\epsilon[\sigma_j,\ w\mapsto\chi(aw)]_W.
\]
Here an inverting involution of \(D\) centralizes \(a\), so the two terms agree. The last expression has the claimed parity by the two eigenspaces of \(a\).

The multiplicities are equal for the three chosen characters since conjugation by \(\mu\) and \(R\) preserves \(\chi|_W\) and inversion is also realized. Every coefficient of \(B_j\) is \(0,1\) or \(-1\), so the supports are identical. Thus we have three mutually perpendicular rows with four entries \(\pm1\). Their common orthogonal complement contains the column of positive degrees. This forces that column to be constant. Indeed, normalizing each row by \(1/2\) gives three orthonormal rows over the rationals, so the remaining rank-one projection has diagonal \(1/4\) everywhere. It projects onto the positive degree column. Denote the common degree by \(b\). Each row has two positive entries, and after relabeling the four ordinary irreducibles \(\chi_0,\ldots,\chi_3\), the matrix of coefficients is
\[
              \eta\begin{pmatrix}
               1& 1&-1&-1\\
               1&-1& 1&-1\\
               1&-1&-1& 1
              \end{pmatrix},\qquad\eta=\pm1.                    \tag{3}
\]
For the last assertion the three positive pairs meet pairwise in one position, hence form either the three pairs through a point or the three pairs avoiding a point.

## 4. No additional restriction term

Orthogonality in §3 determines the differences of the values at \(t\), but does not alone determine the four values. We therefore give the projection argument.

At \(H\) take the sum of the ordinary central idempotents for the twelve rows \(A_{j,\pm},\rho A_{j,\pm}\). Its coefficients vanish outside \(L\) and on even elements. Indeed the two central signs cancel on \(tY\), the inductions vanish on \(Y-L\), and the two parameter signs cancel on even elements of \(L\). At an odd \(x\in L\) the coefficient is
\[
              \frac1{qd}\sum_{j=1}^3 A_{j,+}(x^{-1}).             \tag{4}
\]
This follows from degree \(g(q+\epsilon)\) and \(|H|=gq(q^2-1)\). Thus the coefficients are integral at two, as required in [IV.2, f02:compatible](../../FinalRank/02-projections.tex).

Transport this idempotent to all involution centralizers. The transported idempotents agree at all odd elements of intersections for distinct commuting involutions. To verify this first at the given \(F\), such an element with nonzero field label has coefficient zero by (4) at each letter, by 01 §4. An element of odd order and zero field label in \(C_G(F)=W P R\) belongs to \(W\). At \(1\) the transported coefficients agree. At a nonidentity member of \(W\) the sum in (4) is \(\epsilon\) times the sum of the characters in all the chosen inverse pairs and \(R\)-translates. It is invariant under \(\mu\) by construction, and \(\mu\) cycles \(F^\#\). Since all fours are conjugate by the action on the planes in \(P\), this proves the required agreement at every pair.

By f02:compatible each \(\chi_i\) in (3) restricts on the section to the projected restriction from these twelve local rows. In the notation of 02,
\[
            p_{\chi_i}\in\langle A_{1,+}^\circ,
                                A_{2,+}^\circ,A_{3,+}^\circ\rangle .
\]
The displayed basis is orthogonal of squared lengths \(1/2\), since \(2A_{j,+}^\circ=A_{j,+}+A_{j,-}\). Moreover
\([B_j,\chi_i]=[2 A_{j,+}^\circ,p_{\chi_i}]\).
Consequently the coefficients of \(p_{\chi_i}\) are exactly the column of (3). At \(t\) we obtain
\[
        (\chi_0(t),\ldots,\chi_3(t))
                     =\eta\,g(q+\epsilon)(3,-1,-1,-1).          \tag{5}
\]

## 5. The degree

Use the pair-count function \(a_G\) of 02 §3. Equation (5) and the class-sum square give
\[
         [a_G,B_j]=\frac{r^2}{|G|}\frac{8\eta\, g^2(q+\epsilon)^2}{b}.
\]
On the section \(tu\) the counting formula of 02 gives \(2a_L(u)\) for \(u\) odd in \(L\), zero for \(u\) odd in \(Y-L\). Thus the same pairing is
\[
 \frac{2|L|}{|Y|}
       [a_L,(A_{j,+}+A_{j,-})|_L]
  =\frac{2}{g}\frac{m^2}{|L|}\frac{8g}{q+\epsilon}.
\]
For the last equality the \(2g\) constituent rows all have degree \(q+\epsilon\) and involution value of absolute value two. In particular \(\eta=1\). With \(m=q(q+\epsilon)/2\) and \(|G|=2gr|L|\) this gives
\[
                      b=\frac{g r(q+\epsilon)}{q^2},
\]
equivalent to (1).

The proof uses only twelve ordinary central idempotents at a given involution, explicitly integral at two. The projections and their comparisons are the bounded ones in IV.2, with the input group order as a common order parameter. The linear algebra of the coefficient rows is of size at most four. The assumption on the action of \(\mu\) has not been deduced here. In particular a nontrivial action on \(W\) alone is insufficient when its action belongs to the field image.

