# Wreathed Sylow subgroups. Fixed spaces of the odd core

Assume the [degree theorem](wc-degrees.md) and [the even-column theorem](wc-even.md). In this note impose \(\Gamma=1\). There is **no hypothesis** that the inverse image of \({\rm SL}_2(q)\) centralizes the odd core modulo that core. We use \(p\) for the signed row of degree \(h(h+1)>0\), which is an ordinary irreducible in both signs.

For \(i\in E^\#\) write \(H_i=C_G(i),\ O_i=O_{2'}(H_i),\ A_i=C_{O_i}(E)\), with \(E=\langle z,y\rangle=\Omega_1(B)\) and \(B=C_m^2\) the Sylow base. In this note the \(A_i\) for involution subscripts denote subgroups. The \(A_j\) for **residue** subscripts are the determinant characters of the local plane group \(Y=H_z/O_z\). Put \(H=H_z,\ O=O_z\), and
\[
 K=O_{2'}(C_G(E)),\qquad
 a=[A_z:A_z\cap A_y],\qquad k_0=k/a,\qquad b=k-k_0 .
\]
Thus \(a\) measures an image, which need not be the order of \(A_z\).

**Theorem.** We have \(a\mid k\). Write \(p^O\) for the character on \(Y\) of the fixed space of \(O\) on the representation affording \(p\). There is a nonnegative integer \(J\) such that
\[
\begin{aligned}
 p^O(1)&=(h+1)(1+(h-1)/a)+m^2 J,\\
 p(1)-p^O(1)&=(q^2-1)(1-1/a)-m^2 J,\\
 J&\le\begin{cases}kb&\delta=1,\\(k-2)b&\delta=-1.\end{cases}
\end{aligned}
\tag{1}
\]
In particular \(a=1\) implies \(O=1\) by faithfulness, even when \(k>1\). If \(A_z\le A_y\) for one pair, this conclusion holds. This includes the case \(k=1\) of [the Sylow averaging test](wo-small.md).

## 1. The relevant subgroup of the diagonal torus

The argument of [the two-layer note, section 1](ws-cover.md#1-recovering-a-full-base-from-two-layers) gives
\[
 C_G(E)=K\rtimes B,\quad C_G(E)/A_i=U_i,\quad
 K/A_i=(U_i)_{\rm odd}\cong C_k,\quad [K,B]\le\bigcap_{i\in E^\#} A_i .
\tag{2}
\]
Indeed the image in \(H_i/O_i\) is the centralizer of the other involution in the plane quotient, by correcting involution lifts inside the kernel. This centralizer is the abelian diagonal torus. The preimage of its odd factor is the normal odd complement to \(B\). This proves (2) without a hypothesis on the action on \(O_i\). Transitivity on ordered pairs in \(E^\#\) gives \(|A_z|=|A_y|\) and the same intersection index \(a\) for any two distinct indices. Hence
\[
       D=A_y A_z/A_z\le K/A_z=U_{\rm odd},\qquad |D|=a\mid k.
\]
The same subgroup \(D\) is obtained using \(zy\) in place of \(y\), by uniqueness in the cyclic group. We identify \(B\) with its image in \(U=U_z\).

Choose the axis \(L=\langle -a_1^{\rm ax}\rangle\) of [the column note](wc-even.md) with involution \(y\), relabeling the two noncentral axes if necessary. In \(Y\), \(LD=L\times D\) has order \(ma\). Its nontrivial 2-parts lie on this axis. The swap of \(U\) interchanges the two noncentral axes and inverts \(U_{\rm odd}\), hence preserves \(D\).

## 2. Averaging in an odd fiber

For a character \(\chi\) of \(G\) and \(\bar g\in Y\), write
\[
             \chi^O(\bar g)=\frac1{|O|}\sum_{g\mapsto\bar g}\chi(g).
\]
This is the character of the \(O\)-fixed space for an ordinary representation, by the averaging projector. If the involution power of \(\bar g\) is \(zO\), every lift has involution power \(z\). Formula (1) of the column note then applies to every lift and yields \(p^O(\bar g)=(A_0+B_0)(\bar g)\).

If the involution power is noncentral, we can conjugate it to \(yO\) inside \(Y\), so \(\bar g=s\bar u\in U\), with \(s\in B\) of involution power \(y\), \(\bar u\in K/A_z\). All 2-parts of lifts of \(\bar g\) are \(O\)-conjugate to \(s\), by Sylow conjugacy in \(O\langle s\rangle\) and uniqueness of the specified image inside the cyclic subgroup. Each fiber for a fixed 2-part has the same size and contributes the same average. For 2-part \(s\) the elements to average are exactly
\[
                      s v,\qquad v\in C_K(s),\quad vA_z=\bar u.
\]
Indeed the odd part must centralize \(z\) and \(s\), hence \(E\), and therefore belongs to \(K\).

The map \(C_K(s)\to K/(A_z\cap A_y)\) is onto. By (2) each coset is invariant under \(\langle s\rangle\) and has odd size, giving a fixed representative. Consequently the fraction of the displayed \(v\)'s lying in \(A_y\) is \(1/a\) if \(\bar u\in D\), and zero otherwise. This holds for each admissible \(s\) and needs no independence assumption on the \(A_i\).

To evaluate \(p(sv)\), carry \(y\) to \(z\) by an element of \(N_G(B)\) interchanging the axes. In \(H_y/O_y\) the 2-part is central exactly if \(s\in L\), by the specified axis action. The odd part projects into the diagonal torus there and vanishes in the quotient exactly when \(v\in A_y\). The signed local \(A_0+B_0\) therefore gives
\[
            p(sv)=2+(h-1)[s\in L][v\in A_y].
\tag{3}
\]
The analogous expression holds for the other axis with involution \(zy\). In particular a noncentral 2-part off the axes receives no correction.

For \(s\in L^\#\) the regular element \(s\bar u\in U\) has centralizer \(U\) of order \(m^2 k\). Its class meets \(LD\) at exactly one element if \(\bar u\in D\), otherwise at none, since the other torus representative lies on the swapped axis. The same count applies after swapping. Thus \(\operatorname{Ind}_{LD}^Y 1\) has value \(mk/a\) in the former case. It vanishes on every other even class. As \(h-1=\delta mk\), averaging (3) proves
\[
                p^O=A_0+B_0+\delta\operatorname{Ind}_{LD}^Y 1+F ,
\tag{4}
\]
where \(F\) is an **integral** virtual character of \(Y\) vanishing on all even-order elements.

## 3. The positive character of least degree in (4)

Let \(P_{ij,\psi}\) be the signed local row for the character of \(U\) with base exponents \(i,j\) and odd character \(\psi\) on \(U_{\rm odd}\). Identify \((i,j,\psi)\) with \((j,i,\bar\psi)\). A fixed label has \(\psi=1,i=j\) and denotes the sum \(A_i+B_i\). For the other torus use \(C_\phi\) and denote its odd-part character by \(\omega\). The labels are identified by the torus swap. If \(\omega=1\) and the exponent at \(v\) is even, the fixed label gives \(B_i-A_i\) for some \(i\).

Using the local table on \(LD\), the signed multiplicities of \(\operatorname{Ind}_{LD}^Y 1\) are
\[
\begin{array}{c|l}
 A_i &[i=0]\\
 B_i &\delta k_0+[i=0]\\
 P_{ij,\psi}&\delta k_0+[\psi|_D=1]([i=0]+[j=0])\\
 C_\phi&\delta k_0 .
\end{array}
\tag{5}
\]
For example on \(LD\setminus\{1\}\) the \(P\) row is the sum of its torus character and the swap, with restrictions on \(L\) of exponents \(-i,-j\). At one the excess over this sum is \(h-1\), giving \((h-1)/(ma)=\delta k_0\). The \(B_i\) row agrees with \(A_i\) except for the same excess at one. The \(C_\phi\) row vanishes off one on \(LD\).

Because \(F\) is supported on odd elements, its inner products with \(A_i\) are constant, and likewise with \(B_i\). For \(P_{ij,\psi}\) and \(C_\phi\) they depend only on the odd label up to inversion. Write
\[
 \alpha=\langle F,A_i\rangle,\quad \beta=k_0+\langle F,B_i\rangle,
 \quad \rho_\psi=k_0+\langle F,P_{ij,\psi}\rangle,\quad
 \tau_\omega=k_0+\langle F,C_\phi\rangle.
\]
In particular \(\rho_1=\alpha+\beta\) and \(\tau_1=\beta-\alpha\) by the fixed labels. The actual signed multiplicities of \(p^O\) are
\[
\begin{array}{c|l}
 A_i &\alpha+(1+\delta)[i=0]\\
 B_i &\beta+(1+\delta)[i=0]\\
 P_{ij,\psi}&\rho_\psi+\delta[\psi|_D=1]([i=0]+[j=0])\\
 C_\phi&\tau_\omega .
\end{array}
\tag{6}
\]
Use a nonzero \(i\) in the first two lines, and nonzero distinct \(i,j\) in the third. Both residue choices are available at \(m=4\). Nonfixed \(P,C\) and all \(B\) have sign \(\delta\). For \(C\) with trivial odd label use an odd exponent. Thus
\[
      \alpha\ge0,\qquad \delta\beta\ge0,\qquad
      \delta\rho_\psi\ge0,\qquad \delta\tau_\omega\ge0 .
\tag{7}
\]
Each term in (6) is now a sum of multiplicities of its own sign. The parts independent of the four families of constants give a genuine character. Their total degree is
\[
           (1+\delta)(h+1)+\delta(m k_0-1)(h+1)
                            =(h+1)(1+(h-1)/a).
\]
For the count \(m k_0-1\), there are \(k_0\) characters trivial on \(D\). For the trivial character the labels containing zero contribute \(m-1\) after omission of the fixed label. For each nontrivial inverse pair they contribute \(2m\), including two occurrences at \((0,0)\).

The residual degree is \(m^2 J\) with
\[
 J=\frac{h+1}{2}(\alpha+\beta)+\delta k(\beta-\alpha)
        +(h+1)\sum_{\{\psi,\bar\psi\},\,\psi\ne1}\rho_\psi
        +2\delta k\sum_{\{\omega,\bar\omega\},\,\omega\ne1}\tau_\omega .
\tag{8}
\]
Indeed there are \(m(m-1)/2\) nonfixed \(P\)-labels and \(m/2\) nonfixed \(C\)-labels with trivial odd part. Thus their contributions with the \(A,B\) constants are
\[
 m(\alpha+h\beta)+\frac{m(m-1)}2(h+1)(\alpha+\beta)
                    +\frac m2(h-1)(\beta-\alpha).
\]
This simplifies to the first two terms of \(m^2 J\) using \(h-1=\delta mk\). A nontrivial inverse pair gives \(m^2\) labels for \(U\) and \(2m\) for \(V\). This proves (8). Each term is a nonnegative integer by (7), including the two involving \(\rho_1,\tau_1\). Subtract from \(p(1)=h(h+1)\) to obtain the first two formulas in (1).

## 4. A further restriction from the whole Sylow subgroup

Let \(\xi\) be the ordinary character of the kernel of the \(O\)-averaging projector on the \(p\)-module restricted to \(H\). Its degree is \(p(1)-p^O(1)\). Let \(L_1=L\), \(L_2=L^t\) be the two noncentral axes, and \(\operatorname{Reg}_B\) the regular character. Then
\[
      \xi|_B=\delta b\big(\operatorname{Ind}_{L_1}^B 1+
                              \operatorname{Ind}_{L_2}^B 1\big)
                             +(kb-J)\operatorname{Reg}_B .
\tag{9}
\]
Indeed on nonidentity members of these axes the value is \((h-1)(1-1/a)=\delta mb\) by (3) and its average. All other nonidentity entries on \(B\) are zero, and the degree agrees since
\[
          (q^2-1)(1-1/a)=\delta mb(h+1)
                                    =2\delta mb+m^2 kb .
\]
The multiplicity at \(\mu_{ij}\) is \(kb-J+\delta b([i=0]+[j=0])\). Nonnegativity gives the bounds of (1).

On \(S\setminus B\) the character \(\xi\) has value \(\delta mb\) at the \(m\) involutions, which are \(H\)-conjugate to \(y\). It vanishes elsewhere since the remaining elements have involution power \(z\). The two extensions of \(\mu_{ii}\) to \(S\) with values \(+1,-1\) at the swap have multiplicities
\[
           \frac12\big(kb-J+2\delta b[i=0]\ \pm\ \delta b\big).
\tag{10}
\]
For this count, each outside involution has the form \((x,-x)t\), so the extended value there is precisely the chosen sign. Thus \(J\) is even, since \(k\) is odd. Taking \(i\ne0\) for \(\delta=1\) and \(i=0\) for \(\delta=-1\) sharpens the inequalities to
\[
               \boxed{\quad 0\le J\le (k-2+\delta)b .\quad}
\tag{11}
\]
In particular \(k=3,\ \delta=-1\) forces \(J=0\) even when \(a=3\).

For \(a=1\), (1) gives \(\xi(1)=0\) already before the refinements. Therefore \(O\) acts trivially on the nonprincipal irreducible \(p\). Faithfulness follows from nonabelian simplicity, proving \(O=1\). The calculation of (6) takes place on \(Y=H/O\). Applying it to an \(H\)-normal subgroup \(N<O\) would require another argument, since its fixed module need only be a representation of \(H/N\).

## 5. The analogous expansions for other rows

Write \(R_\chi\) for the local character assigned to \(\chi\) in [the even-column theorem](wc-even.md), with the stars suppressed because \(\Gamma=1\). For a residue \(v\) write \(\lambda_v\) for the linear character of \(LD\) trivial on \(D\) with \(\lambda_v(-r a_1^{\rm ax})=\zeta^{vr}\). Define
\[
\begin{array}{c|l}
 \chi & \Lambda_\chi\\\hline
 \mathbf 1&0\\
 p,\ b_0&\lambda_0\\
 c_j&\lambda_j\\
 a_i&\lambda_{-i}\\
 b_i&\lambda_{-i}+\lambda_{2i}\\
 r_{(i,j,l)}&\lambda_{-i}+\lambda_{-j}+\lambda_{-l}.
\end{array}
\]
For \(a_i,b_i\) use \(i\ne0\). The argument of section 2 gives
\[
 \chi^O=R_\chi+\delta\operatorname{Ind}_{LD}^Y\Lambda_\chi+F_\chi ,
\tag{12}
\]
with \(F_\chi\) an integral virtual character supported on odd elements. Indeed the regularized value on the base is symmetric under all permutations of the three axes. In moving a noncentral power to the central axis, the change to the regularized value occurs precisely when its commuting odd part maps trivially in \(H_y/O_y\). The coefficient there is \((h-1)\Lambda_\chi\) by the central correction of the column note. The averaging fraction is the same as in (3) and induction supplies the factor \(mk/a\) on the axis. For an even quotient element with central involution power there is no correction.

On odd elements the induction terms depend only on the number of summands of \(\Lambda_\chi\), since any odd element conjugating into \(LD\) goes into \(D\). Also \(A_i,B_i,P_{ij},C_j\) with the selected labels have odd restrictions \(1,B_0,1+B_0,B_0-1\), respectively. Odd lifts remain odd. Therefore by (2) of the column note,
\[
 F_p=F_{a_i}=F,\qquad F_{b_0}=F_{c_j}=F',\qquad
 F_{b_i}=F+F',\qquad F_{r_o}=2F+F'
\]
for one additional virtual character \(F'\) supported on odd elements. In particular \(a_i^O(1)=1+p^O(1)\), and the nonfixed complements for \(a_i\) and \(p\) have the same degree.

All these are arithmetic calculations on the ordinary lists of \(H,Y\) and subgroups of the given table. The nonnegative integers in (6)–(11) are determined by inner products, with no maximization over unbounded parameter choices. The use of \(\Gamma=1\) is essential here to identify the fixed module with a representation of the given \(Y\) and to identify the quotient of \(K\) in (2) as cyclic of order \(k\).
