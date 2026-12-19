# Recovering the multiplication in a Sylow three-subgroup

Continue with [R1](01-action.md) and [R2](02-centralizer.md). Write \(K=\mathbf F_q\), \(q=3^f,\ f\ge3\) odd. In this note \(X\) denotes the translations in \(L\) and \(M=XZ\) as before. We give the special class-three calculation directly. The comparison for the coordinates is [Enguehard, §4 (4), pp. 98–99](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=51).

**Theorem R3.** There is a Frobenius power \(\sigma=3^j\), \(1\le j<f,\ (j,f)=1\), with \((\sigma+2,q-1)=1\), coordinates \((x,y,z)\in K^3\) on \(U\), and an isomorphism \(K^\times\to T,\ w\mapsto [w]\), for which \(Z\) is the first axis, \(X\) the second axis, \(t=[-1]\), and
\[
\begin{split}
 (x,y,z)(x',y',z')=
 \big(&x+x'+zy'+z^2(z')^\sigma+z^{\sigma+1}z'-z^\sigma(z')^2,\\
      &y+y'+z^\sigma z'-z(z')^\sigma,\quad z+z'\big),\\
 [w](x,y,z)[w]^{-1}={}&
      (w^{\sigma+2}x,w^{\sigma+1}y,wz).
\end{split}                                                        \tag{1}
\]
In particular \((x,y,z)^3=(z^{\sigma+2},0,0)\), so every element of \(U-M\) has order nine. The precise exponent \(\sigma\) remains to be determined.

## 1. The commutator maps

Use \([a,b]=aba^{-1}b^{-1}\) for commutators in this note. On \(U/M\) the cyclic \(T\) acts regularly off zero. Its irreducibility gives a field of scalars of order \(q\), obtained by adjoining a generator to the prime field in the endomorphism algebra. Indeed any nonzero cyclic module vector identifies the space with the quotient by the irreducible minimum polynomial. This gives the specified \(w\mapsto[w]\) and the coordinate \(z\). The irreducible modules \(M/Z\) and \(Z\), each of dimension \(f\) over the prime field, likewise have coordinates in \(K\). On each, \([w]\) acts by a fixed power of \(w\). All coordinates may be replaced by a fixed Frobenius power or a scalar times one, independently. The action of \(t\) on the three successive layers is \(-,+,-\) by R1.

Commutation gives the nonzero alternating biadditive map
\[
          b_0:(U/M)\times(U/M)\longrightarrow M/Z
\]
and the biadditive map
\[
          c:(U/M)\times(M/Z)\longrightarrow Z .
\]
The first is defined modulo the central \(Z\), the second is well defined by commutativity of \(M\). The second has no nontrivial zero pair, by \(C_U(x_0)=M\) for each \(x_0\in X^\#\). Both maps are \(T\)-equivariant. We use also
\[
 c(r,b_0(z,w))+c(z,b_0(w,r))+c(w,b_0(r,z))=0,                      \tag{2}
\]
the class-three commutator identity. For a direct verification, collect a product of three lifts \(RZW\) in reverse order using \(ab=[a,b]ba\). Interchanging first \(R,Z\) contributes the central term \([Z,[R,W]]\) on moving the three commutators to the left. Interchanging first \(Z,W\) contributes \([R,[Z,W]][W,[R,Z]]\). The three ordinary commutators commute in \(M\), giving (2).

Over \(K\) every additive endomorphism is uniquely a sum of \(x^{3^i}\) with coefficients in \(K\), \(0\le i<f\), by the root bound and dimension. Consequently every biadditive map has a unique expansion in \(z^{3^i}w^{3^k}\). The weights for \(b_0\) are \(3^i+3^k\bmod q-1\). With distinct indices these are distinct for distinct unordered pairs, by the ternary digits, and are less than \(q-1\). Hence \(b_0\) has a single alternating pair of terms. Applying a Frobenius power on its output puts it in the form
\[
               b_0(z,w)=\kappa(z^\sigma w-zw^\sigma),\qquad
               [v]:y\longmapsto v^{\sigma+1}y,
                                                                    \tag{3}
\]
where \(\kappa\ne0,\ \sigma=3^j,\ 0<j<f\).

The terms of \(c(z,y)\) have weights \(3^i+3^k+3^{k+j}\), reading indices modulo \(f\). The last two indices are distinct, so there are no ternary carries and the largest sum is at most \(2\cdot3^{f-1}+3^{f-2}<q-1\). All occurring terms thus have the same multiset of three indices. Suppose the three indices are distinct. Expand (2) using (3). Each term \(c_{ik}z^{3^i}y^{3^k}\) contributes \(\kappa^{3^k}c_{ik}\) times the alternating determinant on the three Frobenius powers, in the order \(i,k+j,k\).

Normalize \(\kappa=1\) for this test by scaling the \(y\) coordinate. Every possible order \(i,k+j,k\) is a cyclic shift of the others. Indeed two directed edges \(k\to k+j\) on the same three indices, if distinct, form a directed path, since addition by \(j\) is a permutation and it has no two-cycle as \(f\) is odd. Hence all determinants occur with the same sign. The determinant polynomial is nonzero as a function on \(K^3\) by distinct monomials of individual degrees less than \(q\). Thus (2) forces \(\sum c_{ik}=0\). This gives \(c(1,1)=0\), impossible.

There is therefore a repeated index, necessarily \(i=k\) or \(i=k+j\). There is only one possible term: the repeated index is \(i\), and the directed edge joining the distinct indices is unique since no two-cycle occurs. We may reverse the orientation in (3) by applying the inverse of \(\sigma\) to the \(y\) coordinate and using \(\sigma^{-1}\) in place of \(\sigma\). Thus the repeated index may be taken to be \(k=i\). Apply a Frobenius power to the central coordinate to remove this common shift. Finally scale the second and first coordinates, in that order, so that
\[
              b_0(z,w)=2(z^\sigma w-zw^\sigma),\qquad
              c(z,y)=zy .                                         \tag{4}
\]
The action on \(Z\) has weight \(\sigma+2\), a unit modulo \(q-1\) by regularity. The kernel of \(w\mapsto b_0(z,w)\) at any \(z\ne0\) is \(z\) times the fixed field of \(\sigma\). In the notation of R2 §4 that kernel has size
\[
              |K_y|/|M|=3q\cdot q/q^2=3
\]
for a lift of \(z\). Hence \((j,f)=1\).

## 2. Removing the extension ambiguity

Write the actual elements on the first and second axes as \(Z(x),X(y)\), using the \(T\)-stable subgroup \(X=C_U(t)\) to lift \(M/Z\). Choose a \(T\)-equivariant section \(D(z)\) for \(U/M\), taking \(D(0)=1\), with
\[
                          D(-z)=D(z)^{-1}.
\]
Indeed choose a \(t\)-inverted lift of \(1\) as in R2 §3, then transport by \(T\), which is regular on nonzero labels. Express
\[
     D(z)D(w)=Z(k(z,w))X(b(z,w))D(z+w).
\]
Conjugation by \(t\) gives \(b(-z,-w)=b(z,w)\), while inversion gives \(b(-w,-z)=-b(z,w)\) by comparison modulo \(Z\). Thus the commutator equation \(b(z,w)-b(w,z)=b_0(z,w)\) forces
\[
                         b(z,w)=z^\sigma w-zw^\sigma .
\]
The central term in associativity satisfies
\[
 k(z,w)+k(z+w,r)-k(w,r)-k(z,w+r)=z b(w,r),                        \tag{5}
\]
because \(D(z)X(y)=Z(zy)X(y)D(z)\). In characteristic three a particular normalized solution of the required weight is
\[
                     k_*(z,w)=z^2w^\sigma+z^{\sigma+1}w-z^\sigma w^2 .
\]
Indeed its three terms contribute respectively \(-zwr^\sigma\), \(z^\sigma wr+zw^\sigma r\), and \(-z^\sigma wr\) to the left of (5).

Let \(\ell=k-k_*\). Its homogeneous equation makes
\[
          (x,z)(x',w)=(x+x'+\ell(z,w),z+w)
\]
a central extension of the additive third axis by the first. This extension still admits the indicated \(T\)-action. Its alternating commutator into the first axis is zero since \(t\) acts as minus on both axes. Its cube map is consequently additive, factors through the third axis, and is \(T\)-equivariant into the first. Such an additive map is zero: the weight \(\sigma+2\) has a digit two and a digit one, hence is not congruent to any \(3^i\) modulo \(q-1\). The extension is elementary abelian. Average a linear section over \(T\), of order prime to three, to obtain an equivariant section \((p(z),z)\). Its defining identity reads
\[
                      \ell(z,w)=p(z+w)-p(z)-p(w).
\]
Replacing \(D(z)\) in the original group by \(Z(p(z))D(z)\) now gives \(k_*\) exactly. The product of \(Z(x)X(y)D(z)\) with \(Z(x')X(y')D(z')\) is (1). Substituting twice gives the cube formula. In particular no choice of a representative of an extension class has been assumed.

The scalar construction uses spaces of dimension \(f\), sums of up to \(f^2\) monomials and ordinary linear averaging on \(q-1\) elements. Each identity is polynomial with explicitly bounded exponents or an identity on the finite multiplication table. The field facts are those of [Part I, Chapter 3](../../../OddOrder/03-characters.tex).
