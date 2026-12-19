# B3.11 · Recognition with a Sylow four-group

**Theorem.** Assume B1. A finite nonabelian simple group with elementary abelian Sylow 2-subgroup of order four is $\operatorname{PSL}_2(q)$ for an odd prime power $q\ge5$ with $q\equiv3,5\bmod8$. In particular it has a catalogue witness by [B3](B3.md).

This closes the order-four branch at paper level, using [B3.7](TorusRecognition.md), [B3.8](KleinFour.md), [B3.9](OddFusion.md) and [B3.10](KleinReduction.md). We do not assume a catalogue theorem for smaller groups. We induct on the order of a group of this Sylow type, and use the conclusion only for a smaller simple group of the same type. The proof below is a specialization of the second case of Gorenstein–Walter. The [source trichotomy](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section4/SecondCaseLinearOmegaTrichotomy.lean) shortens here because $U=[U,u]$. Sections 5–7 count paths in a graph in place of the more general [indexed counting argument of the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section4/SecondCaseLinearContradictionDataCore.lean).

## 1. The smaller linear group

Here are elementary details of the model facts used in the proof. Let $D_0=\operatorname{PSL}_2(q)$, $q=\ell^f\ge5$ odd, with Sylow order four. Then $q\equiv3,5\bmod8$ by the order $q(q^2-1)/2$. Set
\[
       \delta\in\{1,-1\},\quad q-\delta\equiv4\bmod8,\qquad
       k=(q-\delta)/4,\qquad R=q(q+\delta)/2 .
\]
On the projective line, $D_0$ is exactly the projective linear transformations with square determinant. Its order follows by counting the two columns and dividing out the scalar centre. Translations form the Sylow $\ell$-subgroup fixing infinity, with normalizer the affine group of translations and square multipliers. Each conjugate fixes a unique point, giving exactly $q+1$ such Sylow subgroups. Every nonidentity element either is unipotent of order $\ell$ with one fixed point or has distinct eigenlines over the field of order $q^2$. In the latter case the eigenlines are rational or are exchanged by Frobenius. These assertions follow directly from the characteristic polynomial of a two-by-two matrix.

The stabilizer fixing each line of a distinct pair of either kind is cyclic of order $(q-1)/2$ or $(q+1)/2$ in $D_0$. For a rational pair use diagonal matrices modulo scalars. For a conjugate pair identify the underlying two-space with $\mathbb F_{q^2}$ by the irreducible quadratic algebra. The maps fixing each eigenline are the multiplications by extension-field units modulo base-field units, of determinant the field norm. The norm is onto by cyclicity. In either case exactly half have square determinant. The pair stabilizer has twice the order and acts by inversion on this cyclic group, called the torus. Indeed swapping is realized in the projective linear group by exchanging coordinates or by Frobenius. Multiplying by an element fixing the lines adjusts the square class. Every swap squares to a scalar in eigenline coordinates and gives a projective involution.

A nonidentity semisimple element of odd order has centralizer the torus, since swapping the two lines inverts it. An involution $t$ has centralizer the whole pair stabilizer, since it is the unique involution of the torus. Thus $C_{D_0}(t)$ is dihedral of order $4k$, written $K P$ with $K$ cyclic of odd order $k$ and $P=\langle t,u\rangle$ a four-group. The element $u$ inverts $K$. There are $R$ involutions since all of them are conjugate by the Sylow fusion of B3.3 §1 for a simple group. Here and below the models in use are simple by the induction hypothesis on the given section. For every odd prime $p\mid k$, the subgroups of order $p$ are in bijection with these involutions. Indeed each such subgroup determines its torus by centralizing a generator, and the torus determines its unique involution. Conversely the involution determines its even torus by its eigenlines, and that torus has one subgroup of order $p$.

**Odd central extensions.** If $D$ is perfect with odd centre $Z$ and $D/Z=D_0$, then $Z=1$. For an odd prime $a\mid |Z|$ take a Sylow $a$-subgroup $T$ of $D$. Transfer into $T/T'$ sends any $z\in Z\cap T$ to $z^{[D:T]}T'$, since $z$ is central. Hence $Z\cap T\le T'$. If $a\ne\ell$, the quotient $T/(Z\cap T)$ is cyclic by the torus orders, as only one of the two torus orders is divisible by $a$ and it contains the full $a$-part. This would give $T'=1$.

