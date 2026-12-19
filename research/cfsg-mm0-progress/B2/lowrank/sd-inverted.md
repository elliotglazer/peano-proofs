# Excluding a nontrivial fully inverted odd core

Use [sd-layer.md](sd-layer.md) with $q\ge7$. Assume (C) there and solvability of odd-order subgroups as supplied by B1 or by [B4 §1](../../B4/CatalogueParity.md) in the combined induction. The extra local premise in this note is
$$
             C_G(b)\le H\qquad(1\ne b\in O).
\tag{12}
$$
We prove
$$
                       C_O(y)=1\quad\Longrightarrow\quad O=1 .
\tag{13}
$$
Only the conclusions through §3 of sd-layer are used. Compare the [fixed-core argument in the reference development](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/FixedCoreNontrivialAssembly.lean). We will get the parameter comparison by commuting two tori, then exclude equality by the signed-degree divisibility rather than a Sylow calculation in the defining characteristic.

Suppose $C_O(y)=1$ and $O\ne1$. The involution $y$ inverts $O$, which is abelian by the fixed-point-free calculation in [sd-regular.md §2](sd-regular.md). Now $e=|O|>1$, $(e,r)=1$ by [sd-regular.md §4](sd-regular.md) and $H=O D\langle y\rangle$ with $D=D_z$ as in [sd-layer.md](sd-layer.md). Thus for any $b\in O^\#$,
$$
               C_G(b)=O D,\qquad N_G(\langle b\rangle)\le H .
\tag{14}
$$
Indeed (12) gives the first equality. Its center has the unique involution $z$ by projection onto $\operatorname{SL}_2(q)$ with odd kernel. This gives the second assertion. In fact any element normalizing a nonidentity subgroup of $O$ lies in $H$ by the same centralizer argument. More generally if $Q\le H$ contains $b\in O^\#$, then $N_G(Q)\le H$. For $g\in N_G(Q)$ the element $b^g$ belongs to $H$, so $z^{g^{-1}}$ centralizes $b$ and is an involution in $H$. Among the involutions of $H$ only $z$ centralizes $b$, since every noncentral involution is conjugate in $H$ to $y$ and inverts $O$. This proves the assertion.

## 1. The centralizer of the torus

As in [sd-trivial.md §1](sd-trivial.md) we have $C_G(E)=E\times T$ with $T=T_z$ cyclic of order $k=(q-\delta)/2$, and $E=\langle z,y\rangle$. The three tori $T_i$ coincide since $A_i=1$. Write $J=C_G(T)$ and $N=N_G(T)$. We prove
$$
 J=T\times L',\qquad L'\cong\operatorname{PSL}_2(s),\qquad
 N/T\cong\operatorname{PGL}_2(s),\qquad
          s\equiv3,5\bmod8,\quad e=(s-\sigma)/4,
\tag{15}
$$
where $s$ is an odd prime power and $\sigma=\pm1$ is $s$ modulo four. Also $C_G(t)=J$ and $N_G(\langle t\rangle)=N$ for every $t\in T^\#$, and $N\setminus J$ inverts $T$.

Fix such a $t$ and put $J_t=C_G(t)$. The four-group $E$ is Sylow in $J_t$ at two, with a three-cycle centralizing $T$ and every transposition in the normalizer inverting it, as in [sd-trivial.md §1](sd-trivial.md). Now
$$
                        C_{J_t}(z)=O E T .
$$
Indeed this follows by projection to the torus in $Y$, since $O$ centralizes $T$ and $E$ centralizes it. The conjugate calculation holds at every $i\in E^\#$, with $O_i$ in place of $O$.

The odd core of $J_t$ lies in $T$. Otherwise take a term $W$ in the derived series of this solvable core with $W\not\le T$ and $W'\le T$. It is characteristic in the odd core. Generation by the three involution fixed groups as in [sd-trivial.md §1](sd-trivial.md) gives one fixed group not contained in $T$, hence all three by the three-cycle. In $C_W(z)\le O T$ take an element outside $T$ and commute it with $y$. Since $y$ fixes $T$ and inverts $O$, this gives a nonidentity $b\in W\cap O$. Likewise there is $1\ne c\in W\cap O_y$. Then $[b,c]\in T$ is centralized by both $b,c$ since both centralize $T$. It is inverted by $z$ since $z$ centralizes $b$ and inverts $c$. But $z$ centralizes $T$, so $[b,c]=1$. This contradicts (12), since $c$ is inverted by $z$.

