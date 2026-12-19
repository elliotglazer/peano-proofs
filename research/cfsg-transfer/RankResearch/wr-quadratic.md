# A quadratic-action obstruction at the split defining prime

This note works in the split semidihedral problem, under the common fixed group hypothesis. It gives a Sylow subgroup with just one root direction. The argument is independent of any bound on the defining part of the global index. Its inputs are the one-cover calculation, the small ordinary character and a replacement theorem. The obstruction potentially left by a natural module for the special linear group is ruled out by two different uses of the ordinary character.

## 1. Statement and conventions

Use the setup of [the split covering theorem](ws-split.md) and [the propagation argument, Sections 1 and 2](rep-propagation.md). Put
\[
 q=p^f\equiv 3\pmod 4,\qquad q\ge 7,\qquad
 E=\langle i,j\rangle,\qquad H_b=C_G(b),\quad O_b=O_{2'}(H_b)
 \quad (b\in E^\#).
\]
Write $\pi_b:H_b\to Y_b=H_b/O_b$ for the quotient. Then $Y_b$ contains $L_b=\operatorname{SL}_2(q)$ of index two and has central involution $\pi_b(b)$. Modulo that involution it is $\operatorname{PGL}_2(q)$. A group containing $b$ covers at $b$ if the image of its centralizer of $b$ contains $L_b$. Use the following local data.
\[
 K=O_{2'}(C_G(E)),\qquad A=K\cap O_b\quad (b\in E^\#),\qquad
 K=A\rtimes T,\qquad |T|=(q-1)/2,\qquad F_0=ET .
\]
Here $A$ is a $p$-group, and $T$ a cyclic group giving the odd part of the split torus at every $b$. The other-prime arguments give these conditions in [the propagation argument](rep-propagation.md). We write $P_i$ for the $F_0$-invariant Sylow $p$-subgroup of $O_i$ through $A$.

Assume
\[
                   \pi_i(C_{H_i}(P_i))\not\ge L_i .                 \tag{1}
\]
In particular $P_i\ne1$. Among the $F_0$-invariant $p$-subgroups containing $P_i$ whose normalizer covers at $i$, take one of maximum order, denoted by $Q$. Initially $P_i$ works by the Frattini argument. Write
\[
                J=N_G(Q),\qquad B=O_{2'}(J),\qquad
                Y=Y_i,\qquad L=L_i .
\]

**Theorem.** For either root direction at $i$, let $S$ be an $F_0$-invariant Sylow $p$-subgroup of $J$ lifting that root as in Section 2. Then
\[
        d(S)=\bigcap\{D\le S:D\text{ abelian of largest order in }S\}
              \ \triangleleft J,\qquad
                         S\in\operatorname{Syl}_p(G).               \tag{2}
\]
The only letter at which $S$ has a root is $i$. In particular, in applying [the propagation lemma](rep-propagation.md) one may start with a singleton signed set.

All uses of smaller sections are in the hypotheses of the [one-cover calculation](sd-local.md), which include [two-cover exclusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md). Within this note we use the conclusion of that calculation for normalizers of odd groups. We use [the split covering theorem](ws-split.md), including its character bound before any use of defining-prime Sylow estimates.

## 2. The covering normalizer

From [the one-cover calculation, (2)](sd-local.md) we have
\[
           J=B C_J(i),\qquad C_B(i)=O_i\cap C_J(i),\qquad J/B=Y
                                                                     \tag{3}
\]
by the map on $C_J(i)$. Indeed $j\in J$ gives the outer coset. In this quotient $i$ is the central involution and the two other involutions of $E$ are noncentral. The [split covering theorem](ws-split.md) therefore gives
\[
                         C_B(b)\le O_b\qquad(b\in E^\#).            \tag{4}
\]
Here $Q\le B$ and $A\le Q$.

In fact $Q$ is Sylow in $B$. Take an $F_0$-invariant Sylow $p$-subgroup $Q_1$ of $B$ through it by [transport](sd-transport.md). Each member of $C_J(i)$ sends $Q_1$ to another $i$-invariant Sylow subgroup, conjugate to $Q_1$ by $C_B(i)$. This last assertion follows by taking an $i$-fixed point in the odd transporter coset. Thus $N_G(Q_1)$ still covers at $i$, and maximality of $|Q|$ gives equality.

The preimage of the chosen root in $J/B$ is odd and $F_0$-invariant. Transport gives $S$ there through $Q$, with $S\cap B=Q$ and $|S:Q|=q$. This is Sylow in $J$. Its $i$-fixed group maps onto the root by fixed-coset lifting. For $b\in E^\#\setminus\{i\}$, $b$ inverts that root, so $C_S(b)\le Q$, proving the singleton assertion by (4). Also $C_Q(i)=P_i$, by (4) and Sylow order.

## 3. An ordinary degree obstruction inside $B$

Let $\chi$ be the smaller ordinary character of [the split covering theorem, Section 2](ws-split.md), on a space $\mathcal V$. It is faithful and
\[
                            \chi(1)<2(q^2-1).                     \tag{5}
\]
The case $q=7$ and $O_i\ne1$ was already excluded there. The inequalities below are stated for $q\ge7$.

**Even cosets.** The character $\chi$ is constant on each coset of $B$ of even order in $J/B$. Indeed the involution power in that quotient is conjugate to the image of $i$ or $j$. After conjugating this coset once we can arrange that the involution power of every lift is $B$-conjugate to the same $b\in\{i,j\}$, by Sylow conjugacy over the odd kernel. Conjugate each lift accordingly within its coset. The resulting elements centralize $b$, have involution power $b$ and differ by elements of $C_B(b)\le O_b$. The [all-even formula](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md) at $b$ now gives the same value for all of them. No assertion that $B$ itself is contained in one of the groups $O_b$ is used here.

**Degree lemma.** Every ordinary constituent $\theta$ of $\chi|_B$ has
\[
                              \theta(1)<q .                       \tag{6}
\]
Here the central involution of $Y$ need not act trivially on the constituents.

Take a nonprincipal $\theta$, let $n=\theta(1)$, let $b_0$ be its multiplicity, and let $R\le Y$ be its stabilizer in $J/B$. By the determinant-normalized pairs and multiplicity-space argument of [semidihedral inertia, Section 2](wc-sd-inertia.md), even coset constancy gives
\[
            |R|_2\mid b_0,\qquad
            \chi(1)\ge [Y:R]n b_0
                         \ge 2q(q^2-1)n/|R|_{2'} .
\]
Indeed the central extension of $R$ from the intertwiners has odd kernel and splits on a Sylow $2$-subgroup. On it the multiplicity character vanishes off the identity, so its degree is a multiple of the subgroup order. This argument uses only the odd kernel $B$, even coset constancy, and orthogonality on $B$. Thus $|R|_{2'}>qn$.

Suppose $n\ge q$. The projective image $R_0$ of $R$ has order greater than $q^2$, so contains $\operatorname{PSL}_2(q)$. Here is a short verification. Its order is divisible by $p$ by the order of $\operatorname{PGL}_2(q)$. A Sylow $p$-subgroup of $R_0$ has translation parameters an additive subgroup of size $v>1$. Its normalizer in $R_0$ is the stabilizer of its unique fixed point and has order $vc$, where $c$ is the size of the multiplier group preserving those parameters. If $v<q$, the parameters are a proper vector subspace over the subfield generated by the multipliers. Thus $q/v\ge c+1$, and $|R_0|\le(q+1)vc\le(q+1)(q-1)$, too small. If $v=q$ the order bound excludes a point stabilizer. Two full translation groups at distinct points generate the special projective group by elementary elimination. This proves the assertion. It gives $R\ge L$, since a nontrivial projective involution of the special group lifts to order four in $L$, so $R$ contains the central involution too.

Now the odd central extension for the multiplicity space splits on $R=L$ or $Y$, by [semidihedral inertia, Sections 4 and 5](wc-sd-inertia.md). This uses $q\ne9$, automatic here. Induce the resulting multiplicity character to $Y$. Its degree is $[Y:R]b_0$, and it is nonzero and vanishes at all even orders by even coset constancy and the multiplicity formula. The lower bound there gives $[Y:R]b_0\ge4(q-1)$. This contradicts (5), since $4(q-1)q>2(q^2-1)$. The principal constituent has degree one, so (6) follows in all cases.

## 4. A defining-characteristic lemma

A linear transformation is called quadratic if the square of its difference from the identity is zero. Let $W$ be a nonzero $\mathbf F_p L$-module on which the central involution acts by negation. Suppose one nonidentity unipotent of order $p$ acts quadratically. Then
\[
 \begin{array}{ll}
 \text{every nonzero $L$-invariant quotient of $W$ has dimension at least }2f,\\[2pt]
 \text{the orbit of every nonzero vector of $W$ or $W^\vee$ has size at least }q^2-1.
 \end{array}                                                        \tag{7}
\]
We give a proof for arbitrary modules, without complete reducibility. Conjugation and taking inverses show all upper and lower unitriangular elements act quadratically. Indeed upper parameters within one nonzero square class are conjugate by determinant-one diagonal matrices, and $-1$ is a nonsquare.

First take a simple factor after extension to $\mathbf F_q$. Write $u(t),v(t)$ for the upper and lower unitriangular matrices of parameter $t$ in $L$, and $h(c)=\operatorname{diag}(c,c^{-1})$. The operators $N_t=u(t)-1$ satisfy $N_sN_t=0$. In fact they commute and
\[
                  0=(N_s+N_t+N_sN_t)^2=2N_sN_t .
\]
Thus $t\mapsto N_t$ is additive, and the same holds for $v(t)-1$. An additive function of $t$ to a space over $\mathbf F_q$ is a sum of $t^{p^a}$ times coefficient vectors for $0\le a<f$, by the linear independence of these powers as functions on the field and the dimension of the space of prime-field linear maps.

Take a nonzero simultaneous fixed vector $e$ of the upper translations which is an eigenvector of $h(c)$ with eigencharacter $c^n$. This follows by taking the common kernel of commuting nilpotents and using the splitting of the diagonal group. The representative $0\le n<q-1$ is odd by the sign of $h(-1)$. Put
\[
                   e_*=\begin{pmatrix}0&-1\\1&0\end{pmatrix} e.
\]
The vectors $v(t)e$ and $e_*$ span the simple module by the projective line and the eigenvector property. The equality of the first columns up to a factor $t$ gives
\[
 u(t)e_* = t^n v(1/t)e \qquad(t\ne0).
\]
Consequently for some coefficient vectors $c_a,d_a$,
\[
              e_*+\sum_{a=0}^{f-1} t^{p^a}c_a
                    =t^n e+\sum_{a=0}^{f-1} t^{n-p^a}d_a .
\]
Distinct powers modulo $q-1$ are independent on $\mathbf F_q^\times$. The odd exponents give $n=p^b$ for one $b$, $c_b=e$ and $c_a=0$ for $a\ne b$. The even exponents give $d_b=e_*$ and all other $d_a=0$. Since $e_*$ is fixed by the lower translations and $v(t)e=e+t^{p^b}e_*$, the two vectors are independent and the module is the natural two-dimensional action twisted by the $b$-th Frobenius. This conclusion also gives the action on arbitrary elements, since the two translation groups generate $L$.

A nonzero quotient over the prime field therefore has all $f$ conjugate factors over $\mathbf F_q$ as soon as it has one. Their upper fixed lines have distinct diagonal weights $p^b$ modulo $q-1$, so the dimension is at least $2f$. The Frobenius assertion follows by transporting a composition series and refining with the original series, as in [the point-stabilizer calculation, Section 3](wr-borel.md). For the orbit bound take the submodule generated by the given vector after extending the field. Any simple quotient keeps that generator nonzero, hence its orbit contains the $q^2-1$ nonzero vectors of the natural module in its image, by transitivity. The dual has the same quadratic and sign properties. This proves (7).

## 5. Replacement inside the Sylow subgroup

The first reduction makes separate use of (1). We claim
\[
                                d(S)\le Q .                       \tag{8}
\]
The group $S$ is $i$-invariant, so $d(S)$ is also. The image of $S$ in $Y$ is centralized by $i$. If (8) fails, fixed-coset lifting gives an element of $C_{d(S)}(i)$ outside $Q$. This element acts quadratically on $P_i/\Phi(P_i)$ because $P_i=C_Q(i)\le S$ normalizes the abelian group $d(S)$, and $P_i$ itself is normalized by $C_S(i)$. In detail, the commutator of an element of $P_i$ with this element lies in $d(S)\cap P_i$, so the iterated commutator is trivial.

Apply the projective quadratic argument of [the common fixed group analysis, Section 3, case 2](rep-balanced.md) to $N_{H_i}(P_i)$. It maps onto $Y$ by Sylow conjugacy, with odd core its intersection with $O_i$ and with $P_i$ normal Sylow in this core. Indeed $Y$ has trivial odd core by projective simplicity. Its central involution lifts to $i$ acting trivially on $P_i$. By (1) the image of the centralizer of $P_i$ lies in the center of $Y$, since it is normal there and any normal subgroup with nontrivial projective image contains $L$. The projective argument therefore places every quadratic $p$-element inside $P_i$. This contradicts the asserted lift outside $Q$, proving (8). In this step the letter $i$ centralizes the group on which the quadratic action is tested. It need not centralize $Q$.

Suppose $d(S)$ is not normal in $J$. Write $I$ for its largest subgroup normal in $J$. Choose $I<X\le d(S)$ with $X/I$ central of order $p$ in $S/I$, using the nontrivial normal subgroup $d(S)/I$ there. Let
\[
                           F=\langle X^J\rangle\le Q .
\]
We have $[F,Q]\le I$ since $Q$ is normal in $J$ and $[X,S]\le I$. Also $I$ centralizes $F$ because it centralizes $X$ and is normal. Thus $F$ has class at most two, $F'\le I\le Z(F)$, and $F/I$ is elementary abelian, being abelian and generated by elements of order $p$. We have $F\nleq d(S)$ by the choice of $I$.

By the class-two replacement lemma of [Volume I, Chapter 4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/04-uniqueness.tex), choose an abelian subgroup $D_0$ of largest order in $S$ which does not contain $F$ and is normalized by $F$. Its hypotheses hold because $F\triangleleft S$, $F'\le I\le Z(F)\cap d(S)$ and $F\nleq d(S)$. If $D_0\le Q$, then $d(S)\le d(Q)$ since the two largest orders agree. But $d(Q)$ is normal in $J$ and contained in $D_0$, so $F\le D_0$, impossible. Thus there is $x\in D_0\setminus Q$. It centralizes $I$ as $I\le d(S)\le D_0$. Also $[F,x]\le F\cap D_0$, so $x$ acts quadratically on
\[
                              U=F/I .
\]
Write $\rho$ for the action of $J$ on $U$. It kills $Q$, by $[F,Q]\le I$. Put $D=\langle x^J\rangle$. This group centralizes $I$ and has image $L$ in $Y$, because $x$ has nonidentity unipotent image and its conjugates generate $L$. In particular $i\in D$. To see this, lift the central involution of $L$ to $D$, take its involution power, and conjugate by $B$ to $i$, using normality of $D$.

**Action of $D$.** The action $\rho|_D$ factors through $L=D/(D\cap B)$. Indeed $B/Q$ is of order prime to $p$. For $b\in B$ the pair $\rho(x),\rho(x^b)$ generates a $p$-group by the two-generator proof of [the odd-prime calculation, Lemma 2.1](sd-local.md), applied inside the odd group $\rho(B\langle x\rangle)$. That proof uses only that the pair acts quadratically and that an irreducible two-dimensional determinant-one image of the pair cannot have odd order. Since their quotient lies in $\rho(B)$ of order prime to $p$, they agree. Thus $\rho(D)$ centralizes $\rho(B)$.

For precision, take the simultaneous image of $D$ by the map $d\mapsto (\rho(d),dB)$ in $\operatorname{GL}(U)\times L$. It is a central extension of $L$ by an odd group of order prime to $p$. Each of the other odd Sylow subgroups of $L$ is cyclic by the torus orders. Its preimage at that prime in a Sylow subgroup of the extension is abelian, since it is cyclic modulo a central subgroup. Transfer to this abelian Sylow subgroup is trivial on the derived group and takes central elements to their index powers. Thus no nontrivial element of the kernel lies in the derived group, testing its prime-power parts separately. The derived group maps onto $L$ by perfection. The extension is a direct product of it with the central kernel, and the simultaneous image is generated by $p$-elements, so the kernel is trivial. This proves the assertion.

In particular $\rho(i)$ is central in $\rho(J)$, since all $J$-conjugates of $i$ lie in $D$ and map to the same element of $L$. We claim the negative eigenspace
\[
                              W=[U,i]                             \tag{9}
\]
is nonzero. Otherwise the action of $D$ on $U$ factors through $\operatorname{PSL}_2(q)$. Every conjugate of $\rho(x)$ is quadratic. The two-generator argument just used now applies inside the image of $D$, whose Sylow $2$-subgroups are quotients of dihedral groups. Thus every two such conjugates generate a $p$-group. A nontrivial image would be faithful on $\operatorname{PSL}_2(q)$, impossible for opposite translations. Hence $D$ acts trivially on $U$.

In that event the image of $D$ on $F$ is a $p$-group. Indeed the action is trivial both on $I$ and on $F/I$, with $I$ central, so the changes of the lifts are homomorphisms $F/I\to I$ composing by addition. The same reasoning on $Q$ is unnecessary, since $Q$ is a $p$-group. In $J/C_J(F)$ the images of $D$ and $Q$ are normal $p$-groups, so their product is a normal $p$-group. It contains the image of $S$, since $QD$ has index prime to $p$ in $J$ by (3) and the Sylow order of $Q$ in $B$. Thus $C_J(F)S$ is normal in $J$, and Sylow conjugacy gives
\[
                              J=C_J(F)N_J(S).
\]
Every conjugate of $X$ then lies in $d(S)$, contradicting the choice of $I$. This proves (9).

We have thus obtained a nonzero $L$-module $W$ as in (7). In particular the sign of the central involution on it is essential. Neither the dihedral argument alone nor a quadratic claim for arbitrary modules of the double cover would exclude this case.

## 6. The two commutator possibilities

The commutator in $F$ induces an alternating bilinear map
\[
                    \beta:U\times U\longrightarrow \Omega_1(I).
\]
Indeed $F/I$ is elementary abelian and $I$ is central in $F$. The map is $L$-invariant, since $D$ centralizes $I$ and acts on $U$ through $L$. The positive and negative eigenspaces of $i$ are mutually orthogonal for this pairing because $p$ is odd.

Suppose first that the restriction to $W\times W$ is nonzero. Choose one nonidentity value and an irreducible constituent $\psi$ of $\chi|_F$ not killing it, using faithfulness. Its action on $I$ is scalar by centrality, with linear character $\lambda$. Composing $\beta$ on $W$ with $\lambda$ gives a nonzero alternating form with values in the $p$-th roots, viewed as $\mathbf F_p$ additively. Let $R_0$ denote its radical. The orbit calculation (7) gives
\[
                     \dim_{\mathbf F_p}W/R_0\ \ge\ 2f
\]
by $L$-invariance. For each coset representative of $W/R_0$ take a lift to $F$. The representing matrices in $\psi$ are independent. Indeed conjugating them by lifts of vectors in $W$ gives simultaneous eigenvectors with distinct eigencharacters by the commutator formula. Thus $\psi(1)^2\ge |W/R_0|\ge q^2$. But $\psi$ occurs in a restriction to $F$ of a constituent of $\chi|_B$, since $F\le Q\le B$. This contradicts (6).

It remains that the form vanishes on $W\times W$. By the orthogonality above $W$ pairs trivially with all of $U$. Its preimage in $F$ is therefore central. Put
\[
                            M_0=[F,i]\le Z(F).
\]
It maps onto $W$. Each generator $x_0^{-1}x_0^i$ is inverted by $i$, and these generators commute, whereas $i$ centralizes $I$. Thus $M_0\cap I=1$, and $M_0$ maps isomorphically onto $W$. In particular $M_0$ is elementary abelian.

We use only that $M_0$ is normalized by $J_0=C_J(i)$. The subgroup $D_1=C_D(i)$ maps onto $L$, since the central involution lifts in $D$ are conjugate by the odd group $D\cap B$. Explicitly one corrects a lift in $D$ by conjugacy of the two copies of the involution in the preimage of the central order-two subgroup. Therefore the $D_1$-action on $M_0$ identifies with the $L$-action on $W$. Also $D_1$ is normal in $J_0$, with even index since $J_0$ maps onto $Y$ and $D_1$ onto $L$.

Take a nonprincipal ordinary linear character $\lambda_0$ of $M_0$ in $\chi|_{M_0}$, using faithfulness. Identify linear characters with the prime-field dual as before. Its $D_1$-orbit has size at least $q^2-1$ by (7). Its multiplicity must be one by (5), since the multiplicities are constant across the orbit. Its $J_0$-orbit is exactly its $D_1$-orbit, since otherwise the former contains two disjoint orbits of the same size. Hence $J_0=D_1 (J_0)_{\lambda_0}$, and $(J_0)_{\lambda_0}$ has even order. Take an involution $s$ there. On the one-dimensional $\lambda_0$-space it has trace $1$ or $-1$. On the other hand this trace is
\[
           \frac1{|M_0|}\sum_{v\in M_0}\overline{\lambda_0(v)}\chi(sv)=0.
\]
The equality to the trace is the ordinary weight projector and the vanishing follows from even coset constancy, since $M_0\le B$ and $B$ is odd. This contradiction disposes of the last case. We conclude that $d(S)\triangleleft J$.

## 7. The global Sylow assertion

Take $J'=N_G(d(S))$, containing $J$. It is proper since $d(S)$ is a nontrivial $p$-group, containing $Z(S)$, and $G$ is simple. It covers at $i$. Equations (3) and (4) apply also to $J'$ and $B'=O_{2'}(J')$, using $d(S)$ as the normalized odd subgroup. The inclusion $Q\le B'$ needs verification since $Q$ need not be normal in $J'$. But $i$ is central modulo $B'$, so
\[
                  Q=(Q\cap B')C_Q(i)=(Q\cap B')P_i\le B',
\]
by fixed-coset lifting and $P_i\le C_{J'}(i)\cap O_i=C_{B'}(i)$. The Sylow extension and $i$-fixed transporter argument of Section 2 now makes $Q$ Sylow in $B'$ by the same maximal choice of $|Q|$. Since $J'/B'=Y$, the group $S$ is Sylow in $J'$. Finally $N_G(S)\le J'$ by characteristicity of $d(S)$, so $S$ is Sylow in $G$ by normalizer growth in $p$-groups. This finishes (2).

### Consequence for the split case

For clarity, one way to close from here uses both assertions of [the propagation lemma, Section 3](rep-propagation.md), with $f>1$. Under (1) apply (2) at all three involutions and both root directions, by symmetry. Every maximal $F_0$-invariant $p$-subgroup through $A$ with a root at $b$ meets a singleton Sylow subgroup of that sign along a subgroup having that root. Indeed its $b$-fixed group is in the unique invariant Sylow subgroup $P_b^\pm$ of the root preimage through $A$, and the singleton Sylow's fixed group is all $P_b^\pm$ by Section 2 and the order of that preimage. The first propagation assertion therefore permits at most one root in any maximal group. If $C_Q(j)>A$, our singleton at $i$ would meet a singleton at $j$ along at least $C_Q(j)$ by (4) and the uniqueness of $P_j$ through $A$. This contradicts the second assertion. Likewise $C_Q(ij)=A$. Generation by the three fixed groups now gives $Q=P_i$, so $[G:H_i]_p=1$.

One can finish with [the split index estimate, (11)](ws-split.md) and the [defining-prime calculation](wc-sd-module.md). All other odd primes have already been handled in the indicated setup. The latter argument gives (C), which implies (1) is false. To see this last implication explicitly, the last derived subgroup in the centralizer of $O_i$ projects onto $L_i$ and centralizes every subgroup of $O_i$. The prime-field case may also be handled directly by [the prime-field argument](wc-sd-module.md#7-a-direct-exclusion-for-prime-fields).

### Arithmetic and dependencies

The largest auxiliary subgroups are chosen inside the original group table. The intertwiner and induction argument in Section 3 uses the same determinant normalization, finite extension bounds and ordinary character calculus as [semidihedral inertia](wc-sd-inertia.md). The modules $F/I$ and its dual have at most $|G|$ elements. For (7) scalar extension to $\mathbf F_q$ suffices, with flags of length at most the original prime-field dimension. The powers in the additive polynomial calculation are compared on $q-1$ nonzero field elements. The matrices in Section 6 are obtained from ordinary constituents on subgroups in the existing character tables. The proof therefore uses finite subgroup, vector-space and character tables of the type bounded in Volume I. In particular the proof of (2) does not require propagation, any bound for the defining part of $[G:H_i]$, or a preliminary assumption about the odd core action.