For $a=\ell$, the quotient is the additive group of the field and $T'$ is central. Commutation gives an alternating $\mathbb F_\ell$-bilinear pairing from that additive group to the elements killed by $\ell$ in $Z\cap T$. It is invariant under square multipliers. Indeed the normalizer downstairs lifts to the normalizer of $T$, since the full preimage of the translation group is $TZ$ with unique Sylow $\ell$-subgroup $T$. Write $\xi$ for a generator of the squares. The eigenvalues of multiplication by $\xi$ over the field of order $q$ are $\xi^{\ell^i}$, $0\le i<f$, with repetitions allowed. This follows by splitting its minimal polynomial and using copies of the subfield it generates. A nonzero pairing on two eigenvectors would require
\[
                  (q-1)/2\ \mid\ \ell^i+\ell^j,\qquad i<j .
\]
For $f=1$ there is no pair. Otherwise $q>9$ by the Sylow condition and the sum is at most $4q/9<(q-1)/2$. The pairing vanishes. Again $T'=1$, a contradiction.

**Odd automorphisms fixing $P$.** Every automorphism of $D_0$ is projective semilinear. To see this, permute the Sylow $\ell$-subgroups identified above with the projective line. This realizes the automorphism by permutation conjugation because the action of $D_0$ is faithful. Composing with a projective linear transformation, arrange that infinity, zero and one are fixed. This uses the fractional linear map matching any ordered triple of distinct points. The resulting permutation $h$ normalizes translations, hence is additive, and normalizes the square multipliers. Thus $h(ab)=h(a)h(b)$ for all square $a$ by evaluating the corresponding multiplier at one. Each field element is a sum of two squares, since the set of squares including zero has size $(q+1)/2$. Additivity now gives multiplicativity everywhere, proving the assertion. Field automorphisms are Frobenius powers, as is seen on a generator of the field's unit group.

Inside the projective linear group the pointwise centralizer of $P$ equals $P$. In the eigenlines of $t$, a transformation centralizing it preserves the unordered pair, and after multiplication by $u$ if necessary is diagonal. Centralizing $u$ then requires the diagonal ratio to equal its inverse. Consequently an odd cyclic group of automorphisms fixing $P$ pointwise injects into the field automorphism group.