Modulo the odd core the group $J_t$ has a single involution class with Sylow four-group and nonabelian involution centralizer. The normal-four-group case in [sd-trivial.md §1](sd-trivial.md) is therefore impossible. As in that argument its quotient by the odd core lies between a simple $\operatorname{PSL}_2(s)$ and its automorphism group, using [B3.11](../../B3/KleinRecognition.md). Its quotient by the simple subgroup is an odd group of field automorphisms by [centralizer.md §2](centralizer.md). Here $s\equiv3,5\bmod8$ by the Sylow order. The image of $O$ lies in the simple subgroup since it is inverted by $y$ and the outer quotient is abelian. The intersection of the image of $T$ with that simple subgroup is trivial because the centralizer of a Sylow four-group in $\operatorname{PSL}_2(s)$ with this Sylow order is the four-group. This follows in the dihedral involution centralizer of order $s-\sigma$, whose rotation order is twice an odd number. Therefore $O$ maps onto the odd torus of order $(s-\sigma)/4$ in the simple involution centralizer, giving $e=(s-\sigma)/4$ and cyclicity of $O$. In particular $s\ge11$.

The entire field quotient is seen in the involution centralizer by Sylow conjugacy of the involutions of the simple subgroup. Thus it must come from $T$, which centralizes $O$. A semilinear transformation with field part the $b$-power map for $s=b^j$ and $j\ge3$ odd cannot centralize this torus. On the ratio of the two eigenvalues of a generator its action is exponent $b$ or $-b$, according as it preserves or exchanges the lines after the field action. But $(s-\sigma)/4>b+1$ for $b\ge3$. Choosing the generator of the field image with this exponent gives a contradiction. Thus $T$ is the entire odd core and the quotient is simple. Since $\operatorname{Aut}(T)$ is abelian, $J_t$ centralizes $T$, hence $J_t=J$ for all $t$. The same normalizer argument as in [sd-trivial.md §1](sd-trivial.md) gives the claimed normalizers and inversion action.

