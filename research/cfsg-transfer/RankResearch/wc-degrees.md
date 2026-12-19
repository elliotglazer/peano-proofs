# Wreathed Sylow subgroups. Degrees and the involution index

This note continues [the local table](w-local.md), [the Fourier vectors](w-fourier.md) and [the integral Gram calculation](w-gram.md). It supplies the argument referred to there as “w-degrees”. The same two local differences determine the degree in all sizes, including the smallest base \(C_4\times C_4\). We use only ordinary characters and their integral isometry. In particular there is no assumption here that the local layer centralizes the odd core.

## 1. Statement and the exact input

Let \(G\) be nonabelian simple with the fusion and local structure of the cited notes. Write \(S=C_m\wr C_2\) for a Sylow 2-subgroup, \(m=2^a\ge4\), \(M=m/2\), \(B_{\rm base}=C_m\times C_m\), \(z\) for the central involution, \(H=C_G(z)\), \(O=O_{2'}(H)\), and \(Y\triangleleft H/O\) for the plane group modulo its odd scalars. The index \(\gamma=[H/O:Y]\) is odd. Use
\[
 h=\delta q\equiv1\pmod4,\qquad \delta\in\{1,-1\},\qquad
 m=(q-\delta)_2,\qquad k=(q-\delta)/m .
\]
Here \(q\ge3\) is an odd prime power. Let \(y\) be a noncentral involution of \(H\) and put
\[
 e=[O:C_O(y)],\qquad r=[G:H],\qquad T=h^2+h+1 .
\]

**Theorem.** The first configuration of [the Gram calculation](w-gram.md) holds. In its signed coordinates, writing \(\mathbf 1\) for the principal row, the degrees and two order formulas are
\[
\begin{array}{c|rrrrrrr}
 &\mathbf 1&b_0&c_j&p&a_i\ (i\ne0)&b_i\ (i\ne0)&r_o\\ \hline
 1&1&h^3&h^3-1&T-1&T&hT&(h+1)T .
\end{array}
\]
\[
 \boxed{\quad r=e^2 q^2 T,\qquad
 |G|=e^2 |O|\gamma\, m q^3(q^2-1)T .\quad}
\]
Here \(j\) is odd and \(o\) runs through the free orbits on exponent triples. If \(d\) is a positive integer, the candidate order
\[
                  q^3(q^2-1)(q^3-\delta)/d
\]
is equivalent to \(d\,e^2|O|\gamma=k\). In particular if \(O\) centralizes \(y\), \(\gamma=1\) and \(|O|=k/d\), it is the resulting order. The present theorem leaves the determination of those local factors separate.

We specify the needed conclusions of the preliminary notes to keep the dependency check local. The involutions of \(G\) are conjugate. In \(Y\) there is a single class \(\mathcal J\) of noncentral involutions of size
\[
 n=|Y|/[m(q-\delta)]=q(q+\delta)=h(h+1).
\]
Its representative has coordinates \((M,0)\) in the base, up to the swap. In the signed local rows \(A_i,B_i,P_{ij},C_j\) the degrees are \(1,h,h+1,h-1\) respectively. On \(\mathcal J\) the values are
\[
 (-1)^i,\qquad (-1)^i,\qquad (-1)^i+(-1)^j,\qquad 0 .
\]
The indices are residues modulo \(m\), with \(i'=i+M\). The last family is indexed only by odd \(j\).

Let \(I\) be the extension, inflation and induction of [the local isometry](w-local.md#5-the-isometry). The local functions
\[
 \Delta_{ij}=A_i-B_i+C_j,\qquad
 D_i=A_i+B_{i'}-P_{i i'}
\]
are supported on elements with involution power \(z\). As usual, the involution power of an even-order element is the unique involution in its cyclic subgroup. We also use the induced Fourier differences \(V_o\) of [the Fourier calculation](w-fourier.md). Each is perpendicular to the degree vector of \(G\). The coordinates and involution entries used below come from sections 1, 3 and 5 of [the Gram calculation](w-gram.md).

## 2. The pair identity

Here is the counting argument, including odd kernels. Every involution of \(H\) lies over \(Y\), since \(\gamma\) is odd. The fiber of the central involution \(zO\) contains only \(z\) among involutions because \(z\) is central in \(H\) and \(O\) is odd. Over each member of \(\mathcal J\) the involution lifts form one \(O\)-orbit, by Sylow conjugacy in the preimage of the order-two group. There is a lift since that preimage has even order, and its Sylow subgroups at 2 have order two. Conjugacy in \(Y\) makes the orbit sizes constant, equal to \(e\). These are all the other involutions of \(H\).

Write a signed expansion \(If=\sum_\chi v_\chi\chi\) on the global list and \(f=\sum_\rho f_\rho\rho\) on the local list, for any \(f\) in the isometry domain. A signed row is an irreducible or its negative, with both its value and its degree bearing that sign. For \(y_0\in\mathcal J\),
\[
 \sum_\chi v_\chi\frac{\chi(z)^2}{\chi(1)}
       =\frac{e^2 n^2}{r}\sum_\rho f_\rho
                               \frac{\rho(y_0)^2}{\rho(1)} .
 \tag{1}
\]
In fact the left side is the trace in \(If\) of the square of the class average of the \(r\) involutions. The scalar on an ordinary irreducible is its trace at \(z\) divided by its degree. This identity extends by linearity to either sign. In particular the square here is the ordinary square.

Each ordered pair of involutions contributes \(If\) at its product, divided by \(r^2\). A contribution requires a product of even order. Conjugate its involution power to \(z\). Both involutions invert their product and hence belong to \(H\). Neither can be \(z\), since multiplication of \(z\) with another involution of \(H\) gives an involution different from \(z\). Thus their images are in \(\mathcal J\). Conversely for an ordered pair of images in \(\mathcal J\), all \(e^2\) choices of involution lifts have a product whose order differs from the image order by an odd factor. If the image product has involution power \(zO\), the power of the lifted product is \(z\) by uniqueness in this fiber. If the image lacks this power, its contribution to the sum for \(z\) is zero.

On a product with involution power \(z\), induction from \(H\) contributes exactly its value before induction, since only conjugations preserving \(z\) can meet the support. This value equals \(f\) on the image product in \(Y\). Thus the unnormalized sum for power \(z\) is \(e^2\) times the corresponding sum for \(\mathcal J\), including the zero terms. There are \(r\) possible powers by fusion. Applying the class average formula to \(\mathcal J\) gives (1). The use of \(Y\) here introduces no factor of \(\gamma\).

## 3. Common degree coordinates in the two configurations

Put \(X=b_0(1)\), \(C=X-1\), and for any \(i\ne0\) write
\[
 A_i^{\rm g}=a_i(1),\qquad B_i^{\rm g}=b_i(1).
\]
The signed rows \(a_i,b_i,c_j,p,r_o\) are distinct nonprincipal positions, with \(a_0=\mathbf 1\). Hence their absolute degrees are greater than one by simplicity. From \(I\Delta_{ij}=a_i-b_i+c_j\), zero at one, we get \(c_j(1)=C\) and \(B_i^{\rm g}=A_i^{\rm g}+C\).

We need the following precise consequences of the Fourier differences, including their behavior under the alternative reflection. Set
\[
 U_0=\mathbf 1+b_0+2p,\qquad U_{o_i}=a_i+b_i,\qquad U_o=r_o
\]
where \(o_i\) is the orbit of \((i,i,-2i)\), and \(o\) on the right is free. In the first configuration \(V_o=U_o-U_0\). In the second take \(u=a_M+b_M+p+r_*\) for the extra signed position \(r_*\). Then \(V_o=U_o-U_0+u\) except at \(o_M\), where the correction is zero. This is exactly the reflection of the Gram calculation since \(u\cdot(U_o-U_0)=-2\) off \(o_M\).

Consequently all \(A_i^{\rm g}\) with \(i\ne0,M\) equal a common \(A\), and \(B_i^{\rm g}=B=A+C\) there. Indeed each \(A_i^{\rm g}+B_i^{\rm g}\) equals the degree of \(U_0\) minus a common correction by perpendicularity of \(V_{o_i}\). The free rows have degree \(A+B\) by the same calculation. In the first configuration also \(A_M^{\rm g}=A\), \(B_M^{\rm g}=B\), and \(p(1)=A-1\) by \(I D_0=\mathbf 1-a_M+p\).

Take **any odd** \(i\). Both \(i,i'\) avoid \(0,M\), are distinct and have the same parity since \(m\ge4\). The orbit \(f_i\) of \((i,i',-i-i')\) is free since the third entry is even. The support calculation in section 3 of the Gram note gives, in both configurations,
\[
 I D_i=a_i+b_{i'}-r_{f_i}.
\]
The relabeling allowed there interchanges \(i,i'\) together on the pair of differences. It preserves parity and \(f_i\), the only data needed in (1). The involution values in either configuration are
\[
 b_0(z)=h,\quad c_j(z)=-(h-1),\quad
 a_i(z)=-h,\quad b_i(z)=b_{i'}(z)=-1,\quad
 r_{f_i}(z)=-(h+1).
\]
For the last value two entries of the triple are odd and one even. None of these coordinates belongs to the reflecting vector.

## 4. Two quotients with the same numerator

For the odd \(i\) above, the local expressions on the right of (1) before the common factor are
\[
 \Delta_{0j},\Delta_{ij}:\quad 1-\frac1h=\frac{h-1}{h},\qquad
 D_i:\quad 1+\frac1h-\frac4{h+1}
                           =\frac{(h-1)^2}{h(h+1)} .
\]
Use \(R=(e^2 n^2/r)(h-1)/h\), strictly positive for both signs of \(h\). Equations (1) for these three vectors give
\[
\begin{aligned}
 R&=1-\frac{h^2}{X}+\frac{(h-1)^2}{X-1}
       =\frac{(X-h)^2}{X(X-1)},\\
 R&=\frac{h^2}{A}-\frac1B+\frac{(h-1)^2}{C}
       =\frac{(hB-A)^2}{ABC},\\
 \frac{h-1}{h+1}R&=\frac{h^2}{A}+\frac1B-\frac{(h+1)^2}{A+B}
       =\frac{(hB-A)^2}{AB(A+B)}.
\end{aligned}
\tag{2}
\]
All denominators are nonzero by the degree statements and \(|h|\ge3\). In the middle line substitute \(C=B-A\). The numerator becomes
\[
 h^2 B(B-A)-A(B-A)+(h-1)^2 AB=h^2B^2-2hAB+A^2.
\]
In the last line expansion gives the identical polynomial. Division is valid since \(R>0\). Hence
\[
 \frac{C}{A+B}=\frac{h-1}{h+1},\qquad
                    A=\frac{C}{h-1},\qquad B=hA.
\tag{3}
\]
The first two equations of (2), before collection, cancel their last terms. Therefore
\[
       \frac{X-h^2}{X}=\frac{h^3-1}{hA}
                      =\frac{(h^3-1)(h-1)}{h(X-1)} .
\]
Clearing gives
\[
 0=hX(X-1)-h^3(X-1)-(h^3-1)(h-1)X
   =hX^2-(h^4+1)X+h^3=(X-h^3)(hX-1).
\]
Since \(X\) is integral and \(|h|>1\), we get \(X=h^3\), \(A=T\), \(B=hT\) in either configuration. The argument uses one odd residue and therefore still works at \(m=4\).

## 5. Exclusion of the reflection

In the second configuration let \(A_*=a_M(1)\). The involution values of \(a_M,b_M\) there are \(-h,-1\), so the same comparison of \(\Delta_{Mj}\) with \(\Delta_{0j}\) gives
\[
 \frac{h^2}{A_*}-\frac1{A_*+C}=1-\frac{h^2}{X}=\frac{h-1}{h}.
\tag{4}
\]
The quadratic after clearing denominators has leading coefficient \((h-1)/h\) and constant term \(-h^2 C\) when the right side is moved to the left in the cleared form \((h-1)A_*(A_*+C)/h-(h^2-1)A_*-h^2 C=0\). One root is \(A=T\), by (2). Their product is \(-h^3C/(h-1)=-h^3 T\), so the other is \(-h^3=-X\). That root gives \(b_M(1)=A_*+C=-1\), impossible for a signed nonprincipal irreducible of a nonabelian simple group.

But the reflected congruences in [the Gram calculation, (8)](w-gram.md#5-the-degree-congruences-and-involution-values) give \(A_*+X\equiv0\bmod m^2\). For the root \(T\),
\[
        A_*+X=(h+1)(h^2+1).
\]
Both factors are 2 modulo 4 since \(h\equiv1\bmod4\). The product has exact 2-part 4, whereas \(16\mid m^2\). This rules out the reflection. Only the sum of the two congruences is needed. Equivalently the regularized Fourier coefficients of the two rows \(a_M,b_0\) are opposite at all nonzero orbits in this configuration, and their two \(W_s\) entries cancel at every \(s\ne0\). The sum of [the Fourier congruences, (10)](w-fourier.md#2-integrality-after-the-change-on-the-axes) gives the same contradiction.

## 6. The order, arithmetic checks and scope

Inserting \(X=h^3\) into the first line of (2) gives
\[
 R=\frac{(h-1)(h+1)^2}{h T}.
\]
Its definition with \(n=h(h+1)\) gives \(r=e^2h^2 T\). Multiplication by \(|O|\gamma\, m q(q^2-1)\) proves the order assertion. Finally \((q-\delta)T=q^3-\delta\) and \(mk=q-\delta\), giving the criterion for a specified scalar index \(d\).

* For \(h=-3\), \(m=4\), the signed parameters are \(X=-27,C=-28,A=7,B=-21,A+B=-14,p(1)=6\). The local class size is 6 and \(R=16/21\). Thus \(r=63e^2\) and for \(|O|=\gamma=e=1\) the order is \(6048\).
* For \(h=5\), \(m=4\), they are \(X=125,C=124,A=31,B=155,A+B=186,p(1)=30\). Here \(n=30\), \(R=144/155\), \(r=775e^2\) and the analogous order is \(372000\).
* For \(h=-7\), \(m=8\), one has \(T=43\), \(r=2107e^2\) and \(X+T=-300\) of exact 2-part 4. The odd pair \(i=1,i'=5\) again produces a free orbit with one even entry.

The calculations are finite applications of the ordinary class average and induction identities of Volume I, Chapter 3, to the indicated local and global tables. The labels use residues modulo \(m\), the ordered pairs are counted in \(G^2\), and the rational identities follow by integer cross multiplication. The proof neither assumes a group order to select a degree nor searches for parameters of unbounded size. It uses the local table and two Gram alternatives as stated and requires no smaller simple wreathed identification after those inputs. To obtain the model order one must still control \(|O|,\gamma,e\) and the scalar divisor.