We need a small strengthening. If a $p$-element of $\operatorname{Aut}(D_0)$, $p$ odd, fixes $P$ pointwise and centralizes the $p'$-part of $K$, then it is trivial. Otherwise take a power of order $p$. Its field automorphism has order $p$ by the preceding paragraph, so $q=a^p$ and a further power acts on field scalars as the $a$-power map. On the torus of $t$ the automorphism raises eigenvalue ratios to the power $a$ or $-a$ since it permutes the two eigenlines. Thus the $p'$-part $k_{p'}$ divides $a-1$ or $a+1$.

If $p\nmid k$, then $k\ge(a^p-1)/4>a+1$ for $a,p\ge3$. Otherwise $p\mid a-\delta$ by reduction modulo $p$, and $a-\delta$ is a multiple of four since $a^p\equiv a\bmod8$. In particular $a\ge11$. The quotient $(a^p-\delta)/(a-\delta)$ has $p$-part exactly $p$ by expanding at $\delta$ modulo $p^2$ after division. Hence
\[
          k_{p'}\ge\frac{a^p-\delta}{p(a-\delta)}
                   \ge\frac{a^3-1}{3(a+1)}>a+1.
\]
For the second inequality $(a^j-1)/j$ increases for $j\ge1$, and the last follows by expansion for $a\ge11$. This proves the strengthening.

## 2. Choosing a maximal subgroup with a component

Let $G$ be a smallest counterexample, and use $P=\langle t,u\rangle$, $H=C_G(t)$, $U=O(H)$, $B=C_U(u)$, $I=\{x\in U:x^u=x^{-1}\}$, $m=|I|$, $r=[G:H]$ as in B3.10. The case $A_5\simeq\operatorname{PSL}_2(5)$ is settled, so $H$ is maximal and no strongly embedded subgroup exists. Set
\[
                       F_0=C_{F(U)}(u)\le B .
\]
By B3.10 there is a maximal subgroup $M$ containing $P$ with non-self-centralizing Fitting subgroup and $F_0\cap M\ne1$. Indeed the subgroup there contains the nontrivial fixed $p$-group $X$, and $O_p(U)$ is contained in $F(U)$. Among all such maximal subgroups choose $M$ with the order of the subgroup $D$ generated by its involutions as large as possible.

By B3.10 §2, $D$ is perfect, $Z(D)=D\cap O(M)$ has odd order and $D/Z(D)$ is simple of this Sylow type. By induction it is one of the groups of §1, and by the odd extension argument $D$ itself is that group. Write $q,\ell,\delta,k,R,K$ for its parameters and odd torus subgroup at $t$. In particular $K\le U$ because all odd-order elements of $H$ lie in $U$. We have
\[
                  C_M(D)=O(M),\qquad N_G(D)=M.
\]
Indeed $D$ centralizes $O(M)$, and its centralizer has odd order since it meets $D$ trivially and $D$ contains a Sylow 2-subgroup. The normalizer assertion follows from maximality and simplicity.

We claim $F_0\cap M\le O(M)$. A $p$-element $x$ of $F_0\cap M$ lies in $O_p(U)$ and centralizes $P$. Since $D$ is normal in $M$, $x$ normalizes $K$, the odd subgroup of $C_D(t)$. It centralizes the $p'$-part of $K$ since the commutator lies both there and in $O_p(U)$. Section 1 gives $[x,D]=1$. Taking prime-power parts proves the claim.

For every $1\ne Z\le F_0\cap M$ we now have
\[
                            N_G(Z)\le M .                      \tag{1}
\]
In fact take a maximal $M'$ containing $N_G(Z)$. Then $D\le C_G(Z)\le M'$. If $F(M')$ were self-centralizing, apply B3.10 §3 from $H$ to $M'$ via $Z\le F(H)=\langle t\rangle\times F(U)$. The prime cores of $M'$ for primes in $|F(H)|$ lie in $H$, since $|F(H)|$ has at least two prime divisors. The other prime cores meet $H$ trivially and are abelian inverted by $t$. Hence $t$ acts centrally in $\operatorname{Aut}(F(M'))$, so $[M',t]\le F(M')$. This is impossible since $[D,t]=D$ by simplicity. Indeed the commutators with $t$ generate a normal subgroup of $D$ by the product identity for commutators.

Therefore $M'$ is among our choices, since it contains $D$ and $Z$. Its involutions generate $D'\ge D$, and maximality of the chosen order gives $D'=D$. Thus $M'=N_G(D)=M$, proving (1).

The nilpotent group $F_0$ is contained in $M$. Otherwise the normalizer in $F_0$ of $F_0\cap M$ would be strictly larger than $F_0\cap M$, contradicting (1). So $F_0\le O(M)$ and (1) holds for all its nontrivial subgroups. Also $B\le N_G(F_0)\le M$. Since $D$ has the full cyclic action of order three on the involutions of $P$ by B3.3 §1,
\[
   N_G(P)=N_D(P)B\le M,\qquad M=DB,\qquad U\cap M=K B .        \tag{2}
\]
For the middle assertion adjust any member of $M$ by one of $D$ to normalize $P$ using Sylow conjugacy in the normal subgroup $D$. The last follows by taking centralizers of $t$ and then odd parts. The product $KB$ has $K$ normal and $K\cap B=1$ by inversion. The elements of $KB$ inverted by $u$ are exactly $K$, since $u$ centralizes the odd quotient by $K$.

In particular $N_D(P)$ centralizes $B$. Its commutator with $B$ lies in $D\cap B=1$, since $B$ is characteristic in $C_G(P)$ and $C_D(P)=P$. The permutation $\alpha$ of B3.8 §4 can thus be taken trivial. B3.8 §5 now gives $B\le U'$ **without** needing coprimality, since only the fixed-label case occurs. Consequently
\[
                        U=[U,u]=\langle I\rangle .            \tag{3}
\]
Indeed $\langle I\rangle$ is the normal subgroup of $U$ generated by the commutators with $u$, and $U=B I$ as a product of sets. The quotient is therefore perfect and vanishes by B1.

## 3. Two lines over an odd field

Fix an odd prime $p$ with $1\ne X=C_A(u)<A$, where $A=O_p(U)$, as provided by B3.10. Put $J=A\cap K$. From (1)–(2) we obtain
\[
        N_A(X)=A\cap M=X\times J,\qquad
        N_U(X)=U\cap M,\qquad [U:N_U(X)]=d=m/k>1 .          \tag{4}
\]
Indeed $X\le F_0$ is centralized by $D$ and normalized by $B$. Each element of $A\cap M$ decomposes into a $u$-fixed part and an inverted part inside that group by the fibre calculation of B3.8 §1. They lie in $X$ and $J$ respectively. The index is greater than one since otherwise $H=UP\le M$, contrary to maximality of $H$ and $D\le M$. The $p$-group normalizer condition for $X<A$ gives $J\ne1$. Thus $p\mid k$ and $q\ge4p-1\ge11$.

Distinct $U$-conjugates of $X$ are disjoint away from one. If $1\ne z\in X\cap X^a$ for $a\in U$, then $D^a\le C_G(z)\le M$ by (1). Since $D^a$ is generated by involutions, $D^a\le D$, so equality holds and $a\in M$. Thus $X^a=X$.

We next see that $X$ is cyclic. If $A\le M$, choose $a\in U\setminus M$. Then $X^a\le A=X\times J$ since $A$ is normal in $U$. Otherwise choose $a\in N_A(X\times J)\setminus(X\times J)$, possible by (4) and the normalizer condition. Again $X^a\le X\times J$ and $a\notin M$. In both cases $X^a$ injects into the cyclic group $J$ by projection, proving cyclicity.

Let $L$ and $L_0$ be the unique subgroups of order $p$ of $X$ and $J$ respectively. Write
\[
          E=L\times L_0,\qquad
          p_0=[N_U(E):N_U(L)] .
\]
Here $N_G(L)=M$ by (1), $M=DB$ and cyclicity of $X$. Thus $N_U(L)=N_U(X)$, which normalizes $E$ because it normalizes $A\cap M$ and $E$ is precisely its subgroup killed by $p$. There are $p+1$ lines in $E$ (a line means a subgroup of order $p$). The $N_U(E)$-orbit of $L$ has odd length $p_0$, and $u$ permutes this orbit. It fixes $L$, and the only other invariant line in $E$ is $L_0$, because its two eigenvalues are distinct. Thus $L_0$ lies outside the orbit and $p_0\le p$.

## 4. Bounding the index and identifying the orbit

We prove
\[
               3\le p_0\le p,\qquad d\le p\,p_0 .            \tag{5}
\]
If $A\le M$, then $E$ is characteristic in $A$ and normal in $U$, so $p_0=d>1$. Assume $A\not\le M$. The centre $Z=Z(A)$ lies in $X\times J$, and $Z\cap X=1$ since otherwise the central subgroup $Z\cap X$ gives $A\le M$ by (1). As $u$ acts on $Z$ without nontrivial fixed points, $Z$ lies in $J$, so it is cyclic and contains $L_0$.

Let $Z_2$ be the preimage in $A$ of $Z(A/Z)$. Then $L\le Z_2$. Otherwise the $u$-fixed subgroup $Z_2\cap X$ is trivial by cyclicity of $X$. Thus $u$ acts by inversion on the abelian group $Z_2$. It follows that $I$ centralizes $Z_2$, since conjugating the action of any $x\in I$ by inversion leaves it fixed and also inverts it. By (3) we would have $Z_2\le Z$, impossible because $A>Z$.

The set $Q$ of elements killed by $p$ in $Z_2$ is a characteristic subgroup of $A$. Indeed $Z_2$ has class at most two, and for elements of order $p$ their commutator has order dividing $p$, so the product has order dividing $p$ by the power formula and oddness of $p$. Thus $E\le Q$. Moreover $[Q,A]\le L_0$ by centrality of these commutators and the same exponent argument. In particular $Q$ normalizes $E$. We have $C_Q(L)=E$, since $C_A(L)\le A\cap M=X\times J$. Therefore the map $Q\to L_0$ given by commuting with a generator of $L$ has kernel $E$, so $[Q:E]\le p$.

If $Q=E$, the same conclusion $p_0=d$ as before applies. Otherwise $|Q|=p^3$ and $Q$ gives $p$ conjugates of $L$ in $E$, so $p_0=p$. The $U$-conjugates of $E$ are planes in $Q$ through $L_0$, since $L_0$ is characteristic in $Z$. There are at most $p+1$ such planes by the elementary abelian quotient $Q/L_0$ of order $p^2$. Oddness yields $[U:N_U(E)]\le p$. This proves (5).

Finally **all** $G$-conjugates of $L$ in $E$ are in its $N_U(E)$-orbit. Suppose $L^g\le E$. Then $t\in C_G(L^g)\le M^g$, so $t^{g^{-1}}$ is an involution of $M$. All involutions of $M$ are conjugate in $D$. Adjusting $g$ on the left by $M=N_G(L)$ therefore gives $L^g=L^a$ for some $a\in H$. We have $E\le C_G(L^a)\cap A\le M^a\cap A=(X\times J)^a$, hence $E=E^a$ by taking elements killed by $p$. Since $H=PU$ and $P$ normalizes both $E$ and $L$, the assertion follows.

## 5. The commuting configurations

Use as vertices the conjugates of $L$ in $G$. For a vertex $V=L^g$ put
\[
              M_V=M^g=N_G(V),\quad D_V=D^g,\quad
              W_V=V\times D_V.
\]
These depend only on the vertex, since $D$ is normal in $M$. Say $Y$ is a neighbor of $V$ if $Y\ne V$ and $Y\le W_V$. We check that this defines an undirected graph of degree
\[
                             n=(p_0-1)R.                       \tag{6}
\]
For $V=L$ a neighbor projects onto a subgroup of order $p$ in $D$, so lies in $L\times L_0^a=E^a$ for some $a\in D$ by §1 and Sylow conjugacy. Here $D$ centralizes $L$. In each such plane there are exactly $p_0-1$ choices by §4. None projects trivially onto $L$ since $L_0$ was excluded. There are $R$ different planes, with pairwise intersection $L$, proving (6).

Each such plane is a conjugate of $E$ carrying $L$ to the chosen neighbor $V'$ by §4, followed by conjugation by $a$. Consequently it is contained also in $W_{V'}$, and $L$ is a neighbor of $V'$. This proves symmetry by conjugation. For any two neighbors in the sense of an edge, $V$ and $Y$, we have
\[
              W_V\cap M_Y=N_{W_V}(Y)=V\times T,              \tag{7}
\]
where $T$ is the even cyclic torus of $D_V$ centralizing the projection of $Y$. Indeed a generator of $Y$ projects nontrivially onto both factors of $W_V$. Its $V$-component is unchanged under conjugation, so an element normalizing $Y$ centralizes it. The formula follows from §1.

