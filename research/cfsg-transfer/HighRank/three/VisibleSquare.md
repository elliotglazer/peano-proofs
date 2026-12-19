# The square direction must act trivially on the visible ternary group

Use the strong rank-three hypotheses of [Primitive, §4](Primitive.md), with \(H\) strongly 3-embedded, and the chosen lifts from [Squares, §1](Squares.md). Thus
\[
       K=O_{3'}H,\quad U\in\operatorname{Syl}_2(K),\quad
       P\in\operatorname{Syl}_3(H),\quad P\le N_H(U),\quad
       T=UT_1\in\operatorname{Syl}_2(H),
\]
where \(T_1\) normalizes \(P,U\), \(C_G(U)\le U\), and \(UPT_1/U=P\rtimes\Sigma\) with \(\Sigma=T/U\). We assume
\[
       \Sigma=C_{2^a}\times C_2,\quad a\ge2,\qquad
       E=\Omega_1\Sigma=\langle s,t\rangle,\quad
       \langle s\rangle=\Omega_1(\Sigma^2).
\]
Here \(s\) is the unique nontrivial involution in the squares, and the other generator \(t\) may be replaced by \(st\). The binary module is \(A=\Omega_1 Z(U)\). Write \(\bar P=P/C_P(A)\) for its actual image on \(A\).

**Theorem.** The involution \(s\) centralizes \(\bar P\). In particular, if \(\Sigma\) acts faithfully on \(P\) then \(C_P(A)\) has elementary rank at least two.

This includes the complement \(C_4\times C_2\) in the order-five exception of [Abelian, §2](Abelian.md). For the lifts in that case, \(P\) maps onto the normal Sylow three of \(H/K\). Thus the Sylow argument in the preimage of that group inside \(N_H(U)\) supplies the same \(T_1\), and neither \(T_1\cap U\) nor the kernel modulo \(U\) of \(N_H(U)\to H/K\) changes the action on \(P\) when restricted to its normalizer, by injectivity on \(P\). The centralizer test \(C_G(U)\le U\) uses \(O_2(H/K)=1\) as in Squares. Indeed in the exceptional case the action on the normal Sylow three has odd centralizer.

## 1. Two small linear facts

We assume throughout the proof that \(s\) acts nontrivially on \(\bar P\). For \(e\in E\) denote the fixed codimension on \(A\) by \(d(e)\).

First, a transvection \(e\) normalizing a binary 3-group of matrices \(J\) satisfies
\[
            [J,e]=1\quad\text{or}\quad
            J=[J,e]\times C_J(e),\qquad [J,e]\cong C_3
\]
where the direct product and order apply in the second alternative. Indeed in the second case the \(J\)-conjugates are exactly three transvections by the calculation in [KernelLine, §3](KernelLine.md). Two generate \(S_3\), acting on the plane \(D\) spanned by their displacement lines and fixing pointwise the intersection \(D'\) of their two fixed hyperplanes. These spaces are complementary by the cross evaluations equal to one. All three transvections lie in that \(S_3\). Hence their products generate the indicated order-three group, normal in \(J\), central there by odd order and inverted by \(e\). Coprime action gives the product. In particular \(D=[A,[J,e]]\) and \(D'=C_A([J,e])\) when the ambient space is \(A\).

Apply this to \(J=\bar P\) on the faithful moving summand \([A,P]\). A nontrivial commutator \([\bar P,s]\) could not be a cyclic group of order three inverted by \(s\), since a square root of \(s\) normalizes this cyclic group. Therefore
\[
                           d_{[A,P]}(s)\ge2.                         \tag{1}
\]

Second, let \(J\) be a finite 3-group of matrices on a space over a finite field of characteristic two. A normalizing four-group whose three nonidentity members act as transvections with the same fixed hyperplane must centralize \(J\). To see this, write these operators as
\[
                      1+u f,\qquad 0\ne u\in D
\]
with \(f\) a fixed linear functional and \(D\) a binary plane in its kernel. The four-group intersects \(J\) trivially. For \(g\in J\) compare these operators with their \(g\)-conjugates \(1+v^g f^g\). If the cross evaluations \(f(v^g)\) and \(f^g(u)\) are both nonzero, the product of the two transvections has odd order. Indeed on the plane spanned over the field by \(u,v^g\) it has determinant one and trace the nonzero product of the evaluations. Thus it is diagonalizable with no eigenvalue one there. On the complementary intersection of the two hyperplanes the product is trivial. But if such a pair exists we can choose \(u\ne v\), since a nonzero linear map from a binary plane takes nonzero values on at least two of its members. The product would then have nontrivial image in the four-group modulo \(J\), impossible.

Consequently for \(v=u\) the product is unipotent, as one cross evaluation vanishes. For example its action on the span of the two displacement vectors is triangular with diagonal one, and it acts trivially modulo that span. It also belongs to \(J\), so it is trivial. Thus each transvection commutes with \(J\).

## 2. A cost of four unless some direction costs at most one

We prove
\[
    d(e)\ge2\text{ for every }e\in E^\#
           \quad\Longrightarrow\quad d_A(E)\ge4 .                   \tag{2}
\]
Suppose instead \(d_A(E)\le3\). Extend scalars to a finite splitting field for \(P\), as in [Square, §1](Square.md). Decompose into the sums of copies of each simple type for \(P\). The actions of \(\Sigma\) and scalar Frobenius permute the types and commute on them, so we may group the types into orbits under an abelian permutation group. Each such orbit has equal dimensions \(h\) of its individual isotypic spaces. Every nontrivial type has at least two Frobenius conjugates. Indeed take a central element of order three in the image of the type. Its nontrivial scalar is changed by squaring, as is seen using the same element of \(P\) before and after conjugation of coefficients.

If \(s\) moves a type in an orbit of length \(m\), it acts without fixed points there. The transitive abelian permutation image acts regularly and contains a square root of that nonidentity involution. Thus \(4\mid m\). The displacement of \(s\) there is \(mh/2\), so \(m=4,\ h=1\). The regular permutation image is cyclic of order four. Some nonidentity member \(e\in E\) fixes all four types and therefore acts trivially on their one-dimensional spaces. This leaves \(d(e)\le3-2=1\), impossible. Thus \(s\) fixes all the types.

Choose a type on which \(s\) acts nontrivially by conjugation on the image of \(P\), possible by our standing assumption. Its dimension as a simple module is at least three by the odd-group weight decomposition in Square §1, since on a linear type the image is scalar. If another member of \(E\) moves this type, its displacement on the orbit is at least \(mh/2\ge3\). Equality forces the two spaces to be interchanged and their common \(E\)-fixed space to project onto each individual space, being the entire graph of the interchange. Since \(s\) preserves both spaces, it fixes each pointwise, impossible.

Hence \(E\) fixes all types in this orbit. Its fixed codimension is the same on all of them, positive and summing to at most three. Thus on each it is one, and the orbit contributes at least two in total. No nonidentity member of \(E\) can be trivial on the chosen space, since it would then be trivial on the orbit, with at most one remaining displacement elsewhere. On the chosen space we therefore have three transvections with the same fixed hyperplane. The second observation in §1 shows \(s\) centralizes the image of \(P\) there, a contradiction. This proves (2).

By [Twice](Twice.md) equations (1) and (2) force an involution \(t\in E\setminus\langle s\rangle\) with
\[
                                d(t)\le1 .                          \tag{3}
\]
We need no assumption that \(t\) itself lifts to an involution in \(T\).

## 3. Adjoining the low-cost direction

Let
\[
       U_*=\sigma^{-1}(\langle t\rangle),\qquad
       A_*=C_A(t)=\Omega_1Z(U_*),\qquad S_*=\Sigma/\langle t\rangle ,
\]
where \(\sigma:T\to\Sigma\) is the given map. The identity for \(A_*\) follows from \(C_G(U)\le U\). The quotient \(S_*\) is cyclic, and its unique involution is induced by \(s\).

The normalizer of \(U_*\) in \(H\) contains a plane at three. Indeed
\[
                  \bar P=[\bar P,t]\times C_{\bar P}(t)
\]
where the first factor is trivial or cyclic of order three, by (3) and §1. A square root of \(s\) in \(\Sigma\) preserves both factors and \(s\) centralizes the first. Thus \(s\) acts nontrivially on the second, which cannot be cyclic since a square automorphism of 2-power order on a cyclic 3-group is trivial. By coprime lifting \(C_P(t)\) maps onto this noncyclic group. It is noncyclic and hence has elementary rank at least two by the rank-one test for odd groups. It normalizes \(U_*\), since it centralizes any chosen lift of \(t\) from \(T_1\) and normalizes \(U\).

Moreover there is a \(P,s\)-invariant subspace \(A'\le A_*\) such that
\[
                      d_{A'}(s)\ge2,\qquad \dim A'\ge4.              \tag{4}
\]
If \(t\) centralizes \(\bar P\), take \(A'=[A,P]\). Indeed a possible displacement line of \(t\) is fixed by \(P\), so \(t\) fixes \([A,P]\), and (1) applies. If \([\bar P,t]\ne1\), take the complement \(D'\) in §1 as \(A'\). The plane \(D\) is invariant under \(\Sigma\), and \(s\) fixes it since a 2-power-order element of \(\mathrm{GL}_2(2)\) squares to one. Thus the whole displacement of \(s\) lies on \(D'\), proving (4) here too. The dimension assertion follows because an involution of displacement two or more acts in dimension at least four.

We apply the proof of Twice with \(U_*,A_*,S_*\) in place of \(U,A,S\). Its rank-zero and rank-one tests suffice, and we specify the replacements because the whole \(A_*\) need not be \(P\)-invariant.

* We have \(N_G(J(U_*))\le H\) by the plane in \(N_H(U_*)\) just constructed, where \(J\) is the join of largest elementary subgroups. The same plane gives \(C_G(A_*)\le H\).
* Every hyperplane of \(A_*\) meets \(A'\) in codimension at most one there. Its centralizer lies in \(H\) by the first weight argument of Twice §1 on \(A'\). Also \(C_G([A_*,s])\le H\) by the second argument there on \(A'\), since \([A',s]\ne0\). The triple used for that argument is invariant under the single involution \(s\) acting on \(P\).
* Every nonzero realized direction of \(S_*\) has rank one and fixed codimension at least two by (4). Therefore the crossing, equality and one-active-factor arguments of Twice §§2–4 now apply verbatim. The final displacement uses the operator induced by \(s\), so the original element \(s\in\Sigma\) suffices.

This gives the contradiction proving the theorem. Finally if \(\Sigma\) is faithful on \(P\), then \(1\ne[P,s]\le C_P(A)\). This group cannot be cyclic, since a square root of \(s\) normalizes it and \(s\) acts nontrivially on it by coprime action. This proves the elementary rank assertion.

## 4. What remains

The conclusion is about the action on \(A\), not that on the full Sylow subgroup \(U\). In particular every nonzero subgroup of \(A\) now has normalizer contained in \(H\) by a common elementary plane in \(C_P(A)\). The possibilities with this large kernel require a further argument. All uses of splitting fields in §2 can be made with finite extensions containing the roots of unity of order \(|P|\), using the weight decomposition in Square. The only invariant triple used after adjoining \(t\) is for the single involution \(s\).
