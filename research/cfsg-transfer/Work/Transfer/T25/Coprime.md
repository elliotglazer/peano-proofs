# The order-three step in the large-rank uniqueness argument

The two inputs `UCK.KSz` and `UCK.LemmaC` of `UC6K591Defs` 20–31 hold without the K-group hypotheses. At `UC6KernelsW` 91–104 the application in `C634` therefore needs neither the induction with varying ambient group in `UC6M591Dd` 222–285 nor a classification of the simple groups of order prime to three. The source paths here are relative to `CFSG/LocalAnalysis/UniquenessCase/` at `a41915e0ff87cecea74bdae2913db9b498a39c90`. This replaces the `UC6M591Dd` step of [the marked group argument](../T26.md) §14.

## An index calculation

Let a group $D$ of order three act on a finite group $N$ of order prime to three. Put $C=C_N(D)$. For each prime $r$ dividing $|N|$ there is a $D$-invariant Sylow $r$-subgroup. Indeed the number of Sylow subgroups divides $|N|$, and each orbit has size one or three.

Suppose $[N:C]$ is a power of two. Choose a $D$-invariant Sylow $2$-subgroup $P$, using $P=1$ if $|N|$ is odd. The order of $C$ is divisible by the odd part of $|N|$, so
\[
 |CP|=\frac{|C||P|}{|C\cap P|}\ \ge\ |C|_{2'}|P|=|N|.
\]
Thus $N=CP$ as a set. For $c\in C$, $v\in P$ and $d\in D$ the displacement $(cv)^{-1}d(cv)$, with $d$ denoting the automorphism, equals $v^{-1}d(v)\in P$. Therefore
\[
                       [N,D]=[P,D]\le O_2(N).
\]
For the last inclusion the displacement subgroup is normal in $N$. Writing $u_d(x)=x^{-1}d(x)$ gives $y^{-1}u_d(x)y=u_d(xy)u_d(y)^{-1}$. These displacements generate the same subgroup as the ambient commutators, by replacing $x$ or $d$ by its inverse as needed.

In `LemmaC` the normalizing subgroup $D$ acts by conjugation. The condition `OddInvCent` (`UC6M591Dc` 16–23) puts each chosen odd Sylow subgroup in $C$. Hence $[N:C]$ is a power of two and the conclusion follows. In `KSz` take $N=S$ nonabelian simple and $D=\langle\alpha\rangle$ in its automorphism group. An index which is a power of two would imply $[S,D]\le O_2(S)=1$, contrary to the order of $\alpha$. Consequently some odd prime $r$ dividing $|S|$ has $r^{v_r(|S|)}\nmid |C_S(\alpha)|$, exactly the required obstruction.

## The marked quotient

In `UC6Defs` 30–34 and `UC6M591Db` 15–21, 42–135 take $m.r=3$ and $m.V\cap C_G(m.Z)=1$. In $X=K/O_2(K)$ the images of $U=O_{3'}(K)$ and $Z$ are $N\triangleleft X$ and $D$, with $|D|=3$. The same argument gives the odd invariant subgroup test without the full `K42` input.

Put $Q_0=O_2(M)=m.V$ and $W=Q_0/\Phi(Q_0)$. Characteristic two in $M$ and the Frattini kernel theorem give kernel $O_2(M)$ on $W$. Its intersection with $K\triangleleft M$ is precisely $O_2(K)$, so $X$ acts faithfully. The given intersection condition and coprime fixed-point lifting give $C_W(D)=0$ as in lines 99–121. Suppose $A\le N$ is a $D$-invariant $q$-group for an odd prime $q$, and $[A,d]\ne1$ for a generator $d$ of $D$. Apply [An operator moving a nilpotent group](../../../OddOrder/04-uniqueness.tex#L98-L108) to its image, with $\ell=2$ and operator prime three. The image is nilpotent of odd order prime to three, normalized by $d$ acting with order three. The resulting nonzero fixed vector is impossible. Hence $A\le C_N(D)$ for every such group $A$, including the chosen odd Sylow subgroups.

Since $O_2(N)$ is characteristic in $N$, it lies in $O_2(X)=1$. The calculation gives $[N,D]=1$, so $[Z,U]\le O_2(K)$ directly. This is `C628a'` of `UC6K591Defs` 65–66, with the original marks. The same proof covers the version parameterized by local data at `UC6G/KernelsW` 82–95. There `UC6G/Defs` 31–35 still gives $K=\langle Z^M\rangle$ and $m.V=O_2(M)$, while `UC6G/M591Db` 18–136 supplies the identical action, quotient and fixed-space tests. Other uses of `K42` retain their own hypotheses and conclusions.

The index calculation tests subgroups of $N$ and the three given action maps. Prime divisors of $|N|$ and the exponent in `LemmaC` are bounded by $|N|$. The additional fixed-space test is row reduction on $W$ over the binary field. No auxiliary simple table or larger group is needed for this step.