In particular, fixing a neighbor $V$ of $L$, precisely $p_0-1$ neighbors $Y$ of $V$ lie in $M=M_L$. By (7) they are the neighbors in the plane $VL$, since $T$ has just one order-$p$ subgroup.

## 6. Counting vertices reached in two steps

We first record a fact about a subgroup $S\le D$ containing no four-group. It has Sylow 2-subgroups of order at most two, hence is solvable by transfer and B1. If it has at least two subgroups of order $p$, it is contained in an affine point stabilizer and has a nontrivial normal subgroup of translations at that point. Moreover, in all cases it has at most $q$ subgroups of order $p$.

Indeed take a minimal nontrivial normal subgroup of $S$ when $S\ne1$. It is elementary abelian of some prime order exponent. For exponent two it has order two, so $S$ lies in an involution centralizer, with at most one subgroup of order $p$. For odd exponent different from $\ell$ it is cyclic by §1, since it centralizes any one of its own nonidentity elements and the latter has cyclic centralizer. Thus $S$ stabilizes the associated eigenline pair, again giving at most one subgroup of order $p$. In the remaining case the normal subgroup is contained in a Sylow $\ell$-subgroup of translations, whose fixed point it determines. Hence $S$ fixes that point. The affine group maps to its cyclic multiplier group with kernel of order $q$. Each subgroup of order $p\ne\ell$ projects isomorphically to the one subgroup of order $p$ there if it exists. Counting lifts of a chosen generator gives the bound $q$.

