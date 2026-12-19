# Twice the rank on the center

We use the setting of [Primitive, §4](Primitive.md), with strong 3-embedding of \(H\), its local containment condition, and a Sylow \(T\) at two of \(H\). In particular every 2-local whose intersection with \(H\) contains an elementary 3-plane is contained in \(H\). Let \(U\triangleleft T\), \(A=\Omega_1 Z(U)\), and assume that \(P\le H\) of elementary 3-rank three normalizes \(U\). Suppose that
\[
              \sigma:T\longrightarrow S=T/U
\]
is abelian of 2-rank at most two. We assume \(A\ne0\) and that \(S\) acts nontrivially on \(A\) by at least one involution. Assume also that the action on \(A\) extends to \(P\rtimes S\), for an action of \(S\) on \(P\), inducing the given action of \(P\). For the last condition it suffices to have this for \(P\rtimes\Omega_1 S\). Call \(B\le S\) realized when it is the image of an elementary abelian subgroup of \(T\), and put
\[
                 d_A(B)=\dim A-\dim C_A(B).
\]

**Theorem.** It is impossible that
\[
                     d_A(B)\ge2r_2(B)
                  \quad\text{for all realized }B\le S .              \tag{1}
\]
In particular some nontrivial elementary involutory direction is realized. This formulation applies to \(C_{2^a}\times C_2\), and does not require that every involution of \(S\) lift to an involution of \(T\).

