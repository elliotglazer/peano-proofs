# From a subgroup on nine letters to a field identity

Use [R3](03-law.md), including the convention of left actions. We prove a necessary condition on its Frobenius power \(\sigma\). The comparison for the subgroup and the field identity is [Enguehard, §§5–6, pp. 100–109](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=53). The calculation here needs the reality of elements of order seven only, and uses just the **last** coordinate of a specific point permutation.

Let \(e\) be the even exponent modulo \(q-1\) satisfying
\[
                       e(\sigma+1)\equiv2\pmod{q-1}.
\]
Indeed \((\sigma+1,q-1)=2\) by R3, and \(n=(q-1)/2\) is odd, giving exactly one even choice. It has gcd two with \(q-1\). We use its least positive representative, with \(0^e=0\).

**Theorem R4.** Whenever \(y,z\in K\) and \(u\) satisfy
\[
                y^{\sigma+2}-z^{\sigma+2}=1,\qquad
                u=z^{\sigma+1}-y^{\sigma+1},
\]
then
\[
       z(u-1)^e+(y-z-1)u^e-y(u+1)^e+(u^2-1)^e=0 .               \tag{T}
\]

## 1. Inversion at seven

Every element of order seven is inverted by an involution. If seven divides \(q+1\), this follows from the torus of order \((q+1)/4\) in [10](../10-hall.md), with its Hall property. Otherwise, since three has order six modulo seven and \(f\) is odd, seven divides \(h=AD\) in the notation of R2. The two factors \(A,D\) are coprime since their difference is \(6q_0\) and both are prime to six.

