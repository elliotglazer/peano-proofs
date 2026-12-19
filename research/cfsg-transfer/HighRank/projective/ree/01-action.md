# A doubly transitive action for the odd parameter in characteristic three

## 1. Inputs and conclusion

Assume [10](../10-hall.md) and [11](../11-order.md) with \(g=1\) and \(q=3^f\), \(f\ge3\) odd. Thus \(G\) is nonabelian simple, all involutions are conjugate with elementary abelian Sylow two-subgroups, and
\[
 C_G(t)=\langle t\rangle\times L,\quad L=\mathrm{PSL}_2(q),
 \qquad |G|=q^3(q-1)(q^3+1).
\]
Let \(X\) be the translations at infinity of the projective line in \(L\), \(V\) the square multipliers fixing infinity and zero, \(s\in L\) a projective involution interchanging these points and inverting \(V\). Write
\[
 n=(q-1)/2=|V|,\qquad T=V\times\langle t\rangle,\qquad h=q^2-q+1.
\]
We use the Hall property of \(V\) at all primes of \(n\) and
\(N_G(V_0)=T\langle s\rangle,\ C_G(V_0)=T\) for \(1<V_0\le V\), from 10 (1).

**Theorem R1.** There is a Sylow three-subgroup \(U\) such that \(B=N_G(U)=U\rtimes T\), with \(V\) acting freely on \(U^\#\). The action on \(G/B\) is doubly transitive of degree \(q^3+1\). In this action \(U\) is regular off its fixed point, \(T\) is the stabilizer of two points and \(s\) interchanges them. In particular different Sylow three-subgroups intersect trivially. Moreover
\[
 M=O_{2'}(C_G(X))=X\times Z,\quad Z=Z(U),\quad
 C_G(x)=M\langle t\rangle\quad(x\in X^\#).
\]
Here \(Z,U/M\) are elementary abelian of order \(q\), and \(T\) acts regularly on the nonidentity elements of each. Also \([U,M]=Z\).

The comparison is [Enguehard, *Caractérisation des groupes de Ree*, §4 (1)–(2), pp. 92–94](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=45). We obtain the key bound directly from a class coefficient and two ordinary character values. This avoids the determination of the characters from the torus of order \((q+1)/4\) at this stage.

## 2. A class coefficient at the split torus

Use the signed rows of 11 (1)–(6). By 11 (8) all of
\(W_0,W_1,W_2,Z_\alpha,Z'_\alpha\) have positive degrees, respectively
\(q^3,h,qh,q^3+1,q^3+1\), hence are ordinary irreducibles. Each \(W_i\) is rational. Indeed the two families of virtual characters in 11 (1) are each permuted by every cyclotomic substitution. The common positions within each family are fixed individually by the distinct degrees. The rows \(1_G,W_0,W_1,W_2\) each have value one on \(V^\#\), the last two with value \(-1\) on \(tV^\#\), the first two with value one there. The only other rows contributing at \(v\in V^\#\) are the two per inverse pair \(\alpha\), of values \(\alpha(v)+\overline{\alpha(v)}\) there and opposite to each other at \(tv\).

The value of \(W_0\) at any \(x\in X^\#\) is zero. Here is the ordinary argument justifying this use of the full three-part of the degree. In the regular representation the primitive central idempotent of \(W_0\) has coefficients integral at three by the factor \(q^3/|G|\). Reduce modulo a residue field at three as in [Part I, Chapter 3](../../../OddOrder/03-characters.tex). Restricted to \(\langle x\rangle\) the full regular space is free, so all blocks for \(x-1\) have length three. In the direct sum of the two images of this idempotent and its complement each summand must therefore have only length-three blocks. This also follows by adding the dimensions of their kernels and using that the kernel dimension in each is at least one third of its dimension. Choose cyclic free generators in each, lift vectors and project back using the respective idempotents. Their translates form a basis in characteristic zero since its determinant is nonzero on reduction. Thus the trace on the first summand is zero, giving \(q^3 W_0(x)=0\).

Because \(x\) is odd and outside the conjugates of \(T-\langle t\rangle\), the two differences 11 (1) and the section difference 11 (3) all vanish at \(x\). Consequently
\[
 Z_\alpha(x)=Z'_\alpha(x)=1,\qquad W_1(x)+W_2(x)=1.          \tag{1}
\]
The integral scalar of the class of \(x\) on \(Z_\alpha\) gives
\(|C_G(x)|\mid q^3(q-1)\). No prime of \(n\) can occur by the Hall and centralizer properties of \(V\). Thus
\[
                  |C_G(x)|=2\cdot 3^j,\qquad f\le j\le3f.    \tag{2}
\]

The nonzero translations in \(L\) are two square orbits interchanged by inversion. Hence \(W_2\) is constant on \(X^\#\), and averaging on \(X\) gives \(W_2(x)\equiv W_2(1)=0\bmod q\). Also \(W_2(tx)=0\) by [02 (6)](../02-columns.md) and 11 §3, since the projective line character minus one is zero on translations. In particular \(W_2(x)\) is even, by the two eigenspaces of \(t\). Put
\[
                         W_2(x)=q a,\qquad a\in 2\mathbb Z .
\]

Count ordered products in \(x^G (x^{-1})^G\) with prescribed value \(v\in V^\#\). The inverse pairs \(\alpha\) have sum of their orbit functions \(-1\) there. The ordinary class product formula and (1) give the integer
\[
 \frac{|G|}{|C_G(x)|^2}
 \left(1+\frac{(1-qa)^2}{h}+\frac{q^2a^2}{qh}-\frac2{q^3+1}\right)
 =
 \frac{q^4(q-1)\left(q^2+((q+1)a-1)^2\right)}{|C_G(x)|^2}.       \tag{3}
\]
If \(j\ge2f\), put \(l=3^{j-2f}\mid q\). Then (3) forces \(l\mid a-1\). On the other hand column orthogonality gives
\[
               (1-qa)^2+(qa)^2\le 2q^2 l .
\]
For \(l\ge3\) we would have \(|a|\ge l-1\), since \(a\) is even. The left side divided by \(2q^2\) would be at least
\((l-1)^2-(l-1)/q>l\). This already holds at \(l=3,\ q=27\). Therefore \(j\le2f\). The same column bound with \(l=1\) now gives \(a=0\).

## 3. The subgroup normalized by the square multipliers

Take any Sylow three-subgroup \(U_0\) containing \(X\). The subgroup \(C_G(X)\) contains \(t\) and has order dividing \(2q^2\) by §2. Its normal Sylow three-subgroup \(M\) contains \(X\) and \(Z(U_0)\). A nonidentity element of the latter cannot lie in \(X\), by the strict inequality \(q^2<|U_0|\) on the three-part of a translation centralizer. Thus \(|M|>q\). The group \(V\) acts freely on \(M^\#\) by 10 (1). The order of three modulo \(n\) is \(f\), since \(3^{f-1}-1<n\). Hence \(|M|=q^2\). For all \(x\in X^\#\),
\[
              C_G(x)=C_G(X)=M\langle t\rangle.
\]
We have \(X\le Z(M)\), \(C_M(t)=X\), the last equality inside \(C_G(t)\). We will deduce commutativity of the group from the full Sylow subgroup.

Put \(B=N_G(M)\). This group contains \(T\). An element of \(C_B(t)\) normalizes \(C_M(t)=X\), hence lies in \(X T\) by the projective action. Thus \(\langle t\rangle\) is Sylow in \(B\) by the normalizer condition, and \(B\) has a normal odd complement \(J\). For each prime dividing \(n\), a Sylow subgroup of \(V\) is Sylow in \(J\), and its normalizer in \(J\) equals \(V\) by 10 (1). The normal complement theorem at each such prime, then intersection, gives
\[
                        J=U\rtimes V,\qquad (|U|,n)=1 .
\]
Indeed the natural map to the product of the quotients is onto since they have pairwise coprime orders. Now \(M\le U\), and \(V\) acts freely on \(U^\#\). A prime-order subgroup of \(V\) acts fixed-point-freely on the solvable group \(U\), so \(U\) is nilpotent by [Part I, Chapter 2](../../../OddOrder/02-solvable.tex). Any other Sylow subgroup would centralize \(M\), contradicting \(C_G(x)=M\langle t\rangle\). Thus \(U\) is a three-group. In a Sylow three-subgroup of \(G\) through \(M\), the normalizer of \(M\) strictly contains \(M\). Hence \(|U|>q^2\), so the same divisibility by \(n\) forces \(|U|=q^3\). This gives \(B=U\rtimes T\).

Now \(Z(U)\le C_U(X)=M\), has trivial intersection with \(X\), and is \(V\)-invariant and nontrivial. Thus \(Z=Z(U)\) has order \(q\) and \(M=X\times Z\), which proves commutativity. Both \(Z\) and \(U/M\) have no proper nontrivial \(V\)-invariant subgroup, hence are elementary abelian. The identity \(C_U(t)=X\) follows by projection inside \(C_G(t)\), since its three-part is \(q\). Thus \(t\) inverts \(Z\) and \(U/M\), using coprime lifting on the quotient. On \(U/M\) the action of \(V\) remains free by the same lifting. Consequently the cyclic \(T\) acts regularly on both sets of nonzero vectors. Finally \(U\) centralizes \(M/Z\) since its nonzero fixed space is \(V\)-invariant. Thus \(1<[U,M]\le Z\) and equality follows by irreducibility. In fact
\[
            [x,U]=Z\qquad (x\in X^\#)
\]
by the translation centralizers, interpreting the left side also as the image of the homomorphism \(u\mapsto[x,u]\).

## 4. The action

Let \(\Theta\) be the permutation character on \(G/B\), of degree \(q^3+1\). Neither \(Z_\alpha\) nor \(Z'_\alpha\) occurs since the constant constituent already occurs. Both \(B\) and \(B^s\) contain \(T\), and they are different since \(s\) centralizes \(t\) and interchanges the two opposite translation groups in \(L\), while \(C_B(t)=XT\). Hence for \(v\in V^\#\)
\[
          4\le\Theta(v)+\Theta(tv)=2+2[\Theta,W_0].
\]
The equality uses exactly 11 (2). Degrees force \(\Theta=1+W_0\). Its norm is two, giving double transitivity. The two-point stabilizer has order \(q-1\), so it equals \(T\) at these points. The normal three-subgroup \(U\) of \(B\) therefore acts regularly on the remaining \(q^3\) points. The unique fixed point of each nonidentity element of \(U\) gives \(N_G(U)=B\) and the trivial intersections asserted in R1.

The character calculations only involve the group-sized arrays of Parts I and IV and the displayed integers. The exponent comparisons are bounded by \(3f\). The idempotent lift uses just reduction of a finite array and a nonzero determinant. No complete modular character table or lifting theorem for projective modules is required.