The hypotheses hold for the ordinary abelian complement of [Lifts](Lifts.md) with \(U\) Sylow in \(K=O_{3'}H\) and the chosen lifts of \(P,S\), provided that some involution of \(S\) acts nontrivially on \(A\). The same applies when \(H/K\) has the extra odd factor of order five and the chosen lifts exist, since the argument only sees \(P,S\) on the local side.

## 1. Normalizing an intersection

Choose an \(\Omega_1 S\)-invariant elementary triple in \(P\) by [Code, §1](Code.md), and use its individual weights over \(\mathbf F_4\). We will need three observations.

* In any subspace of codimension at most one in \(A\) there is a nonzero vector centralized by a plane of \(P\), provided \(\dim A\ge2\). Indeed a nontrivial binary weight pair has dimension at least two and is centralized by the plane killing its weight. If every weight is trivial, any plane works.
* For any involution \(s\in S\) acting nontrivially, \(C_G([A,s])\le H\), by [NormalPlane, §1](NormalPlane.md). Equivalently one can use a nonzero binary subspace of \([A,s]\) normalized by a plane in the triple. When a pair is moved, the two weights agree on such a plane.
* If \(B\le S\) is elementary of rank two and \(d_A(B)=4\), then
  \[
                             C_G(C_A(B))\le H.                        \tag{2}
  \]
  Indeed a weight orbit of size one or two gives a nonzero subspace of \(C_A(B)\) normalized by a plane. For an orbit of length two take the plane on which the weights agree. Its scalar action preserves the \(B\)-fixed subspace of the sum over that orbit, which is nonzero by the 2-group action. Taking also the opposite orbit descends this subspace to the binary field. For length one take a plane killing the weight. In the absence of such orbits every orbit has size four, with trivial stabilizer, so the fixed codimension is a sum of multiples of three by the regular action. This contradicts four.

In each case the containment follows by taking the normalizer of the nonzero binary subspace, which is a 2-local. These observations also give \(C_G(C_A(B))\le H\) when \(B=1\) or \(B=\langle s\rangle\) with \(s\) acting nontrivially. In the latter case \([A,s]\le C_A(s)\) by characteristic two.

## 2. Crossing the normal subgroup at two

Assume (1). Write \(J(D)\) for the join of the elementary subgroups of largest order in a 2-group \(D\). Every largest \(L\) in \(T\) lies in \(U\), since otherwise \((L\cap U)A\) is larger by (1). Thus \(J(T)=J(U)\), whose normalizer lies in \(H\) by \(P\). In particular \(N_G(T)\le H\). Take a minimal escaping \(X\) over \(T\) as in Primitive §4, with
\[
             R=O_2(X),\quad M=X\cap H,\quad C=\operatorname{core}_X(M).
\]
Then \(T\) is Sylow at two in \(X\), \(1<R<T\), \(C_X(R)\le R\), \(T\cap C=R\), and \(M\) is the unique maximal proper overgroup of \(T\) in \(X\). There exists a largest \(L\) in \(T\) outside \(R\), since otherwise \(J(T)=J(R)\triangleleft X\). Fix one, so \(A\le L\le U\).

Recall from [RegularSigns, §1](RegularSigns.md) that if \(E\le T\) is elementary with \(a=r_2(ER/R)>0\), then on each simple binary \(X\)-module with image more than a 2-group it costs at least \(a\) in fixed codimension. Equality forces \(ER=T\) and \(a\) odd by the offender argument in [CentralStrict, §1](CentralStrict.md), including \(a=1\). These assertions use only the properties of the escaping subgroup, strong embedding, ranks and section certificates. Fixed codimensions on successive factors give a lower bound on the total. We call a simple factor active when its action has image more than a 2-group. All others are trivial.

We claim \(A\le R\). Suppose otherwise, put \(A_0=A\cap R\), \(a=\dim A/A_0\). The module \(R/\Phi(R)\) is faithful for \(X/R\) by \(C_X(R)\le R\) and the Frattini kernel test. The subgroup \(A\) fixes the image of \(R\cap U\) there, of codimension at most two by the abelian projection. Consequently \(a\le2\), with equality impossible by the odd rank conclusion above. Thus \(a=1\).

Choose \(x\in X\) with \(A\nleq M^x\), possible by \(T\cap C=R\). Write \(\sigma_x\) for the transported projection at \(T^x\). Put
\[
                    b=r_2(\sigma A_0^x),\qquad
                    c=r_2(\sigma_x A_0).
\]
Here \(R\le T\cap T^x\) ensures both projections exist. Since \(A_0\cap U^x\) centralizes \(A_0^x\), we have
\[
                  2b-1\le d_{A_0}(\sigma A_0^x)\le c
\]
by (1), and \(2c-1\le b\) by reversal. Hence either both are zero or both are one. In the zero case \(A\) centralizes \(A_0^x\), a hyperplane of \(A^x\), contradicting §1 since \(\dim A\ge2\) by the assumed nontrivial involution action. In the other case
\[
                 A_0^x\cap U=C_{A^x}(\sigma_x A_0) .
\]
Indeed the left side has codimension two in \(A^x\) and lies in the right side, whose codimension is at least two. But \(A\) centralizes the left side, and §1 at the conjugate label puts it inside \(H^x\), again impossible. This proves the claim.

Now
\[
                            V=\langle A^X\rangle
\]
is elementary and contained in \(R\cap U\). Indeed repeat the two projection inequalities on \(A,A^x\) with no lost dimension. This gives \(2b\le c,\ 2c\le b\), hence both zero. In particular \(A\) commutes with each translate, and the same holds between any two translates.

## 3. The equality test

Put \(B_0=L\cap R\),
\[
      j=r_2(L/B_0)>0,\qquad k=r_2(B_0/C_{B_0}(V)).
\]
Then
\[
                   2k\le d_V(B_0)\le d_V(L)\le j+k.                \tag{3}
\]
For the first inequality, starting with \(B_0\) pass to the successive kernels of its actions on the \(A^x\). A rank drop of \(b\) increases the common fixed space in \(V\) by at least the fixed codimension on this \(A^x\) of the previous subgroup. This is at least \(2b\) by (1), since the subgroup projects at \(x\) to a realized group acting faithfully there by (1) on its lines. The final subgroup is the kernel on \(V\). For the last inequality compare \(L\) with \(C_L(V)V\) and use \(L\cap V\le C_V(L)\).

If \(k=j\), all inequalities in (3) are equalities. In particular \(C_V(L)=C_V(B_0)\). For **each** \(x\) we may put \(A^x\) first in the kernel calculation, proving
\[
                       d_{A^x}(B_0)=2r_2(\sigma_x B_0).
\]
Thus by §1 the centralizer of \(C_{A^x}(B_0)\) lies in \(H^x\), including the case of rank zero. But \(L\) centralizes this space. It follows that \(L\le M^x\) for every \(x\), contradicting \(L\nleq R\). Hence \(k<j\).

## 4. One active factor

An active factor exists on \(V\), since \(C_X(V)\le M\) by the plane normalizing \(A\). Otherwise \(X\) would have 2-group image on \(V\) by triangularity, giving \(X=C_X(V)T\le M\). By (3), \(d_V(L)<2j\), so there is exactly one active factor in a composition series, say \(V_2/V_1\). Write \(O=O^2(X)\) for the subgroup generated by the odd-order elements. Then
\[
       X=OT,\quad [V,O]\le V_2,\quad [V_2,R]\le V_1,\quad [V_1,O]=0.
\]
The assertions about \(O\) follow from triangularity on the other factors, and \(R\) acts trivially on every simple factor since it is a normal 2-subgroup. Since \(T\) preserves \(A\) and \(V\) is spanned by its \(X\)-translates,
\[
                   V=A+V_2,\qquad [V,R\cap U]\le V_1.               \tag{4}
\]
Thus \(O\) centralizes every displacement by \(R\cap U\).

We only need that \([R,L]\) centralizes \(A\), immediate from \(L\le U\triangleleft T\). By (4) the subgroup \([R,L]\) acts trivially on \(V/V_1\). Its \(X\)-conjugates do as well. Put \(J_*=\langle L^X\rangle\). Since \(L\nleq C\) we have \(J_*\nleq M\), thus \(J_*T=X\) by uniqueness over \(T\). Consequently \(O\le J_*\) and \([R,O]\) acts trivially on \(V/V_1\). On this quotient \(O\) and \(R\) therefore commute. As \([V,O,R]\le[V_2,R]\le V_1\), commuting the operators on the quotient gives
\[
                         [V,R,O]\le V_1 .
\]
Each odd-order element fixes \(V_1\), so iteration gives
\[
                             [V,R,O]=0 .                              \tag{5}
\]

If a member of \(B_0\) acts nontrivially on \(A^x\), its projection at \(x\) is an involution. By (5) and §1 we have \(O\le H^x\), contradicting \(X=OT^x\). Thus \(B_0\) centralizes every \(A^x\) and \(k=0\). Now \(d_V(L)=j\) by (3) and the lower bound, giving \(LR=T\). Hence \(\sigma R=S\) since \(L\le U\). Choose an involution of \(S\) acting nontrivially on \(A\). Its displacement belongs to \([V,R]\) even if its lift has order greater than two. Equations (5) and §1 imply \(O\le H\), a final contradiction.

## 5. Scope and checks

* The lower bound (1) is only used on realized groups, and the displacement in the very last step only requires a nontrivial operator induced by an involution in the abstract quotient. No splitting of \(T\to S\) is involved.
* Rank two enters the initial test with \(R/\Phi(R)\) and the equality calculation in (3). The argument from one active factor through (5) uses neither the classification of the primitive quotient nor a bound on the rank of \(S\). It needs only \(V=\langle A^X\rangle\) elementary, \(A\) normalized by \(T\), and \([R,L]\) centralizing \(A\). In particular it works for arbitrary \(T/U\).
* The nontrivial involution action in the hypotheses is needed when no nonzero realized direction is available a priori. If (1) is being tested in a setting where one nonzero direction is known to be realized, the involution action already follows from (1).
* All comparisons involve subgroups, finite normal closures, binary composition series and weight spaces over the field of four elements. The only primitive result used is the offender conclusion cited in §2.