The derived subgroup $L'=J'$ maps onto $\operatorname{PSL}_2(s)$ with odd central kernel and is perfect since $J=T J'$. This kernel is trivial by the transfer and bilinear-form argument of [sd-layer.md §1](sd-layer.md). That argument applies unchanged to a projective rather than special quotient since its odd Sylows off the characteristic are still cyclic, and its translations and their diagonal square multipliers are unchanged. The possible exception $s=9$ does not have Sylow order four. Thus $J=T\times L'$. A swap $w_z$ from [sd-layer.md §2](sd-layer.md) normalizes $L'$ and acts on $E$ by a transposition. This action is outer because the normalizer of $E$ inside $L'$ has odd image on $E$ by the Sylow order. Since $[N:J]=2$, conjugation therefore embeds $N/T$ in $\operatorname{Aut}(L')$. The field exponent for $s$ is odd, because an odd square is $1\bmod8$. The only index-two enlargement acting here is $\operatorname{PGL}_2(s)$ by [centralizer.md §2](centralizer.md), proving (15).

## 2. Comparing the two opposite tori

Write $v=y w_z$. Then $v$ is an involution outside $J$ and commutes with $z$. In $L'$ its centralizer is dihedral of order $s+\sigma$ with cyclic odd torus
$$
                              U,\qquad u=|U|=(s+\sigma)/2 .
$$
This follows by the outside determinant class calculation on eigenline pairs, as in [sd-local.md §1](sd-local.md). The order-two member $z$ of this centralizer inverts $U$. We have $(u,e)=1$, since $s-\sigma=4e$ and $s+\sigma=2u$. Also $u\ge5$. In $H_v=O_v D_v\langle z\rangle$ this gives $U\le D_v$, by projecting to $H_v/D_v$ of order dividing $2e$. In particular $O_v$ centralizes $U$.

Suppose $u\ne k$. Then no nonidentity element $u_0$ of $U$ is conjugate into $T$. Otherwise let $T'$ be a conjugate containing it. Its centralizer $J'=C_G(T')=C_G(u_0)$ contains $T,U,v$. Consequently $T'$ centralizes $T$ and $U$, so is in $C_J(U)=T\times U$. Here $C_{L'}(U)=U$ by the regular projective torus calculation. Since $v$ inverts $T$ but centralizes $T'$ and $U$, we get $T'\le U$. Conversely $U\le C_{J'}(v)$, isomorphic to a product of $T'$ with a dihedral group of order $4e$. Thus $U\le T'$ by coprimeness, contrary to $u\ne k$.

It follows that $(u,k)=1$. Indeed $U$ injects into $D_v/(D_v\cap O_v)\cong\operatorname{SL}_2(q)$ by $(u,e)=1$. If a prime divided both orders, an element of that prime order in $U$ would map into a conjugate of the odd torus of order $k$ by cyclic Sylow conjugacy. It would lie in the lifted torus there because the central kernel has order prime to that element and lifts of that order are unique. This contradicts the preceding paragraph.

The group $C_G(U)$ has cyclic Sylow subgroup at two. In a Sylow containing $v$ there cannot be another involution commuting with $v$, because $U$ would lie in the odd centralizer of a four-group, a conjugate of $T$. The center of that Sylow therefore contains $v$, so the Sylow lies in $H_v$. Its image in the odd-core quotient lies in the centralizer of a nonidentity odd element of $\operatorname{SL}_2(q)$ in $Y$. This is abelian by the regular torus calculation or the centralizer of a unipotent element, the latter consisting of translations and the center. Thus the Sylow is abelian with unique involution, hence cyclic.

Let $R$ be the normal odd complement there by cyclic Sylow transfer. It contains $T,U,O_v$. For each nontrivial $T_0\le T$,
$$
                         N_R(T_0)=T\times U,
$$
since this normalizer is in $N$ by (15), has odd order, and hence lies in $C_J(U)$. For each prime $\ell\mid k$, the Sylow $\ell$-subgroup $T_\ell$ of $T$ is therefore Sylow in $R$, by the normalizer condition and $(k,u)=1$. Transfer onto $T_\ell$ is surjective. One can see this by noting that conjugations between members of the abelian Sylow subgroup are controlled by its normalizer, by adjusting in the centralizer of the target to align Sylows. Thus transfer on it is the index power. Taking the product of these transfers gives a normal complement $R_0$ to $T$ in $R$, invariant also under $v$ since the kernel is the characteristic subgroup of elements of order prime to $k$.

We have $(e,k)=1$. Otherwise a prime-order element in $O_v$ would be conjugate in $R$ into $T$, which is impossible since the centralizer of the former contains an order-four element of $D_v$ and the latter has centralizer with Sylow four-group. Choose a prime $\ell\mid e$ and a Sylow $\ell$-subgroup $P$ of $R$ containing $1\ne b\in O_v$ of order $\ell$. It lies in $R_0$. Then $P\le H_v$. Otherwise $P\cap H_v$ has strictly larger normalizer in $P$, contradicting the last assertion following (14), applied at $v$. That assertion also gives $N_R(P)\le H_v$. But $R=R_0 N_R(P)$ by Sylow conjugacy inside $R_0$, so $v$ centralizes $R/R_0$ while inverting its nontrivial odd complement representative $T$. This contradiction proves
$$
                                 u=k,\qquad s+\sigma=q-\delta .
\tag{16}
$$

## 3. Every prime of $e$ divides $q(q^2-1)$

Suppose an odd prime $\ell\mid e$ does not divide $q(q^2-1)$. Then $C=OD$ is a direct product of the nontrivial cyclic Sylow $\ell$-subgroup of $O$ and a group of order prime to $\ell$, since $D$ has no such prime by [sd-layer.md (1)](sd-layer.md). Take a nonprincipal linear character $\theta$ of this factor, inflated to $C$, and set
$$
                         V=\operatorname{Ind}_C^G(\theta-1).
$$
Every element of its inducing support has a nonidentity $\ell$-part in $O$, with centralizer $C$ by (14). Conjugations between supporting elements therefore belong to $N_G(C)=H$ by the unique central involution of $C$. The outside action of $H/C$ inverts $\theta$. Thus $V$ has squared norm three, principal coefficient $-1$, and degree zero.

On the 2-section of $z$ in $H$ this character agrees with $\operatorname{Ind}_C^H(\theta-1)$. Indeed a conjugation into the inducing support has to carry its $\ell$-part into $O$. For elements of this section the odd part lies in $C$, so a nontrivial $\ell$-part is already in $O$. Hence (14) applies. By [sections.md (1)](sections.md), projection of $V$ to the selected rows has value $-2$ at $z$. In detail, the local projection of the induction to $H$ kills the term induced from $\theta$ because it has no $O$-fixed vectors, and preserves the induction from one, equal to $A_0+A_1$. Since $V(z)=0$, one of its two nonprincipal signed constituents must be unselected, with value $2$ at $z$. The other must be selected with value $-1$, hence is $-\widehat A_1$ by [sd-columns.md (2)](sd-columns.md). The last signed degree is therefore $Y_1+1$.

Now trace the squared average of the involutions of $G$ in $V$. A product contributing to the inducing function has nontrivial $\ell$-part in $O$, so both factors normalize its cyclic subgroup by inversion and hence belong to $H$. Neither can be $z$ since $z$ centralizes $O$ and cannot invert the nontrivial odd part. Thus both are noncentral involutions of $H$, numbering $e h(h+1)$. For a fixed second factor the sum of $\theta$ on these products vanishes. Indeed varying the first by conjugation by $O_\ell$ multiplies the product by all its squares, since every noncentral involution inverts $O$. The two computations give
$$
       -1-\frac1{Y_1}+\frac4{Y_1+1}
                       =-\frac{2 e^2 h^2(h+1)^2}{r}.
$$
The factor two comes from $[G:C]=2r$. Substitute [sd-columns.md (1)](sd-columns.md), cancel $(X-h)^2/[X(X-1)]$ and obtain
$$
                (h-1)(X+h)^2=2h(X^2-2X+h^2).
$$
The difference is $-(h+1)(X-h)^2$, impossible. This proves the prime assertion.

## 4. The two arithmetic possibilities

If $\sigma=\delta$, (15)–(16) give $4e=q-3\delta$. Every prime divisor of $e$ must divide $24$ by §3, since subtracting the value of $q(q^2-1)$ at $q=3\delta$ shows this divisibility. Thus $e$ is a power of three and $q$ is a power of three. For $q\ge9$, the valuation of $q-3\delta$ at three is one, giving $e=3$. Thus only $q=9$ survives with $q$ an odd prime power at least seven. At $h=-9$, the candidates of [sd-twist.md §3](sd-twist.md) are $X=-729,71,135$. With $e=3$, their indices all have positive 3-adic valuation by [sd-columns.md (1)](sd-columns.md), contrary to $(e,r)=1$.

Suppose $\sigma=-\delta$. Then $s=q$, $4e=q+\delta$, $m=4$, and $e=|h+1|/4$. For each prime $\ell\mid e$ the index formula and $(e,r)=1$ force
$$
                         \nu_\ell(X-h)=2\nu_\ell(e).
$$
Indeed $\ell$ divides neither $h$ nor $h-1$, so the denominator must have positive valuation, whence $X\equiv h\equiv-1\bmod\ell$ and $X(X-1)$ is a unit. By [sd-columns.md (5)](sd-columns.md) we therefore have
$$
                  X=h+8 e^2 b,\qquad b\text{ odd}.
$$
Now $h^2-X$ has 2-part two, is coprime to $e$, and divides $h^2(h^2-1)$. It follows that
$$
              W=\frac{h^2(h-1)}{h^2-X}\in\mathbf Z,\qquad
                   W-h=\frac{8 h e^2 b}{h^2-X}
$$
is a nonzero multiple of $4e^2$ in the second equation. For $q\ge27$ this is impossible by size. Indeed
$$
       |h^2-X|=|h(h-1)-(h+1)^2 b/2|
                  \ \ge\ (q^2-8q+3)/2
$$
by checking the nearest positive odd multipliers one and three, with negative multiples larger in distance. Hence
$$
      |W-h|\le \frac{2q^2(q+1)}{q^2-8q+3}+q
                   <4q<\frac{(q-1)^2}{4}\le4e^2 .
$$
The smaller prime powers with $m=4$ and $e>1$ give $h=11,-13,19$. In the finite list of [sd-twist.md §3](sd-twist.md) none of these has $8e^2\mid X-h$, checked by [sd-check.mjs](sd-check.mjs). This finishes (13).

All uses of odd solvability in §1 are on proper subgroups. The simple quotient with Sylow four-group is also a proper section, since it is obtained inside the centralizer of a nonidentity torus element. The other steps are finite torus and subgroup calculations, ordinary projection, transfer, and divisors in the same bounds as [sd-columns.md](sd-columns.md).