Let \(c\) have order seven in the second case. Every ordinary character with degree divisible by the seven-part of \(|G|\) vanishes at \(c\), by the idempotent reduction of R1 §2 with seven in place of three. This removes \(W_1,W_2,Z_\alpha,Z'_\alpha\), all quadruples R2 (1), and the two principal positions of signed degree \(\beta_+\) if \(7\mid A\) or \(\beta_-\) if \(7\mid D\). By the vanishing of the section differences [02 (6)](../02-columns.md) at odd elements, each complementary signed position \(J_i^\mp\) has value one there and \(W_0(c)=-1\). R2 §1 exhausts the involution column. Consequently the ordered involution factorizations of \(c\) number, for \(7\mid A\),
\[
 \frac{[G:C_G(t)]^2}{|G|}
 \left(1-\frac1q+\frac{2n^2}{\beta_-}\right)
 =\frac h{q+1}\left(1-\frac{3q_0}D\right)=A.
\]
For \(7\mid D\) the same formula with \(\beta_+\) gives \(D\). In particular there is an inverter of order two. Also \(C_G(c)\) has order prime to three in all cases. An order-three element lies in a unique Sylow three-subgroup by R1, and its centralizer lies in the normalizer of that subgroup of order \(q^3(q-1)\), prime to seven.

## 2. Choosing the small subgroup and the coordinates

Choose a Sylow two-subgroup \(P\), an involution \(t\in P\) and an element \(Y\) of order three in \(N_{L}(P\cap L)\), where \(L=C_G(t)'\). The latter normalizer has order twelve. By [01 (4)](../01-eight.md) the induced normalizer on \(P\) has order 21, and its kernel is \(P\) for \(g=1\). There exists an order-seven subgroup \(J\) of \(N_G(P)\) normalized by \(Y\). Indeed the number of Sylow sevens divides eight and is one modulo seven, thus one or eight, prime to three. On \(P^\#\), \(J\) acts regularly, and \(Y\) acts nontrivially on \(J\) since a permutation centralizing a regular seven-cycle is a power of it.

There exists an involution \(v\in N_G(J)\) inverting \(J\) and commuting with \(Y\). In fact the coset of inverters is \(Y\)-stable and of size prime to three by §1. A fixed element there has a power of order two still inverting \(J\), since the Sylow two-subgroups have exponent two. We take \(X\) to be the translation group containing \(Y\), which amounts to choosing the first point in the projective action of \(L\). By R1, \(C_G(Y)=M\langle t\rangle\), and \(v\ne t\) because \(t\) does not normalize \(J\). Thus \(vt\) has order three and \(vtv=tvt\). Choose \(s\in (P\cap L)^\#\), and take the opposite point in the projective line to be the image under \(s\) of the first point. This chooses the split torus \(V\) of R1. Conjugation on \(P\cap L\) by \(Y\) cycles the three nonzero letters, so \((sY)^3=1\). The choices of the projective points and root groups are transported in R1–R3 by conjugacy. By replacing \(Y\) by its inverse if necessary and scaling (1) of R3 by a member of \(T\), we take \(Y=(0,1,0)\). This is possible since the \((\sigma+1)\)-powers are exactly the squares and \(-1\) is a nonsquare.

Put \(A_0=PJ\). Then \(P\cap vPv=1\), since an intersection is \(J\)-invariant and equality would put \(v\) in \(N_{N_G(P)}(J)\), a group of odd order by \(C_P(J)=1\). Thus \(A_0\cap vA_0v=J\). Every \(vpv\) for \(p\in P^\#\) belongs to \(A_0vA_0\) by regularity of \(J\) and \(vtv=tvt\). Therefore
\[
                  G_0=A_0\cup A_0vA_0
\]
is a group of order \(56\cdot9\). Its action on the nine cosets has point stabilizer \(A_0\) with elementary abelian regular translations \(P\) on the other eight points. Identify these points with the additive field of eight elements using \(J\), taking the point interchanged with infinity by \(v\) as zero. The two-point stabilizer \(J\) acts as the nonzero scalars. The element \(v\) acts as \(x\mapsto b/x\) on nonzero elements for a fixed nonzero \(b\), because it inverts \(J\). This proves directly that \(G_0=\mathrm{PGL}_2(8)\) in this faithful action, by the order comparison. The element \(Y\) normalizes \(G_0\) and fixes infinity and zero in the induced coset action, normalizing \(J\) and \(P\). It is a scalar times a field power, since an additive map normalizing all multipliers, after division by its value at one, preserves products. Scale so that \(t\) acts as addition of one. The scalar of \(Y\) is now one and its field power is two or four. The action extends faithfully to \(G_0\langle Y\rangle\), since \(Y\) is outside the linear fractional group.

Use \(K_8=\mathbf F_2[c]\) with \(c^3=c+1\). In these coordinates \(s\) acts by addition of a nonzero trace-zero element, as its three \(Y\)-translates sum to zero. By a field power take this element to be \(c\). Let
\[
                    \eta:x\longmapsto\frac{(1+c)x+1}{x+c}.
\]
In the point order \(0,1,c,c+1,c^2,c^2+1,c^2+c,c^2+c+1,\infty\), starting with label zero, its image list is \((5,7,8,4,1,2,0,6,3)\). Thus \(\eta\) has order nine, \(t\eta t=\eta^{-1}\), and \(Y\eta Y^{-1}=\eta^{-2}\) for the squaring action of \(Y\), or \(\eta^4\) for the fourth power. These are just nine-letter products.

The subgroup \(\langle\eta,Y\rangle\) has order 27, so it lies in the unique Sylow three-subgroup \(U\) through \(Y\) by R1. From (1) of R3, the inverse of \((x,y,z)\) is \((-x+zy,-y,-z)\). Hence \(\eta=(b,0,a)\) with \(a\ne0\) since it is inverted by \(t\) and has order nine. Conjugation by \(Y\) subtracts \(a\) in its first coordinate, and the cube adds \(a^{\sigma+2}\). The fourth-power action would force \(a^{\sigma+1}=-1\), impossible. The squaring action therefore holds, \(a^{\sigma+1}=1\), and \(a=\pm1\). Conjugating the identification by \(t\) if necessary preserves \(s,Y\) and permits
\[
                       \eta=(b,0,1),\qquad \eta^3=(1,0,0).
\]

Here are four more products used below or for the final uniqueness argument. They can be checked by composition of the preceding nine-letter lists for \(\eta,t,s,Y\), with ordinary left actions.
\[
\begin{array}{c|c|c}
 p & sps & \text{image list of both sides}\\ \hline
 \eta^3Y& \eta^2 s t\eta^3Y &(4,1,8,2,6,5,0,7,3)\\
 \eta^3 & \eta^8Y^2 s\eta^2Y &(6,5,8,2,0,7,4,1,3)\\
 \eta^5Y& \eta^5Y s t\eta &(7,3,6,0,5,2,1,8,4)\\
 \eta^7Y& \eta^2Y s\eta^6 &(8,4,5,1,2,0,3,6,7)
\end{array}                                                        \tag{1}
\]
Only the first product is needed for (T).

## 3. The third coordinate

Use \({}^{r}a=[r]a[r]^{-1}\), writing scalars on the left. On the points \(U\cup\{\infty\}\), let \(s\) exchange infinity and zero, and induce \(\omega\) on \(U^\#\), with \(U\) acting by left translations. By double transitivity, regularity and the two-point stabilizer there is a unique decomposition
\[
                  s a s=\omega(a)s\,p(a)\pi(a)
             \qquad(a\in U^\#,\ p(a)\in T,\ \pi(a)\in U).
\]
Inverting gives \(\pi(a)=\omega(a^{-1})^{-1}\), since \(s\) inverts \(T\). Conjugating the input by \([r]\) conjugates both outer \(U\) terms by \([r]^{-1}\) and multiplies \(p(a)\) by \([r]^2\). For \(Y(c)=(0,c,0)\) with \(c\ne0\), the equality \(sYs=Y^{-1}sY^{-1}\) and its inverse therefore give
\[
       sY(c)s=Y(-1/c)s[c^e]Y(-1/c).
\]

Write \(m(x)=(1,x,0)\), \(f(x)=\omega(m(x))\), \(g(x)=\pi(m(x))\), and \(\Gamma(x)\) for the third coordinate of \(f(x)\). By (1),
\[
              f(1)=\eta^2,\quad p(m(1))=t,\quad g(1)=m(1).
\]
Also \(m(-x)={}^{-1}(m(x)^{-1})\), so \(g(x)={}^{-1}(f(-x)^{-1})\) and its third coordinate is \(\Gamma(-x)\). Here a superscript \({}^{-1}\) on the **left** denotes conjugation by \([-1]=t\).

For \(x\ne1\) put \(d=x-1,\ \zeta(x)=1-d^{-1}=(x+1)/(x-1)\). The product \(s m(1)s\,s Y(d)s\) gives
\[
\begin{aligned}
 s m(x) s &=\eta^2 t\, s m(\zeta(x))s\,[d^e]Y(-1/d),\\
 f(x)&=\eta^2\,{}^{-1} f(\zeta(x)),\\
 g(x)&={}^{d^{-e}}g(\zeta(x))\,Y(-1/d).
\end{aligned}                                                        \tag{2}
\]
Consequently \(\Gamma(x)+\Gamma(\zeta(x))=-1\), and \((x-1)^e\Gamma(-x)=\Gamma(-\zeta(x))\). When \(x\ne0,\pm1\) use \(-\zeta(x)=\zeta(1/x)\) and repeat with \(-1/x\) to obtain the two equations
\[
 (x-1)^e\Gamma(-x)=-1-\Gamma(1/x),\qquad
 (1+1/x)^e\Gamma(1/x)=-1-\Gamma(-x).
\]
Solving gives
\[
                 \Gamma(x)=
       \frac{x^e-(x-1)^e}{(x^2-1)^e-x^e} .                         \tag{3}
\]
The denominator cannot vanish: otherwise \(x^2-1=\pm x\), which has nonsquare discriminant \(-1\) in characteristic three. Formula (3) also holds at \(1,0,-1\), with values \(-1,-1,0\) respectively by (1), \(g(1)=m(1)\), and the cube formula.

## 4. A second product

Inverting the first relation of (1) and conjugating by \(t\) gives \(s m(-1)s=m(-1)s t\eta^2\). Multiply the decompositions for \(m(1)\) and \({}^{r}m(-1)\) to get
\[
  s\big(m(1)\,{}^r m(-1)\big)s
        =\eta^2 t[r]\,s\big({}^r m(1)m(-1)\big)s\,t\eta^2[r].
\]
For the parameters in R4 with \(yz\ne0\), let \(r=-z/y\). Applying \({}^{y}\) to the two parenthesized products gives \(m(-u)\) and \(m(u)\), respectively, by their coordinates. Compare the images of infinity. Using covariance of \(\omega\) yields
\[
                          {}^y f(-u)=\eta^2\,{}^z f(u).              \tag{4}
\]
The third coordinate is \(y\Gamma(-u)=-1+z\Gamma(u)\), giving (T) on substitution of (3). If \(z=0\) or \(y=0\), the only pairs are \((y,z)=(1,0),(0,-1)\) by the permutation property of the \((\sigma+2)\)-power. Both satisfy (T) directly. This proves R4, including the three possible prime-field values of \(u\).
