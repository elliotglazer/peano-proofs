# The centralizer of a real element outside the abelian layer

Use [R1](01-action.md) throughout, and put
\[
 q_0=3^{(f-1)/2},\quad q=3q_0^2,\quad
 A=q-3q_0+1,\quad D=q+3q_0+1,\quad AD=h=q^2-q+1 .
\]
The following argument uses only the involution values from the incoming character results and the two-dimensional congruence of §2. The comparison is [Enguehard, §4 (3), pp. 94–97](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=47). The centralizer calculation will not require character values on the torus of order \((q+1)/4\).

**Theorem R2.** For all \(y\in U-M\),
\[
                   C_G(y)=Z\langle y\rangle,\qquad |C_G(y)|=3q .
\]
Also \(U'=\Phi(U)=M,\ [U,U']=Z\). The exact orders of the elements outside \(M\) will follow from the group law.

## 1. Exhausting the involution column

We record all ordinary positions with nonzero value at \(t\). Throughout a signed degree and its corresponding values use the same sign.

* The principal eight positions of [02 (6)](../02-columns.md) are the four \(1_G,W_0,W_1,W_2\) with values \(1,q,-1,-q\) respectively at \(t\), and four positions in two pairs indexed by \(2,3\). Each of the latter pairs consists of two signed rows \(J_i^+,J_i^-\), both taking value \(n\) there, with signed degrees
\[
 \beta_+=n(-q+(q+1)q_0)=nq_0 A,\qquad
 \beta_-=n(-q-(q+1)q_0)=-nq_0 D .
\]
These statements are [11](../11-order.md) §§3–4 with the first four signs adjusted back to ordinary positive degrees.
* The \((q-3)/2\) positions \(Z_\alpha,Z'_\alpha\) of 11 (4) have degrees \(q^3+1\) and values \(q+1,-(q+1)\).
* For the cyclic torus \(W\) of order \(d=(q+1)/4\), the nontrivial dual labels occur in triples of inverse pairs under the action of \(\mu\) in [10 §1](../10-hall.md). Indeed this element of order three acts freely on \(W^\#\), hence also on the nontrivial characters by duality, and cannot act as inversion on a nontrivial pair. Apply [05 §§2–5](../05-moving.md) separately to each triple, with trivial field group. Although §1 there chooses a faithful character to guarantee distinct translates, §§2–5 use only the distinctness and the indicated orbit under \(\mu\) when \(g=1\). The local induction and norm need just a nontrivial odd label, its two sign extensions, and distinct inverse pairs. The projection comparison uses the whole triple. Thus this application also covers every imprimitive label.

Each such triple gives four ordinary rows of degree \((q-1)h\) with involution values
\[
                       (q-1)(3,-1,-1,-1).                       \tag{1}
\]
These four rows have equal values at **every** odd element. Indeed the three induced differences of 05 §3 vanish there, and the null space of the matrix 05 (3) consists of constant vectors. Two different triples give disjoint positions. Otherwise the nonzero section restriction of a common row would belong to two orthogonal spans in 05 §4. Those spans are orthogonal because each cut row is half the sum of its two sign extensions, and the corresponding full rows have distinct inverse pairs. The displayed degrees or the absolute involution values distinguish these positions from the earlier ones.

There are \((d-1)/6=(q-3)/24\) triples. Even at \(q=27\) this construction gives the one required triple. The squared involution values sum to
\[
  2(1+q^2+2n^2)+\frac{q-3}2(q+1)^2+
             \frac{q-3}{24}\,12(q-1)^2=q(q^2-1)=|C_G(t)|.
\]
Thus there are no omitted positions in the involution column. In a class coefficient with two odd inputs and prescribed product \(t\), each quadruple (1) contributes zero.

## 2. Congruence at the center

Take \(z\in Z^\#\). All such elements are conjugate, and \(C_G(z)=U\) by R1, since a centralizer preserves the unique fixed point of \(z\) and \(T\) acts freely there on \(Z^\#\). For every signed ordinary irreducible \(\chi\) we have
\[
                   \chi(z)\in\mathbb Z,\qquad
                   \chi(z)\equiv\chi(1)\pmod{q^2}.               \tag{2}
\]
The first assertion follows by conjugacy of powers. For the second, every \(x\in X^\#\) has \(xZ\) as its \(U\)-class by R1. Thus, using signed fixed dimensions \(m_M,m_X\),
\[
 q^2 m_M=\chi(1)+(q-1)\chi(z)+q\big(qm_X-\chi(1)\big).
\]
Cancel \(q-1\) modulo \(q^2\). The ordinary column bound \(\chi(z)^2\le q^3\) follows after taking rational traces of the nonnegative squared norms of the other entries, as in Part I. Since \(2q^{3/2}<q^2\) there is at most one allowed value. We obtain
\[
  W_1(z)=1-q,\qquad
  J_i^+(z)=(q-q_0)/2,\qquad J_i^-(z)=(q+q_0)/2.                  \tag{3}
\]
For instance \(\beta_+=(q_0-1)q^2/2+(q-q_0)/2\). In particular the \(Z\)-fixed space for \(W_1\) has dimension
\[
                         \frac{h+(q-1)(1-q)}q=1 .
\]

Every \(y\in U-M\) has \([y,X]=Z\), since the map \(x\mapsto[y,x]\) into the central \(Z\) has trivial kernel by R1. The coset \(yZ\) consists of conjugates of \(y\), so \(W_1(y)\) is the trace on this one-dimensional fixed space by averaging. It is one, since it is rational and of odd order. Also \(W_0(y)=0\) by the permutation action. As in R1 (1), the torus differences and the involution section differences vanish on \(U^\#\), so
\[
 Z_\alpha(y)=Z'_\alpha(y)=1,\qquad W_2(y)=0,\qquad
 J_i^+(y)+J_i^-(y)=1-W_1(y)=0 .                                 \tag{4}
\]
Likewise \(Z_\alpha(z)=Z'_\alpha(z)\).

## 3. A free action on factorizations

Choose \(y\in U-M\) inverted by \(t\). Such an element is \(u^{-1}u^t\) for any \(u\) outside \(M\), since \(t\) inverts \(U/M\). For every element \(y\) outside \(M\) we have \(C_G(y)=C_U(y)\), by the unique fixed point and the free action on \((U/M)^\#\). Write
\[
                    |C_G(y)|=q l,\qquad  l\ge3 ,
\]
using the subgroup \(Z\langle y\rangle\) and the elementary quotient \(U/M\). Ordinary duality interchanges the two index pairs \(2,3\) and matches equal degrees. Indeed inversion is a nonsquare substitution on the translation characters in 02 §§1–2, since the characteristic is three, \(f\) is odd, and \(-1\) is nonsquare. Thus for this real \(y\) we can write
\[
                   J_2^+(y)=J_3^+(y)=\eta,\qquad
                   J_2^-(y)=J_3^-(y)=-\eta .
\]

Consider ordered products \(y'z'=t\) with \(y'\in y^G,\ z'\in z^G\). Their stabilizers in \(C_G(t)\) are trivial. In fact a nontrivial stabilizer, lying in a three-group, would supply an element of order three in \(C_G(t)\) centralizing \(y'\). Such an element is conjugate in \(L\) to a translation. Its centralizer has all three-elements in a conjugate of \(M\) by R1. An element of \(U-M\) cannot be conjugate into \(M\), since any returning conjugation lies in \(N_G(U)=B\) and preserves \(M\). This proves freeness.

Consequently the number of pairs divided by \(|C_G(t)|\) is a nonnegative integer. In the class coefficient the rows (1) cancel, as do \(Z_\alpha,Z'_\alpha\) by their opposite involution values. Using (3)–(4) gives
\[
\begin{aligned}
 &\frac{|G|}{q l\,q^3\,q(q^2-1)}
 \left(1+\frac{q-1}{h}+
  2n\eta\left(\frac{q-q_0}{2\beta_+}
                    -\frac{q+q_0}{2\beta_-}\right)\right)\\
 &\hspace{34mm}=\frac{1+2\eta/q_0}{l}\in\mathbb Z_{\ge0}.        \tag{5}
\end{aligned}
\]
Indeed \((q-q_0)D+(q+q_0)A=2q^2\). It follows first that \(\eta\) is rational and hence integral. As \(q_0\) is odd, write \(\eta=cq_0\) with \(c\) integral, and then \(l\mid 1+2c\) and \(c\ge0\). The principal row and the four displayed \(J\)-values imply \(4\eta^2<ql\) by column orthogonality. Thus
\[
                         4c^2<3l\le3(1+2c).
\]
The only possibilities are \(0,1\), and \(0\) contradicts \(l\ge3\). Therefore \(c=1,\ l=3\).

## 4. All elements outside the abelian layer

In \(U/Z\) the subgroup \(M/Z\) is central with elementary abelian quotient. Thus the kernel of commutation modulo \(Z\) with any element \(y\) outside \(M\) depends only on \(yM\). For the kernel \(K_y\le U\) the map \(u\mapsto[y,u]\) from \(K_y\) onto \(Z\) is a homomorphism, surjective by \([y,X]=Z\), with kernel \(C_U(y)\). Hence \(|C_U(y)|\) also depends only on \(yM\). The cyclic \(T\) is transitive on these nonzero cosets. This proves the centralizer formula for every \(y\in U-M\).

The conjugacy orbit of such a \(y\) in \(U\) has size \(q^2/3>q\). Thus \(U'\) is larger than \(Z=[U,M]\), and equals \(M\) by irreducibility on \(M/Z\). The quotient \(U/M\) is elementary abelian, giving \(\Phi(U)=M\). This finishes R2 without assuming any orders in \(U-M\) beyond membership in a three-group.