Fix a neighbor $V$ of $L$, and consider neighbors $Y$ of $V$ outside $M$. The subgroup
\[
                          S_Y=C_{W_L}(Y)
\]
contains $V$ and projects injectively into $D$. Indeed $Y$ does not centralize $L$ since $C_G(L)\le M$. Nor does $S_Y$ contain any four-group. Every four-group of $W_L$ lies in $D$ by projection onto $L$, and its centralizer in $G$ lies in $M$ by (2) and conjugacy in $D$. This would force $Y\le M$.

If $S_Y$ contains a unique subgroup of order $p$, then $V$ is determined by $L,Y$. Suppose it contains more than one. The preceding fact applied to its projection gives a nontrivial normal translation subgroup there. Its preimage in $S_Y$ lies in $D$, since it is an $\ell$-group and $W_L=L\times D$. Choose within it a nonzero minimal subgroup $Z_1$ invariant under $V$. Thus $Y$ centralizes $Z_1$. We bound the number of possible pairs $(Z_1,Y)$ for this fixed $V$.

The projection of $V$ into $D$ of order $p$ must fix the translation point. It has at most two rational fixed points. For each such point its action on the group of translations there is multiplication by a field element $\lambda$ of order $p$, as follows by putting that point at infinity. The minimal nonzero invariant subgroups of the translations are one-dimensional spaces over $\mathbb F_\ell(\lambda)$, by closure under addition and multiplication by $\lambda$. This subfield has odd size and its unit group has order divisible by $p$, so each such space has at least $2p$ nonzero elements. There are at most $(q-1)/(2p)$ choices at either point, at most $(q-1)/p$ in all.

