# The supporting subgroup estimates

Assume the [elementary pair hypotheses](Exclusion.md) with \(q<p\), the character identities (9)–(16) of [Characters.md](Characters.md), and the order bounds (8) of [Reduction.md](Reduction.md). This proof adapts [the B1 supporting argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/support-characters.md). Two changes are useful. Section 3 avoids any theorem on divisibility of irreducible degrees. Section 5 uses equality in a projection bound to exclude the smaller complement without a separate estimate over the \(p\)-elements.

## 1. Data from one subgroup

Let \(H\) be a nontrivial nilpotent group of odd order \(h\) with a cyclic group \(E\) of odd order \(e>1\) acting freely on \(H^\#\). Use one index \(a\) per \(E\)-orbit of nonprincipal irreducible characters \(\gamma_a\) of \(H\), and write \(d_a=\gamma_a(1)\), \(a^*\) for the dual index, and \(A_H=|H/H'|\).

All orbits have length \(e\). For each \(b\in E^\#\), the \(h\) conjugates of \(b\) by \(H\) fill \(Hb\) in \(H\rtimes E\), so no member of \(Hb\) centralizes a nonidentity element of \(H\). Thus \(b\) fixes no nonidentity conjugacy class of \(H\). The traces of the class and character permutations agree by change of basis. This gives freeness. Also \(a^*\ne a\) by odd orbit length and the absence of nonprincipal self-duals. Hence
\[
      \#\{a:d_a=1\}=(A_H-1)/e,\qquad
      \sum_a d_a^2=(h-1)/e.
\]

The input from the subgroup consists of integral virtual characters \(\alpha_a\) of \(G\), all supported on \(\mathcal H\) disjoint from \(\mathcal F,\mathcal K,\mathcal W\), satisfying
\[
 \begin{gathered}
 [\alpha_a,1]=-d_a,\qquad \bar\alpha_a=\alpha_{a^*},\qquad
 [\alpha_a,\alpha_b]=[a=b]+e\,d_a d_b,\qquad
 |\mathcal H|/g=(h-1)/(eh).                                      \tag{17}
 \end{gathered}
\]
Here and in [Characters.md](Characters.md), \(g=|G|\), and inner products are integral on virtual characters. Two constructions provide this input.

1. If \(L=H\rtimes E\) is split Frobenius and \(H^\#\) has trivial intersections outside \(L\), use \(\alpha_a=\operatorname{Ind}_H^G(\gamma_a-d_a)\) with \(\mathcal H=(H^\#)^G\). Here \(d_a\) in a character difference multiplies the principal character. The returning conjugators on \(H^\#\) are those in \(L\). Restricting back to \(H\) gives the sum over \(E\), proving the inner products by adjunction. The translates are disjoint and have size \(h-1\).
2. If \(J=PU\) has trivial intersections outside \(S\), take \(H=J/F=D,\ E=B\), inflate \(\gamma_a\) to \(J\), and put \(\alpha_a=\operatorname{Ind}_J^G(\gamma_a-1)\). Here \(\mathcal H=(J\setminus F)^G\) and the inner products follow by summing over \(S/J\), since \(J\) is normal in \(S\). The density is \((|J|-|F|)/|S|\), as claimed. This support misses \(\mathcal F\) by trivial intersections and \(F\lhd S\), misses \(\mathcal W\) by orders, and misses \(\mathcal K\) when \(K=Q\) since \(q\nmid|J|\). Use the reciprocal construction with \(QV,K,D',A\) when \(F=P\).

In construction 1, disjointness from the three prescribed supports must be checked separately. We use that construction only after \(F=P,\ K=Q\), when \(p,q\nmid h\) suffices.

## 2. The shared integral character

By (17), \(\alpha_a-\alpha_{a^*}\) has squared norm 2. Thus
\[
                 \alpha_a-\alpha_{a^*}=\rho_a-\bar\rho_a          \tag{18}
\]
for a nonprincipal irreducible \(\rho_a\). Its pair lies outside the signed array by the minimum norm cost in [Characters.md, §2](Characters.md). Different unordered pairs of indices have disjoint pairs of constituents by (17).

Write \(x_i=\eta_{i0}\) and \(y_j=\eta_{0j}\). Because their values at nonzero indices are constant along each axis on \(\mathcal H\), the coefficients of \(\alpha_a\), for \(d=d_a\), at \(1,x_i,y_j,\eta_{ij}\) respectively, with \(i,j\ne0\), have the form
\[
                         -d,\quad a_0,\quad b_0,\quad a_0+b_0+d.
\]
The last coefficient follows by orthogonality to \(X_{ij}\). Since the pair (18) costs at least 1, the array satisfies
\[
 d^2+(q-1)a_0^2+(p-1)b_0^2+(q-1)(p-1)(a_0+b_0+d)^2\le ed^2.       \tag{19}
\]
Also \([\alpha_a,Y_j]=0\) since the supports are disjoint. The difference of the column sums of the coefficients at \(j\ne0\) and 0 is \(q(b_0+d)\). Thus the characters \(Z,Z'\) of (15)–(16) satisfy
\[
                   [\alpha_a,Z]=-b_0-d,\qquad
                   [\alpha_a,Z']=-a_0-d.                           \tag{20}
\]

We will establish in the cases specified below a common integral virtual character \(\Xi\) with
\[
 \alpha_a=\chi_a-d_a\Xi,\qquad
 [\Xi,\chi_a]=0,\quad [\Xi,1]=1,\quad \bar\Xi=\Xi,\quad\|\Xi\|^2=e.   \tag{21}
\]
Here \(\chi_a\) is a signed irreducible on the pair in (18), with \(\chi_{a^*}=\bar\chi_a\). They are mutually orthogonal.

**Linear rows when \(e=q\).** At \(d=1\), (19) forces \(b_0=0,\ a_0=-1\), since \(p>q\). The array costs \(q\), leaving precisely one signed unit on the pair of \(a\). Thus (21) holds on all linear rows with \(\Xi=C_0=\sum_i\eta_{i0}\), which is real by power changes.

**Linear rows when \(m_0=(A_H-1)/e>e+1\).** For distinct linear rows \(\alpha_a,\alpha_b\) from different pairs the difference has norm squared 2 and pairs to \(1,-1\) with the two respective differences in (18). It therefore has just one unit on each of these pairs and zero elsewhere. Dual rows already satisfy (18). For each linear pair the entries of all other linear rows on that pair agree. Outside the linear pairs all entries agree. Take those common entries as \(-\Xi\). Conjugation shows \(\bar\Xi=\Xi\), and each row differs from \(-\Xi\) by a signed unit \(\chi_a\) on its own pair, with dual units for dual rows. Since \([\Xi,1]=1\), expanding the norm gives
\[
                 1+m_0 t^2\le\|\Xi\|^2=e+2t,\qquad t=[\Xi,\chi_a]
\]
where the same integer \(t\) occurs for each row. For \(m_0>e+1\), only \(t=0\) is possible, proving (21) on the linear rows.

## 3. The cyclic subgroup and the nonlinear rows

**Lemma.** Let \(X\le H\) be cyclic of order \(x>1\), normalized by a subgroup \(B_0\le E\) of prime order \(\ell\). If \(A_H<(2e+1)^2\), then \(x=r\) is prime, \(H\) is an \(r\)-group and either \(H=X\) or \(A_H\ge x^2\). In particular when \(x>2e\), either \(H=X\) is cyclic of prime order, or
\[
                             A_H\ge(2e+1)^2.                        \tag{22}
\]
This uses the order of \(X\), the indicated normalization and the free action. No assertion on the image of \(X\) in a Frattini quotient is required.

**Proof.** Suppose \(A_H<(2e+1)^2\). Freeness on \(H^\#\) passes to invariant sections. Indeed for each \(b\ne1\), \(z\mapsto z^{-1}z^b\) is injective by cancellation and hence bijective on every invariant subgroup. If its value belongs to a smaller invariant subgroup then so does the unique preimage. Thus a nontrivial invariant section has order \(1\bmod 2e\), hence at least \(2e+1\). This makes \(H/H'\) elementary abelian irreducible for \(E\), since a proper nontrivial invariant subgroup would yield two sections violating the order assumption. It is nontrivial by nilpotence. As every nontrivial Sylow factor of a nilpotent group has nontrivial abelianization, \(H\) is an \(r\)-group for a single prime \(r\). Then \(X\) is an \(r\)-group, and the free action on its subgroup of order \(r\) gives \(\ell\mid r-1\).

Let \(b\) generate \(B_0\). On \(H/H'\) the \(\ell\)-th roots of unity split in \(\mathbb F_r\), and each eigenspace is invariant under \(E\), so \(b\) acts by one scalar \(\omega\) of order \(\ell\). On the lower central series \(J_1=H,\ J_{i+1}=[J_i,H]\), the factors \(J_i/J_{i+1}\) are elementary abelian and \(b\) acts by \(\omega^i\). Indeed commutation induces a biadditive map
\[
 (J_i/J_{i+1})\times(H/H')\longrightarrow J_{i+1}/J_{i+2}
\]
whose values generate the target. In the quotient modulo \(J_{i+2}\) the commutators in question are central, giving additivity in both entries and killing \(H'\) in the second. This proves the exponent and scalar assertions inductively. At \(i=\ell\) the scalar is 1, forcing \(J_\ell=J_{\ell+1}\) by freeness, then \(J_\ell=1\) by nilpotence.

Choose a generator \(z\) of \(X\) and write \(z^b=z^j\). Take the *deepest* \(J_i\) containing \(z\), with \(1\le i<\ell\). Thus \(j\equiv\omega^i\bmod r\). If \(z^r\ne1\), its deepest term is strictly deeper since the preceding factor is elementary abelian. But the same \(j\) acts on \(z^r\), contradicting the distinct scalars \(\omega,\ldots,\omega^{\ell-1}\). Therefore \(x=r\), even if \(X\subseteq H'\). A noncyclic \(H\) has \(A_H\ge r^2=x^2\). Here cyclic abelianization of an \(r\)-group implies cyclicity, since a lift of a generator cannot lie in a maximal subgroup, all such subgroups being normal of index \(r\). If \(H\) is cyclic, elementary abelianization gives \(H=X\). When \(x>2e\), the noncyclic case violates the assumed bound. \(\square\)

**Extension under (22).** We have \(m_0\ge4e+4\), so (21) holds for the linear rows. Suppose it holds at all smaller degrees than \(d=d_a>1\). Set \(L_d=\sum_{d_b<d}d_b^2\). Then
\[
                   L_d\ge (d^2-1)/e,\qquad L_d>2d .                \tag{23}
\]
To see the first inequality, take a quotient \(J\) of \(H\) of smallest order having an irreducible of degree at least \(d\). Its center is nontrivial. On the center that irreducible acts by scalar roots of unity, so its norm gives \(|J:Z(J)|\ge d^2\). All irreducibles of the smaller quotient \(J/Z(J)\) have degree below \(d\). Inflating and summing squares of nonprincipal degrees gives the claimed bound since the complete list of smaller degrees in \(H\) has \(e\) terms per orbit. The chosen quotient need not be invariant. For \(d\le2e\) use \(L_d\ge m_0\ge4e+4\). For \(d\ge2e+1\) use \(d^2-1>2ed\). This includes \(d=2e\) without a separate degree-divisibility argument.

Put \(\Delta=ed+[\alpha_a,\Xi]\). By (17) and the previous rows,
\[
 \|\alpha_a+d\Xi\|^2=1+2d\Delta,\qquad
 [\alpha_a+d\Xi,\chi_b]=d_b\Delta\quad(d_b<d).
\]
Since \(\Xi\) is real, the antisymmetric difference on the pair of \(a\) still costs at least 1. Hence \(2d\Delta\ge L_d\Delta^2\) and (23) forces the integer \(\Delta=0\). The resulting norm 1 leaves exactly the required signed unit on that pair, orthogonal to \(\Xi\). Duality gives the dual unit. This proves (21) at every degree.

## 4. Two consequences

When (21) holds, write \(a_0,b_0\) for the common two axis coefficients of the linear rows. The coefficients at degree \(d_a\) are \(d_a\) times these since the \(\chi_a\) lie off the array. By (20),
\[
                   [Z,\chi_a]=d_a([Z,\Xi]-b_0-1).
\]
The integer \([Z,\Xi]\) is even. Both characters are real and \([Z,1]=0\), so the nonprincipal irreducibles contribute in dual pairs. Consequently (16) and its reciprocal give
\[
 \begin{array}{ll}
 b_0\text{ even} &\Longrightarrow (h-1)/e\le\|Z_{\rm out}\|^2\le(u-1)/q,\\
 a_0\text{ even} &\Longrightarrow (h-1)/e\le\|Z'_{\rm out}\|^2\le(v-1)/p .
 \end{array}                                                       \tag{24}
\]
The first implication uses \(|[Z,\chi_a]|\ge d_a\) for each \(a\), the second its reciprocal.

For a subset \(\mathcal D\subseteq G\) put \(\|X\|_{\mathcal D}^2=g^{-1}\sum_{z\in\mathcal D}L(X(z))\). The character \(\sum d_a\alpha_a\) is supported on \(\mathcal H\), has norm squared \(h(h-1)/e\) by (17) and inner product \(-(h-1)\) with \(\Xi\) by (21). Expanding the squared norm after adding \(e/h\) times this character to \(\Xi\) gives
\[
                        \|\Xi\|_{G\setminus\mathcal H}^2\le e/h.    \tag{25}
\]
This projection uses only the rational trace form. The respective densities of \(\mathcal F,\mathcal K,\mathcal W\) are less than \(1/(qu)\), less than \(1/(pv)\), and exactly \((p-1)(q-1)/(pq)\), by trivial intersections.

## 5. Exclusion at \(e=q\) by equality in (24)

**Claim S.** Suppose (17) holds with \(e=q,\ h\ge u\), and either \(H\) is abelian or it contains a cyclic subgroup of order \(u\) normalized by \(B\le E\) of order \(q\). This is impossible.

**Proof.** For an abelian \(H\) all rows are linear, and the first construction of §2 gives (21) with \(\Xi=C_0\). Otherwise \(u>2q\) from (8) applies in §3, giving (22), so the same conclusion follows by extension. This is the only use of the cyclic subgroup in this claim.

Here \(b_0=0\). The first line of (24) and \(h\ge u\) force \(h=u\) and equality throughout. Since \(p\ge5\), (16) now gives zero array coefficients of \(Z\). Thus \([Z,\Xi]=0\), \([Z,\chi_a]=-d_a\), and those coefficients exhaust the norm. We obtain
\[
                         Z=-\sum_a d_a\chi_a .
\]
Off \(\mathcal H\), (21) then gives \(Z=-k C_0\) with \(k=(u-1)/q\). Off **all four supports** we also have \(Z=1-y\) by (15) and \(C_0=1+(q-1)x\) for integers \(x,y\). Hence \(C_0\ne0\) and
\[
                      |y|\ge k-1\ge (p+3)/2.                       \tag{26}
\]
The density outside the four supports exceeds
\[
         \frac{q-1}{pq}-\frac1{qu}-\frac1{pv}
             =\frac{q-1-p/u-q/v}{pq}>\frac1{3p}.
\]
Indeed \(u\ge p+1\) and \(v>q(p+1)\) give \(p/u+q/v<1\), and \(q-2\ge q/3\). The squared norm of any single \(y_j=\eta_{0j}\), \(j\ne0\), is therefore greater than \((p+3)^2/(12p)>1\), since \(p>3\). This contradicts its signed irreducibility. \(\square\)

This uses only the lower bound on \(k-1\) in (8), including the cases \((5,3),(7,3)\) and the split case starting at \(p=11\). There is no separate estimate on the values on \(\mathcal F\). The equality assertion in (16) is used only with \(p\ge5\).

## 6. Exclusion on the opposite side

**Claim T.** Suppose (17) holds and \(H\) contains a cyclic subgroup of order \(v\) normalized by a subgroup of order \(p\) in \(E\). Neither of the following can hold.
\[
          e=p,\quad h\ge v,\qquad\text{or}\qquad
          e=pq,\quad h\ge(2p+1)v.
\]

**Proof.** In both cases \(h>4e^2\) and \(v>2e\) by (8). The lemma in §3 gives (22) or \(H\) cyclic of prime order. In the latter case \((A_H-1)/e\ge4e\) and there are only linear rows. Thus (21) holds in both cases.

When \(e=p\), the first line of (24) forces \(b_0\) odd by \(qv>pu\). At \(d=1\), (19) now gives \(a_0=0,\ b_0=-1\), with the array exhausting the norm of \(\Xi\). Thus \(\Xi=R_0\). Outside \(\mathcal F\cup\mathcal W\) its value is \(1+(p-1)y\ne0\) for integral \(y\). Outside these two sets and \(\mathcal H\) the density exceeds \((p-1)/(pq)-1/(qu)>1/(2q)\) since \(u>p\ge5\). This contradicts (25) since \(p/h\le p/v<1/(2q)\).

When \(e=pq\), both lines of (24) force odd coefficients \(a_0,b_0\) by \(h\ge(2p+1)v\) and \(qv>pu\). Every array coefficient of a linear row is then odd. Inequality (19) forces them all to be units and the whole of \(\Xi\) to lie on the array. Outside \(\mathcal F\cup\mathcal K\cup\mathcal W\) the three nonprincipal blocks of the array have constant integer values \(x,y,x+y-1\), by (9) and (14). Each block has even size and constant sign in \(\Xi\), so \(\Xi\) takes odd integer values there. The density outside all four supports exceeds
\[
                1/p+1/q-2/(pq)-1/(qu)-1/(pv)>1/(2q).
\]
Use \(1/p>2/(pq)\) and \(u,v>5\). But \(pq/h<1/(2q)\) by (8), again contradicting (25). \(\square\)

## 7. Crossing two supports

**Claim C.** Two disjoint supports carrying families (17) with \(e=pq\) cannot both have \(A_H>e^2\).

**Proof.** Use just the linear rows of the two families, denoted by \(\alpha_a,\beta_b\). Each has more than \(e-1\) linear indices, since \(e\mid A_H-1\). Their assigned pairs (18) are disjoint between families by orthogonality of the differences. Fix a first row \(\alpha_a\). Its two coefficients on each assigned pair of the second family are equal by disjoint support and (18). If all were nonzero, the cost would exceed \(e-1\), since each pair accounts for two linear indices. Its own pair and the principal coefficient already cost 2 in norm squared \(e+1\). Thus there is a row \(\beta_b\) on whose pair both coefficients vanish.

Applying the same argument to \(\beta_b\) gives a row \(\alpha_{a'}\) on whose pair the coefficients of \(\beta_b\) vanish. The coefficients of \(\alpha_{a'}\) on the pair of \(b\) still vanish, since differences of linear rows are supported on their own pairs by §2. Thus in \([\alpha_{a'},\beta_b]\) the principal contribution is 1, both assigned pairs contribute zero, and all other entries contribute in equal dual pairs by (18). This odd integer cannot be zero, contradicting disjoint support. \(\square\)

## 8. Arithmetic checks

The subgroup and quotient searches take place inside the given \(G\) or \(H\). The lower central series stabilizes in at most \(h\) strict decreases. The choice of quotient in (23) examines at most \(2^h\) normal subgroup masks and compares entries of their finite character lists. Induction through degrees \(1,\ldots,h\) stores the signed irreducible indices already assigned, the common character, the current bounded degree and the finite verification of (17)–(23) on the completed part. Its assertion of existence is existential with a computation trace. The finite restrictions, sums, scalar powers and comparisons are within the arithmetic operations of [the ordinary foundations](../ordinary-characters/foundations.md). In particular there is no induction on a hypothesis quantifying over arbitrary isometries. For the source comparison see [the overview](README.md).
