# B3.4 · A finite proof of the isolated-involution theorem

**Glauberman's $Z^*$ theorem.** Suppose $t$ is an involution in a finite group $G$ and no distinct conjugate of $t$ commutes with $t$. There is a normal subgroup $N\triangleleft G$ of odd order such that $tN\in Z(G/N)$.

This is a paper proof aimed at $I\Sigma_1$. It uses [B3.1](RankOne.md) for the rank-one terminal case and [B3.2](SectionAverages.md) for its permutation trace calculation. The conclusion is unconditional with respect to B1, strong embedding, and all classification branches. It depends on the [v2 elementary and ordinary-character framework](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). It has no MM0 verification.

The classical statement is due to [Glauberman, *Central elements in core-free groups*](https://www.sciencedirect.com/science/article/pii/0021869366900305). Axiom's [theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar.lean) uses [a spectral calculation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar/ComponentFourierSpectral.lean), [product constancy](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar/AbstractStepV.lean), [two character equations](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar/StepVI.lean), and [a final orthogonality contradiction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar/TwoAdicStepVII.lean). We use the last three ideas with a rationally chosen set of characters.

## 1. A trace lemma with an extra commuting permutation

Let $T$ have 2-power order and permute a basis. Let $M$ be an idempotent matrix over $\mathbb Z_{(2)}$, commuting with $T$, such that on the fixed rows and columns of $T$ its entries vanish modulo two. For any odd-order permutation $B$ commuting with $T$ and $M$,
\[
                        \operatorname{tr}(TBM)=0. \tag{1}
\]

Here are explicit coefficients for the required projections. Put $m=|B|$ and choose a primitive $m$th root $\omega$ in the cyclotomic field. Use $\mathbb Z[\omega]$ and choose an irreducible factor $h$ of $\Phi_m$ modulo 2, by finite polynomial division. Mapping $\omega$ to the class of $X$ in $\mathbb F_2[X]/h$ defines a residue map. Allow as denominators precisely the elements with nonzero image. Reduction remains a ring map and any element with nonzero reduction is a unit, by interchanging numerator and denominator. The proof of B3.2 equation (2) works unchanged over this ring. Its only matrix-inversion criterion is invertibility after residue reduction, and its nilpotence calculation uses characteristic two.

For $0\le j<m$ let
\[
                 P_j=\frac1m\sum_{i=0}^{m-1}\omega^{-ij}B^i.
\]
Geometric sums give orthogonal idempotents adding to 1 with $B=\sum_j\omega^jP_j$. The matrices $MP_j$ are idempotent and commute with $T$. Since $B$ permutes the fixed basis indices of $T$ among themselves, $P_j$ preserves that coordinate submodule. Thus the fixed-row and fixed-column block of $MP_j$ still reduces to zero. B3.2 gives $\operatorname{tr}(TMP_j)=0$ for every $j$. Taking the indicated linear combination proves (1).

## 2. Odd normal subgroups of involution centralizers

Take $b=\sum_{|g|\ {\rm odd}}g$ and the central idempotent $e=h_0(b)$ of B3.2 at $p=2$, using its interpolation polynomial $h_0$ with $h_0(0)=0$. Let $\mathcal B$ be the ordinary irreducibles of $G$ on which $e$ acts as one. It contains the trivial character, since odd-order elements other than the identity occur in distinct inverse pairs.

Let $w$ be any involution, $C=C_G(w)$ and $K\triangleleft C$ any odd-order subgroup. Write $f=|K|^{-1}\sum_{k\in K}k$. We claim
\[
      \chi(wk)=\chi(w)\qquad(\chi\in\mathcal B,\ k\in K). \tag{2}
\]
No normal-complement hypothesis on $C$ is needed.

Write $\pi$ for the map that reduces modulo two and keeps the indices in $C$, on elements invariant under conjugation by $w$. It is multiplicative by the orbit argument of B3.2. The odd-order elements of $C$ form a union of $K$-cosets. Indeed an element has odd order if and only if its image in $C/K$ does, by the odd order of $K$. Therefore $\pi(b)\bar f=\pi(b)$ and, by the zero constant term, $\pi(e)(1-\bar f)=0$.

On the group basis take $T$ to be conjugation by $w$, $B$ conjugation by $k$, and
\[
                  M=L_{e(1-f)}R_{\mathrm{mult},1-f}.
\]
This idempotent commutes with both permutations. Its fixed block for $T$ reduces to zero, since for input $c\in C$ the retained output is $\pi(e)(1-\bar f)c(1-\bar f)=0$. Equation (1) and the left-right trace calculation of B3.2 give
\[
             0=\sum_{\chi\in\mathcal B}
                        |\chi(wk)-\chi(wf)|^2.
\]
Here $kf=f$, and the cyclotomic sum-of-squares test of B3.2 applies. Taking first an arbitrary $k$ and then $k=1$ gives (2).

There is also a useful orthogonality identity for this exact selection. For nonconjugate $2$-elements $u,v$ the permutation $s\mapsto usv^{-1}$ has 2-power order and no fixed index. With $M=L_e$ the trace argument gives
\[
            \sum_{\chi\in\mathcal B}\chi(u)\chi(v^{-1})=0. \tag{3}
\]
This includes $v=1$. No identification of $\mathcal B$ with a named block is used.

## 3. The induction argument

Call an involution isolated when it commutes with no distinct conjugate. Two elementary facts about involutions $a,b$ will be used repeatedly. For $z=ab$ one has $aza=z^{-1}$. Conjugating $a$ by $z^k$ gives $az^{2k}$. Hence if $|z|$ is odd, $a,b$ are conjugate in their generated group. If $a,b$ are conjugate in $G$ and $a$ is isolated, $|z|$ must be odd. Otherwise $w=z^{|z|/2}$ is a nontrivial involution commuting with $a,b$. The element $aw$ commutes with $a$, differs from it, and is conjugate to $a$ or $b$ according as $|z|/2$ is even or odd, a contradiction. Thus isolation of $t$ is equivalent to odd order of $tt^g$ for every $g$. In particular it passes both to subgroups containing $t$ and to quotients in which the image of $t$ is nonidentity.

Suppose the theorem holds for all smaller sections needed below. Write $O(H)$ for the largest normal odd-order subgroup of a finite group $H$. It exists because products of normal odd-order subgroups are normal and have odd order. It is characteristic.

* If a proper normal $H$ contains $t$, then $t,t^g\in H$ are conjugate within $H$ by the odd-order product criterion. Induction in $H$ gives $t^g t\in O(H)$ for every $g$. This subgroup is normal in $G$.
* If $G$ has a nontrivial normal odd-order subgroup $N$, apply induction to $G/N$. The preimage of the resulting normal odd-order subgroup still has odd order.
* If $G$ has a central involution $w$, the case $w=t$ is done. Otherwise use induction on $G/\langle w\rangle$ and let $L$ be the preimage of its normal odd-order subgroup. Then $\langle w\rangle$ is a Sylow 2-subgroup of $L$ and is central. The §4 transfer argument supplies a characteristic normal odd complement containing every odd-order element of $L$. All the $t^g t$ lie in $L$ and have odd order, so this complement works.

We may therefore assume that $G$ has no central involution or nontrivial normal odd-order subgroup, and that $t$ lies in no proper normal subgroup.

Choose a Sylow 2-subgroup $P$ containing $t$. The involution $t$ is central in $P$, since distinct conjugates in $P$ would have a product of both odd and 2-power order. If $P$ has no other involution, then all involutions of $G$ are conjugate to $t$. Every nontrivial proper normal subgroup would have even order and contain one, an impossibility. The resulting simple group cannot be abelian because $t$ is not central, so [B3.1](RankOne.md) rules this case out.

Take another involution $s\in P$. Both $s$ and $ts$ commute with $t$, are nonidentity and are not conjugate to $t$. We prove the constancy
\[
          \chi(t's')=\chi(ts)
          \qquad (t'\in t^G,\ s'\in s^G,\ \chi\in\mathcal B). \tag{4}
\]
By conjugation take $t'=t$ and write $y=s'$. Since $t,y$ are not conjugate, $z=ty$ has even order $2l$. The involution $w=z^l$ commutes with $t,y$, so both belong to $C=C_G(w)$, a proper subgroup since $G$ has no central involution. Induction gives $tO(C)\in Z(C/O(C))$, hence $z^2\in O(C)$. In particular $l$ is odd, and $k=wz=z^{l+1}\in O(C)$. Equation (2) gives $\chi(ty)=\chi(wk)=\chi(w)$.

Set $u=tw$. The element $u$ commutes with $t$, and $uy=k$ has odd order, so $u$ is conjugate to $y$ and hence to $s$. To check that $u$ is a nontrivial involution, $u^2=1$ and $u=1$ would make $k=y$ of order two. Finally, conjugate elements $s,u$ in $C_G(t)$ are conjugate there. If $s^g=u$, then $t^g,t$ both centralize $u$ and have an odd-order product. A conjugator within their generated group sends $t^g$ to $t$ and centralizes $u$. Adjusting $g$ by it proves the assertion. Therefore $w=tu$ is conjugate to $ts$, yielding (4).

## 4. Two class-sum equations

Fix $\chi\in\mathcal B$ of degree $d$. Multiply the class sums of $t$ and $s$ and evaluate the trace using (4). Since each class sum acts by its cardinality times the character ratio, one obtains
\[
              \chi(t)\chi(s)=d\chi(ts).
\]
Repeat (4) with $ts$ in place of $s$, giving $\chi(t)\chi(ts)=d\chi(s)$. If $\chi(s)\ne0$ then $\chi(t)=\pm d$. The value $d$ forces $t$ to act as the identity by its eigenvalues $\pm1$. The kernel would then contain $t$ and so equal $G$, giving the trivial character.

Apply (3) to $(u,v)=(s,1)$ and $(s,t)$ and add. This gives
\[
                0=\sum_{\chi\in\mathcal B}
                           \chi(s)\big(\chi(1)+\chi(t)\big).
\]
Every nonprincipal summand is zero. The trivial summand is two, a contradiction. This finishes the induction.

## 5. Arithmetic and the rank-two interface

To make induction explicit, fix the root table of order $n$ and enumerate the section list of v2 §6. On every quotient of order at most $j$, test the theorem for all involutions by masks for normal subgroups and table checks of their orders and commutators. This is a primitive recursive predicate, since there are at most $2^n$ masks for each quotient. The induction steps use only proper subgroups and proper quotient tables. Each is pulled back to an earlier entry as in §6, including quotients by a nontrivial subgroup of the entire current group. Increasing $j$ through $n$ proves the assertion on the root table. No induction over an unrestricted class of finite groups occurs.

The only added coefficient calculation in (1) uses $m$ dividing $|G|$ for conjugation by an odd-order group element. The factors of $\Phi_m\bmod2$ are found by degree-bounded trial division. A projection on a character is represented by matrices of size at most $n$, with the residue denominator condition maintained by field arithmetic. In building $P_j$ one may use the known odd order of the group element as a common period. All operations use the finite traces of v2 §2.

**Consequence for B3 and other branches.** In a nonabelian simple group any involution has a distinct commuting conjugate. If $t\in Z(P)$ for a Sylow 2-subgroup $P$, conjugate that distinct commuting involution into $P$ inside $C_G(t)$. It remains distinct from $t$. Thus the [source movement statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/CentralMovement.lean) holds without a further classification input.
