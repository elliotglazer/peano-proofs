# B3.12 · Dihedral fusion and the involution index

Let $G$ be finite with Sylow subgroup
\[
          S=\langle a,x\rangle,\quad |a|=L=2^n\ge4,
          \quad x^2=1,\quad a^x=a^{-1}.
\]
Thus $S$ is dihedral of order $2L$. Put $A=\langle a\rangle$ and $t=a^{L/2}$. We derive a quantitative form of the [Bender–Glauberman Theorem A](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremA.lean) bound for these groups, using [B3.2](SectionAverages.md) and the small column calculation in [B3.7](TorusRecognition.md). It will also exclude any proper overgroup of the involution centralizer with a single involution class. No odd-order solvability is needed here.

## 1. Fusion

Every conjugation between subgroups of $S$ is a composite of restrictions of conjugations by $S$ and automorphisms induced on four-groups by their normalizers in $G$. Indeed use downward induction on the order of the source subgroup $Q$. Choose $Q$ among its $G$-conjugates in $S$ to maximize $|N_S(Q)|$. Then $N_S(Q)$ is Sylow in $N_G(Q)$. To see this choose a Sylow subgroup of $N_G(Q)$ containing $N_S(Q)$ and move it into $S$. The transported normalizer in $S$ can be no larger. Given a map between two conjugate subgroups, transport both to such a $Q$. The transporters may be adjusted on the right by $N_G(Q)$ to carry the respective normalizers in $S$ into $N_S(Q)$. For proper subgroups the normalizers are larger, so the adjusted maps are controlled by induction. This leaves just the automorphisms of $Q$ from $N_G(Q)$.

Every subgroup of $S$ is cyclic or dihedral, and apart from a four-group its automorphism group has 2-power order. In the nonabelian dihedral case this follows by choosing the image of a rotation generator in the characteristic cyclic subgroup, and the image of a reflection outside it. Thus all automorphisms under consideration for those $Q$ already come from $N_S(Q)$ by the Sylow property. This also proves the starting case $Q=S$, and proves the assertion.

If $G$ has a central involution then $t$ is central, since it is the only involution of $Z(S)$. Every four-group of $S$ contains $t$, so the automorphisms just considered have 2-power order even for four-groups. Thus $S$ controls fusion. Transfer to $S/S'$ restricts to the $[G:S]$-power map there. Indeed the product contributed by an orbit of a source element on cosets is a conjugate in $S$ of its orbit-length power, unchanged modulo $S'$. Since the index is odd this is surjective and the kernel has cyclic Sylow subgroup $S'$. The cyclic Sylow transfer argument gives that kernel a normal odd complement, characteristic there, hence normal in $G$. This proves existence of a normal odd complement. The same conclusion holds for cyclic Sylow or Sylow order four with central involution by their elementary transfer arguments.

For simple nonabelian $G$, the induced normalizer action on **each** four-group $V\le S$ is the full symmetric group on its three involutions. Indeed $V=\langle t,s\rangle$ for a reflection $s$. Its normalizer in $S$ interchanges $s,ts$ by the rotation of order four. The four-groups of this form have two $S$-orbits, according as $s=a^j x$ has $j$ even or odd. If on one orbit the full action is missing, the projection from $S/S'$ to the coordinate of this reflection class in the basis $x S',ax S'$ respects every fusion map above. The central involution maps to zero and so does the entire other class. Transfer followed by this projection gives a nontrivial homomorphism to $C_2$ by the same coset calculation, impossible.

In particular all involutions of simple $G$ are conjugate. Also for any reflection $s$ there is an involution in $N_G(\langle t,s\rangle)$ interchanging $t$ and $s$. Indeed the transposition realized by an order-four rotation may be multiplied by $s$ to give an involution with the same action, and the transpositions are conjugate under the full induced action.

## 2. The principal columns

For this section assume just that $G$ has one class of involutions. Write
\[
 H=C_G(t)=U\rtimes S,\quad U=O(H),\quad r=[G:H],\quad
 m_0=[U:C_U(x)],\quad m_1=[U:C_U(ax)],
\]
\[
 k=L(m_0+m_1)/2,\qquad l=L(m_0-m_1)/2 .
\]
The decomposition of $H$ follows from §1. For a nontrivial linear character $\lambda$ of $A$ take the virtual character
\[
                    X_\lambda=\operatorname{Ind}_{UA}^G(\lambda-1)
\]
using inflation through $U$. Its support is contained in the conjugates of $UA\setminus U$. Every element of $UA\setminus U$ has involution part $t$. Indeed its image in $A$ is nonidentity, the kernel is odd, and $Ut$ has just one involution. Thus conjugators between elements of this set lie in $H$. Its $r$ translates by conjugation are disjoint and
\[
             X_\lambda(a^j v)=\lambda(a^j)+\overline{\lambda(a^j)}-2
                    \qquad(1\le j<L,\ v\in U).
\]
In particular $X_\lambda=X_{\bar\lambda}$. Index the nontrivial inverse pairs by $i>0$ and the order-two character by $i=0$. Then
\[
              \langle X_i,X_j\rangle=2+[i=j]+[i=j=0].
\]
Each principal coefficient is $-1$. As in B3.7 §2 the shape is
\[
           X_i=-1+\alpha+\beta_i\ (i>0),\qquad
           X_0=-1+\alpha+\gamma+\eta,                         \tag{1}
\]
where the named characters are signed nonprincipal irreducibles with distinct underlying characters. Only the cases $L=4$ and $L\ge8$ occur, so the entire shape argument there uses just the displayed Gram matrix and the vanishing at 1.