For each choice consider $C_{W_V}(Z_1)$. It injects into $D_V$ by projection, since the action of $V$ on $Z_1$ is nontrivial. If it contained a four-group, the centralizer of that four-group would lie in $M_V$ by (2) transported to $V$. Hence $Z_1\le M_V\cap W_L$, impossible by (7) as $\ell\nmid 2kp$. The subgroup fact above gives at most $q$ choices of $Y$ inside $C_{W_V}(Z_1)$.

We have proved that among the $n$ neighbors of $V$, after discarding $p_0-1$ in $M$ and at most $q(q-1)/p$ more, each remaining $Y$ determines $V$ uniquely. Indeed any possible intermediate vertex lies in $S_Y$ by the commuting property of edges. Counting over the $n$ intermediate vertices gives
\[
    b=[G:M]\ \ge\ (p_0-1)R
           \left((p_0-1)(R-1)-q(q-1)/p\right).                \tag{8}
\]
This uses only the Sylow four-group version of the counting configuration. It avoids a general classification of subgroups of the projective linear group.

## 7. The contradiction

On the one hand $b=rd/R$ by the two indices through $H\cap M$, since $[M:H\cap M]=R$. By B3.10 §1, $r\le15m^2$. Thus
\[
 b\le \frac{15k^2}{R}\,d^3
      =\frac{15(q-\delta)^2}{8q(q+\delta)}d^3
      <3d^3\le3p^4p_0^2 .
\]
Here $q\ge11$ gives the strict inequality and (5) gives the last one.

On the other hand $R\ge (4p-1)(4p-2)/2\ge 6p^2$ for $p\ge3$, and $q(q-1)\le2R$. Since $p_0\ge3$,
\[
         1-\frac1R-\frac{2}{p(p_0-1)}>\frac12 .
\]
Consequently (8) gives $b>(p_0-1)^2R^2/2\ge8p^4p_0^2$, a contradiction. This completes the order induction.

## 8. Primitive recursive realization

For an induction inside the table calculus of [v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex), the predicate at each order tests the simple sections of the fixed root table of that order. A smaller simple section here is $D/Z(D)$ of a proper subgroup. Its field order and the induction conclusion can be tested by bounded multiplication tables and bijections, since $q\le |D/Z(D)|$. The field extensions in §1 have degree at most two over the given field, and diagonalization of the multiplier uses just that given field over its prime field. Subfields, scalars, pairings and automorphism actions are finite tables. All choices in §§2–6 are by search through elements, cosets or subgroup lists of a fixed finite group. Path counting may use triples of subgroup indices and a Boolean array of the possible endpoints. The remaining inequalities use integer products after clearing positive denominators. These bounds supply primitive recursive predicates for the new steps, in addition to the bounds in B3.7–10. This is a paper proof for the $\mathsf I\Sigma_1$ strategy and has no attached MM0 verification.
