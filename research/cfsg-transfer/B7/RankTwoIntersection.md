# Two small configurations for a nonsolvable section at a rank-two intersection

Use [Intersections.md](Intersections.md) with $r_p(D)=2$ and $Y=N_G(D)/D$ not $p$-solvable. In particular $p\ge5$. Let $X=N_G(D)$ and $R=O_{p'}(X)$.

**Theorem.** There are only the following possibilities.

1. $D$ is an elementary plane that does not extend to a triple in $P$. Its normalizer satisfies
   $$
   X/R\cong D\rtimes L,\qquad \mathrm{SL}_2(p)\le L\le\mathrm{GL}_2(p)
   $$
   in its natural action. The group $J=N_P(D)$ is extraspecial of order $p^3$ and exponent $p$. We have $N_G(J)\le M$ and $|N_P(J)|=p^4$. Precisely one of the $p+1$ planes in $J$ extends to a triple in $P$.
2. $D=J Z(D)$ with cyclic center and characteristic extraspecial $J$ of order $p^3$ and exponent $p$. In this case one plane in $D$ **must** extend to a triple in $P$. The projective point-stabilizer conclusion of Intersections.md, §5 applies.

In both cases there is an exact sequence
$$
             1\longrightarrow D\longrightarrow X/R
                     \longrightarrow L\longrightarrow1,               \tag{1}
$$
where $L$ acts on the two-dimensional space $D$ or $J/Z(J)$, respectively.

## 1. Automorphism image

By Intersections.md, §4, either $D$ has a unique normal plane $V=\Omega_1(D)\le Z(D)$, or $D$ is as in case 2. Use $V$ as the two-space in the former case. The image $L$ on the two-space contains $\mathrm{SL}_2(p)$. Indeed its projective image contains two distinct transvection groups, and its actual Sylow $p$-subgroups are transvections since $\mathrm{GL}_2(p)$ has $p$-part $p$. Two distinct fixed lines give the full special linear group by row reduction. Moreover $|X/D|_p=p$ and $C_X(D)/Z(D)$ has order prime to $p$, by the $p'$-kernel conclusion in that proof.

The subgroup $Z(D)$ is a central Sylow in $C_X(D)$, so $C_X(D)=Z(D)\times R$. Here the complement is characteristic by transfer, hence normal in $X$, and every normal $p'$-subgroup of $X$ centralizes $D$ by the commutator intersection. The kernel on the two-space modulo $D$ has order prime to $p$, while the kernel on it in $\operatorname{Out}(D)$ is a $p$-group by Intersections.md. Therefore each kernel element acts on $D$ by an inner automorphism, giving exactly $D C_X(D)=D R$ as kernel in $X$. This proves (1) with the current two-space. Identify $D$ with its image in $\widehat X=X/R$. Its centralizer there is $Z(D)$, since commutation with $D$ modulo $R$ already gives actual commutation by $D\cap R=1$.

## 2. Central plane

Suppose $V=\Omega_1(D)$ is central. Take a lift of $-I$ in $X$. Its square induces an automorphism of $D$ trivial on $V$, so that automorphism has $p$-power order by Intersections.md, §3. An odd power of the lift thus induces an involution still acting as $-I$ on $V$. This involution $\tau$ has no nonidentity fixed element in $D$, since a fixed element would give a fixed element of order $p$. The map $x\mapsto x^{-1}\tau(x)$ on $D$ is injective and therefore onto. Each value is inverted by $\tau$. Hence inversion is an automorphism and $D$ is abelian.

If $D$ has exponent larger than $p$, the $p$-power map on the elements killed by $p^2$ has nonzero image in $V$, hence image $V$ by irreducibility under $\mathrm{SL}_2(p)$. Its domain is a direct product of two cyclic groups of order $p^2$, as seen by lifting a basis and comparing the orders. By (1), a lift of a nonidentity transvection acts here with order dividing $p$, since its $p$-th power lies in the abelian group $D$. This is impossible. Indeed in a basis over $\mathbf Z/p^2\mathbf Z$ its matrix has the form $I+N+pB$ with $N=E_{12}$ after suitable basis choice modulo $p$. Then
$$
  (I+N+pB)^p
  \equiv I+pN+p\sum_{i=0}^{p-1}(I+iN)B(I+(p-1-i)N)
  \equiv I+pN\pmod {p^2}.
$$
The sum vanishes modulo $p$ because the sums of $1,i,i^2$ do, using $p\ge5$. Thus $D=V$.

In $\widehat X$ a lift $z$ of $-I$ has square in $D$ fixed by inversion, hence square one. All lifts of $-I$ are conjugate to $z$ under $D$ by invertibility of doubling. As $-I$ is central in $L$, this gives $\widehat X=D C_{\widehat X}(z)$ with trivial intersection. This proves splitting. Now $J=N_P(D)$ is a Sylow of $X$, mapping isomorphically to a Sylow of $\widehat X$. The action description gives the asserted extraspecial group by multiplying in $D\rtimes C_p$ with transvection action. The plane $D$ cannot extend since $X\not\le M$.

We have $C_P(D)=D$ by §1, whence $C_P(J)=Z(J)$. The group $N_P(J)/J$ embeds in $\mathrm{GL}(J/Z(J))$ because the automorphisms trivial on that quotient are inner. It is nontrivial by $r_p(P)=3$ and the normalizer condition, hence has order $p$. Put $T=N_P(J)$. We have $N_G(J)\le M$ since otherwise $J$ itself would lie in an intersection $M\cap M^h$ of larger $p$-part. If every element of $T$ of order $p$ lay in $J$, the latter would be characteristic in $T$. Then $N_P(T)\le N_P(J)=T$, implying $T=P$, impossible since every triple of $T$ would lie in $J$. Thus there is an element of order $p$ outside $J$ in $T$.

## 3. Explicit transvections on the extraspecial group

We use a common calculation for both cases. Identify $J$ with $\mathbf F_p^2\times\mathbf F_p$ with product
$$
 (v,z)(w,t)=(v+w,z+t+\det(v,w)).
$$
To see the identification, choose lifts $a,b$ of a basis in $J/Z(J)$, and use a central generator $c$ with $[a,b]=c^2$, taking $[a,b]=a b a^{-1} b^{-1}$. The normal forms $a^i b^j c^{z-ij}$ have the displayed multiplication. Each $A\in\mathrm{SL}_2(p)$ acts by $(v,z)\mapsto(Av,z)$. Any other automorphism inducing $A$ differs by conjugation by a member of $J$. Thus we may adjust an acting element by a member of $J$ to have this exact action.

If $x$ acts this way by a transvection $I+N$ and $j=(v,z)\in J$, then
$$
                                (xj)^p=x^p .                            \tag{2}
$$
In expanding the left side the $p$ conjugates of $j$ have vector parts $v+iNv$ for $p$ consecutive indices, in increasing or decreasing order. Their sum is zero. The central contribution is $p z$ plus, up to sign,
$$
           \det(v,Nv)\sum_{0\le i<k<p}(k-i)
                        =\det(v,Nv)\binom{p+1}{3}=0
                 \quad\text{in }\mathbf F_p.
$$
This uses $p\ge5$.

For the group $T$ of §2, adjust the order-$p$ element outside $J$ as indicated. By (2) it still has order $p$ and now centralizes the plane of $J$ above its fixed line. This plane therefore extends. The transvection acts transitively on the other $p$ lines, whose planes include $D$ since $N_P(D)=J$. They cannot extend in $P$ because $D$ does not. This finishes case 1.

## 4. Noncentral plane

Now suppose $D=J Z(D)$ as in case 2. In (1) use the space $J/Z(J)$. The group $\widehat X'$ maps onto $\mathrm{SL}_2(p)$ since that special linear group is perfect, and centralizes $Z(D)$ since this is cyclic with abelian automorphism group. Take lifts in $\widehat X'$ of
$$
       A=I+E_{12},\qquad H=\operatorname{diag}(a,a^{-1}),\qquad a^2\ne1.
$$
Adjust by members of $J$ to elements $x,h$ with the exact actions of §3 on $J$. They still centralize $Z(D)$. Hence $x^p$ and $hxh^{-1}x^{-b}$ centralize $D$, where $b$ is an integer representing $a^2$ modulo $p$. By §1 both lie in $Z(D)$. Write $x^p=z$ and $hxh^{-1}=x^b c$. Taking $p$-th powers gives $z=z^b c^p$. Since $p\nmid b-1$, $z\in Z(D)^p$. Adjust $x$ by an element of $Z(D)$ to get order $p$ without changing its action on $J$.

The resulting element centralizes the plane above the fixed line of $A$, extending it to a triple. This is a statement in $\widehat X$. Its Sylow subgroup generated by $D$ and that element lifts isomorphically through the $p'$-kernel by taking a Sylow in the preimage. The lift contains $D$ by normality. Conjugating that Sylow in $X$ into $N_P(D)$ now gives an extending plane of $D$ in $P$, as required.

All quotients, actions and lifts are on finite tables and the largest auxiliary ring is $\mathbf Z/p^2\mathbf Z$. The proof of (2) is a product of $p$ terms with a double sum. These instructions give primitive recursive bounds for the auxiliary calculations under the $I\Sigma_1$ convention of the manuscript.