On the $U$-fixed space, restricted to $A$, the coefficient of any irreducible $\chi$ in $X_\lambda$ is the difference of the multiplicities of $\lambda$ and the trivial character. Thus (1) determines the values on $A\setminus\{1\}$ of all these fixed-space characters. They are, in order, $-1,\lambda_i+\bar\lambda_i,\lambda_0,\lambda_0$, since the only ambiguity is a multiple of the regular character. In particular at $t$ they are all nonzero. By B3.2 for $t$ with complement $U$, each nonzero fixed-space value at $t$ is exactly the value of the corresponding signed character itself at $t$. Therefore
\[
   \alpha(t)=-1,\quad \beta_i(t)^2=4,\quad
   \gamma(t)=\eta(t)=1 .
\]
The last equality uses $4\mid L$. Write $a_1,b,c,d$ for the respective signed degrees, where $b$ does not depend on $i$. Then
\[
              b=1-a_1=c+d,\qquad a_1\equiv-1,\quad c,d\equiv1
                                                 \pmod4 .     \tag{2}
\]
The congruences follow by restricting to a four-group whose three involutions have equal character values.

## 3. Two class products

A product of involutions in $a^jU$ with $1\le j<L$ is inverted by either factor. Hence both factors centralize $t$. Their images in $H/U$ must be reflections, since the only other involution is $t$. For a given reflection $s\in S$ the involutions in $sU$ are its $U$-conjugates by Sylow conjugacy in $U\langle s\rangle$. Thus they number $m_0$ or $m_1$ according to the reflection class. For each first reflection the second is determined modulo $U$ by the target $a^jU$. The number of ordered pairs with product in this coset is therefore
\[
 \begin{cases}
 L(m_0^2+m_1^2)/2&j\ \text{even},\\
 L m_0m_1&j\ \text{odd}.
 \end{cases}
\]
Equivalently the count is $(k^2+(-1)^j l^2)/L$.

Take the trace in $X_i$ of the square of the sum of all $r$ involutions and divide by $r^2$. Each signed irreducible $\chi$ contributes $\chi(t)^2/\chi(1)$. Counting instead by the $r$ choices of the involution part of a product and using the displayed formula for $X_i$ gives
\[
 \frac1{Lr}\sum_{j=0}^{L-1}
        (k^2+(-1)^j l^2)
        (\lambda_i(a^j)+\overline{\lambda_i(a^j)}-2)
        =-\frac2r(k^2-[i=0]l^2) .
\]
The inserted $j=0$ term vanishes. Substituting (1)–(2) proves
\[
 \boxed{\quad
 z=\frac{2k^2}{r}=1-\frac1{a_1}-\frac4b
     =\frac{(a_1+1)^2}{a_1(a_1-1)},\qquad
 \frac{2l^2}{r}=\frac1c+\frac1d-\frac4b
     =\frac{(c-d)^2}{bcd}.\quad}                              \tag{3}
\]
In particular $a_1\ne-1$, so either $a_1\le-5$ or $a_1\ge3$. In the negative range the expression for $z$ increases from $8/15$ toward 1 as $|a_1|$ increases. In the positive range it decreases from $8/3$ toward 1. Both comparisons follow by writing $z=(1+1/a_1)^2/(1-1/a_1)$. Thus
\[
                       8/15\le 2k^2/r\le8/3 .                 \tag{4}
\]
Writing $a_1=2e-1$ gives
\[
                     r=(k/e)^2(2e-1)(e-1).                    \tag{5}
\]
In particular $e\mid k$ since $e$ is coprime to both final factors. Also $e$ is even by (2), and $k/e$ is odd by oddness of $r$. If $l=0$ then $c=d=1-e$. If $l\ne0$, division in (3) shows $-a_1/(cd)$ is a rational square.

## 4. No overgroup with one involution class

Return to simple $G$. Suppose $H\le M<G$ and all involutions of $M$ are conjugate in $M$. Its $t$-centralizer and $k$ are unchanged, so (4) applied to $G$ and $M$ gives $[G:M]\le5$. If $M\cap M^g$ contains an involution, conjugate that involution to $t$ in the two groups to see that $g$ can be adjusted on both sides by members of $M$ to centralize $t$. Hence $g\in M$. Thus $S$ acts freely on all nonbase cosets and $[G:M]\equiv1\bmod 2L$. Since $2L\ge8$ this is impossible.

In particular $G$ admits no strongly embedded subgroup. Such a subgroup contains a Sylow 2-subgroup after conjugation by the 2-group normalizer condition, hence contains $H$ and the normalizers of the four-groups in $S$. Section 1 then gives conjugacy of its involutions. This argument needs no B2.

The finite character-induction sums here involve subgroups with explicit coset lists, and the transfer calculation uses powers of order at most the group order. Downward fusion induction involves maps of subgroups in one fixed Sylow group. With the bounds of B3.2 and B3.7 these are primitive recursive finite-table calculations in the sense of [v2 §§2, 4 and 27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).
