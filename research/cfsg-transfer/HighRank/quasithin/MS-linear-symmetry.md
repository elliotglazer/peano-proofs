# Symmetry forced by a failed shift in the linear case

Keep the hypotheses and notation of [MS-linear-failure](MS-linear-failure.md), including at least one critical pair $a,b$ with $W_a\le Q_c$. We derive
$$
   d\ge8,\qquad
   i\text{ active at }j\ \Longleftrightarrow\
   j\text{ active at }i,\qquad
   [W_i^\circ,L_j]\le W_j^\circ\ \text{if }i\text{ is active at }j
                                                                    \tag{185}
$$
for vertices at distance two, where $W_i^\circ=[W_i,L_i]$. In the last implication either direction of activity suffices, by symmetry. Recall that $j$ is active at $i$ if and only if $X_j\not\le B_i$. Before proving symmetry we shall obtain the commutator bound with the **opposite** direction as hypothesis.

## 1. The planes at one incidence

Write $H_i=[W_i^\circ,Q_i]$. By (173), (176), at a common incidence of $i,j$ with group $T$ one has
$$
 \begin{gathered}
    K=\Omega_1 Z(T)=P_i\times Z_i=P_j\times Z_j,\qquad
    |P_i|=q^2,\qquad |X_i:K|=q,\\
    T/Q_i\ \text{is the full radical fixing }P_i
                       \text{ pointwise on }U_i,\\
    H_i=P_j\le Z_i\quad\text{if }j\text{ is active at }i .
 \end{gathered}
$$
The word plane refers to an $F$-plane inside the designated natural module. We do not use an ambient $F$-structure on $K$.

In fact
$$
          Q_i\ne Q_j\quad\Longrightarrow\quad P_j\le Z_i.           \tag{186}
$$
Suppose $j$ inactive at $i$ and take $x\in X_j\le B_i$. Then $x\in W_i$, $[x,M_i]\le X_i$ and $[x,Q_i]\le Z_i$. Projecting $g x g^{-1}-x$ in additive notation onto $U_i$ gives a cocycle of $M_i/Q_i=\mathrm{SL}_3(F)$ on $U_i$. It vanishes on the image of $Q_j$ since $x$ centralizes $Q_j$. That image contains a transvection because $Q_i,Q_j$ have equal index and are distinct, and $T/Q_i$ is a plane radical. By the calculation on elementary matrices in [MS-linear-edge §1](MS-linear-edge.md), a cocycle vanishing at one transvection has the form $(g-1)u$ for some $u\in U_i$. Every nonidentity member of this radical fixes exactly $P_i$. Hence $u\in P_i$, so the cocycle vanishes on all of $T$. Taking all $x$ proves (186). At an active neighbor (186) is already part of (173).

At this incidence,
$$
             Q_i=Q_j\ \Longleftrightarrow\ X_i=X_j
                                   \ \Longleftrightarrow\ P_i=P_j. \tag{187}
$$
Indeed $X_i=\Omega_1 Z(Q_i)$, $Q_i=C_T(X_i)$ and $P_i=[X_i,T]$. The reverse implication from equal planes follows by $P_i\cap Z_i=1$ and (186). In particular at each incidence of $i$ there is exactly one **distinct group** $X_j$ from the active neighbors there. Existence follows from nontriviality of $D_i$ in (177) and incidence transitivity, and uniqueness follows from $P_j=H_i$. This does not identify distinct vertices with the same group.

The normalizer $N_{M_i}(T)$ induces the entire plane stabilizer on $U_i$, since $T$ is the full inverse image of its radical. Its action on $P_i$ induces every member of $\mathrm{GL}_2(F)$. It permutes the $X_j$ at this incidence, which are just the images of $X_i$ under automorphisms of $T$, and it preserves activity at $i$. Thus it preserves the unique active group. The image of that group in $D_i$ is nonzero, has binary dimension at most $k$ by $K\le X_i$, and is fixed by $T$ since $[X_j,T]=P_j\le X_i$. For $D_i$ natural the radical-fixed space would be the plane with its full linear action, transitive on the nonzero vectors and of binary dimension $2k$. Consequently
$$
            D_i\simeq U_i^*,\qquad d_i(X_j)=P_i^\perp
                        \quad(j\text{ active at }i),                \tag{188}
$$
where $d_i$ denotes the projection in (177). In fact the radical fixes the annihilator line pointwise on the dual and the plane stabilizer acts on the line by all nonzero scalars.

## 2. The last two incidences of a failed shift

Fix $a,b$ as above and put $\eta$ at distance four from $b$ towards $a$, so the end of the path reads $\eta,c,b$, with steps of length two. Use $P_i^-$ for the plane towards $a$ and $P_i^+$ for the one towards $b$. Equations (173)–(174) give
$$
      R_0=[W_a,X_b]=P_b^-=H_c\le Z_c,\qquad
      R=[X_a,X_b]\le P_a^+,\qquad R_0\cap X_a=R .                    \tag{189}
$$
Here $R$ is an $F$-line of $U_a$ and $R_0$ has order $q^2$. Indeed the image of $R_0$ on $W_a/X_a$ contains the displacement line on $D_a$ of the full root $\pi_a(X_b)$, of order $q$. The kernel therefore has order exactly $q$. We use also $C_{U_a}(X_b)=P_a^+$ since $\pi_a(X_b)$ is a nontrivial subgroup of the plane radical towards $b$.

At the incidence $c,\eta$ take an active neighbor of $c$ there. Its plane is $H_c=R_0$. Thus (186)–(187) give the dichotomy
$$
                         R_0\le Z_\eta
                    \quad\text{or}\quad R_0=P_\eta^+.                \tag{190}
$$
If $d=6$ then $X_a\le W_\eta$, $X_b\le Q_\eta$, giving $1\ne R\le Z_\eta$ by (173). The second alternative of (190) is impossible, and the first puts $R_0$ in $Z_\eta\le X_a$, contrary to (189). This proves $d\ge8$.

## 3. Choosing a new incidence at the first vertex

Write $P=P_a^+$. For any incidence $\rho$ at $a$ with plane $P_\rho$ not containing $R$, the line
$$
                               I_\rho=P_\rho\cap P
$$
is distinct from $R$. Every line of $P$ other than $R$ occurs, by extending it by a vector outside $P$ and using plane transitivity. There are $q$ such lines.

At $\rho$ consider **all** vertices $\mu$ through that incidence for which $a$ is active at $\mu$. In particular $H_\mu=P_\rho$. For each of them
$$
        W_\mu^\circ\le T_\eta^-,\qquad [W_\mu^\circ,W_a]=1,\qquad
                               X_\eta,X_c\le Q_\mu.                  \tag{191}
$$
For the first assertion, every generator of $W_\mu$ has distance at most $d-2$ from the $M$-vertex two steps before $\eta$ towards $a$. Its $X$ lies in that vertex's core, contained in $T_\eta^-$. For the second the generating $X$-groups are pairwise at distance at most six across $W_\mu,W_a$. For the last, $\mu,\eta$ have distance at most $d-2$. Also $X_\mu\le W_a\le Q_c$ by the failed shift. If $X_c\not\le Q_\mu$ that pair would be critical at distance $d$, contradicting the nontrivial commutator of a critical pair.

If $W_\mu^\circ\not\le Q_\eta$, then
$$
       1\ne [W_\mu^\circ,X_\eta]\le P_\rho\cap P_\eta^-,
           \qquad [W_\mu^\circ,X_\eta]\le I_\rho.                   \tag{192}
$$
Indeed the first bound follows from (191), the kernel of $T_\eta^-$ on $X_\eta$, and $[W_\mu^\circ,Q_\mu]=H_\mu$. For the second use that $X_\eta$ centralizes $X_b$ and the commutator is in $X_\eta$ and $P_\rho\le U_a$. Moreover this commutator fills $I_\rho$. To see that its order is at least $q$, take just one member of $W_\mu^\circ$ projecting nontrivially at $\eta$. Its displacements on $U_\eta$ form a full $F$-line, and $|I_\rho|=q$.

If $W_\mu^\circ\le Q_\eta$ then $W_\mu^\circ\le T_c^-$ and exactly the same argument yields
$$
           W_\mu^\circ\not\le Q_c
             \quad\Longrightarrow\quad
                   [W_\mu^\circ,X_c]=I_\rho\le P_c^- .              \tag{193}
$$
The use of $X_c\le Q_\mu$ in this step depends on the failed shift as in (191).

We claim that among the $q$ possible lines $I_\rho$ at most **one** can fail to give $W_\mu^\circ\le Q_c$ for every such $\mu$.

* Suppose first $R_0=P_\eta^+$. Then (192) is impossible, since $W_\mu^\circ$ centralizes $R_0\le W_a$ by (191). A nonidentity projection at $\eta$ would have fixed plane $P_\eta^-$, forcing $P_\eta^-=R_0$. The line in (192) would be in $R_0\cap X_a=R$, impossible. For (193) at most one line of $P$ is contained in $P_c^-$, because two would span $P$ and $R\le Z_c$.
* Suppose $R_0\le Z_\eta$. In (192) at most one line is possible since $R\le Z_\eta$. In (193) at most one is possible as before. If they were two different lines they would span $P$ additively, so $R\le P_\eta^- P_c^-$. When $Q_\eta=Q_c$ we have $P_c^-=P_\eta^+$, and the product lies in $U_\eta$ disjoint from $Z_\eta$. Otherwise $P_c^-\le Z_\eta$ by (186). Then $R\le Z_\eta\cap(P_\eta^-P_c^-)=P_c^-$, impossible again.

Consequently there is an incidence $\rho$ with
$$
       R\not\le P_\rho,\qquad W_\mu^\circ\le Q_c
                   \quad\text{for every such }\mu.                 \tag{194}
$$
The distinction between the two exceptional lines in the second case matters at $q=2$. The argument uses lines over $F$ only inside $U_a$ for the spanning assertion.

## 4. Normalizing across the incidence

For the chosen incidence $\rho$ let $T_\rho$ be its group. Put
$$
        J=\left\langle W_\mu^\circ:
            \mu\text{ through }\rho,\ a\text{ active at }\mu\right\rangle .
$$
Then $N_{M_a}(T_\rho)$ normalizes $J$. To verify this, take the conjugation automorphism of $T_\rho$ induced by an element of that normalizer. The holomorph at $\rho$ realizes this same automorphism, permuting the vertices there and transporting their groups $B_\mu,W_\mu^\circ\le T_\rho$. The automorphism preserves $X_a$, so preserves the test $X_a\not\le B_\mu$, even if the holomorph lift does not fix the vertex $a$.

By (194), $J\le Q_c\le T_b^-$, hence
$$
       [J,X_b]\le P_b^-=R_0=[W_a,X_b]\le W_a^\circ X_a .
$$
The final containment follows from (177). Thus $J W_a^\circ X_a$ is normalized by $X_b$ and by $N_{M_a}(T_\rho)$, and $X_b$ acts trivially modulo $W_a^\circ X_a$. These products are subgroups since $W_a^\circ X_a$ is normal in $M_a$ and $J\le T_\rho$.

Together the two normalizing groups generate $M_a$. In the quotient the second gives the entire stabilizer of $P_\rho$. The transvections from $X_b$ have displacement $R$ outside $P_\rho$ and fixed plane $P\ne P_\rho$, so move $P_\rho$. Plane stabilizers are maximal because the determinant-one group is doubly transitive on planes, by choosing a basis adapted to an ordered pair and rescaling one basis member. Both the full preimage assertion and the generation claim follow since $Q_a\le T_\rho$.

It follows that $L_a$ centralizes $J W_a^\circ X_a$ modulo $W_a^\circ X_a$. Indeed the normal closure of $X_b$ in $M_a$ contains $L_a$ as in [MS-linear §2](MS-linear.md). Even modulo $W_a^\circ$ the displacement of each element is in the fixed group $W_a^\circ X_a/W_a^\circ$. It vanishes by perfection of $L_a$. Transport by transitivity on incident pairs gives
$$
         [W_\mu^\circ,L_a]\le W_a^\circ
                       \quad\text{whenever }a\text{ is active at }\mu .
                                                                    \tag{195}
$$
This uses every $\mu$ in the definition of $J$ at one incidence. No transitivity assumption on the set of active neighbors at an incidence is needed.

## 5. Forcing symmetry

Suppose $a$ active at $\mu$ but $\mu$ inactive at $a$, at a common incidence with group $T$. Then
$$
             Y=Q_a\cap Q_\mu=C_{Q_a}(X_a X_\mu)
$$
is normal in $M_a$. Indeed $X_\mu\le B_a$, so $[X_\mu,M_a]\le X_a$. The equality uses the kernel on $X_\mu$ in $T$. By (195) the group $W_\mu^\circ W_a^\circ$ is normal in $M_a$ too, since $Q_a\le T$ normalizes both factors. Thus
$$
   [W_\mu^\circ W_a^\circ,Y]\le H_\mu H_a=P_a H_a\le X_a
$$
is normal in $M_a$, using $H_a\le Z_a$ and the fact that both commutator bounds lie in $K$ central in $T$. Its projection to $U_a$ lies in the proper plane $P_a$, and is therefore zero by irreducibility. In particular
$$
                     [W_\mu^\circ,Y]\le P_a\cap Z_a=1 .            \tag{196}
$$

For each $y\in Q_\mu$ take its commutator map from $W_\mu^\circ$ to $H_\mu$ and compose with a fixed nonzero binary linear functional on $H_\mu$. This gives an additive map
$$
               Q_\mu\longrightarrow
                 \operatorname{Hom}_{\mathbf F_2}(D_\mu,\mathbf F_2)
$$
equivariant for $M_\mu$. Indeed $X_\mu$ centralizes $Q_\mu$, $D_\mu=W_\mu^\circ X_\mu/X_\mu$, and $H_\mu$ is central in $M_\mu$. The image is nonzero by the definition of $H_\mu$ and fills the binary dual of the simple module $D_\mu$. Thus it has order $q^3$. But (196) gives an upper bound $|Q_\mu:Y|\le |T:Q_a|=q^2$. This contradiction proves symmetry, and (195) now gives (185).

## 6. Review and dependencies

The comparison is with the failed-shift branch of [S4A43Stmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S4A43Stmt.lean), git blob 73ce6b52710d15090e8f248207a50553908578d7, in particular Concl434 and the symmetry step following Concl437. I consulted the following files in the pinned directory.

| File | Git blob |
| --- | --- |
| S4A43XA | 8f8e04fd07169024f92159f940ba6e018710fdb6 |
| S4A43XB | 72818f760172ed21f105a618e94a170507c8802b |
| S4A43XC | 4a75713ae51fd8912ffeef4e19ee91794539524f |
| S4A43XD | 6859ad1adbf12db2890ac199b5e71fbdc4c4c01a |
| S4A43XE | 1844fbdab16719009eeca4eacce420a7a8d65670 |
| S4A43XF | c0ecc4ba026cc51d8bc44a18a229e9d1834d68da |
| S4A43XG | fc465de3c984381fb4801895e77328bb19ebf5a8 |
| S4A43XH | f281f048980598ad92997d118fc501ee6b773fa3 |

The proof above works with $W_\mu^\circ$ for (195), sufficient for (196). It need not establish normality of the larger product $W_\mu W_a$ in the source. The choice of the incidence uses the common-line test in §3 and does not require the complete alternatives in Concl436. The following checks apply also at $q=2$.

* The cocycle test is only used after exhibiting a transvection with zero cocycle. At no stage do we assume vanishing of general first cohomology in the binary case.
* A nonzero displacement at $\eta$ in (192) has order at least $q$ by varying the entire natural module there, even if only a proper binary subgroup of the plane radical acts. This is what permits a line count inside $P$. Allowing individual nonzero vectors without this lower bound would invalidate the argument.
* In (191) at $d=8$ the distance bound six is strictly smaller than $d$. The potentially longer distance to $c$ is handled by $W_a\le Q_c$. In the obstruction with $R_0\le Z_\eta$ the proof treats $Q_\eta=Q_c$ separately.
* In (196) the functional need not be invariant under automorphisms of $T$. It is invariant under $M_\mu$ because $H_\mu\le Z_\mu$. The contradiction uses a single functional and does not require a classification of all equivariant binary pairings.
* All constructions use the finite path balls of MS-endpoint, conjugation in vertex groups, vector spaces, their subspaces, and bounded spans of commutators. In §3 there are only $q$ candidate lines and finite lists of vertices through one incidence. No choice from an infinite tree or induction on an unbounded family is used.

Local SHA-256 inputs follow.


```
MS-linear-failure.md 3870E7DDBDA2191DDEA25DFC0F4C9ECA95A119F94FBEF2956F527A8E5AD36AF8
MS-linear-shift.md 7585B57F2D94DDB453AD1336ECAE3328B73AE8030CCD6DE9547A92D1F334BC5C
MS-linear-edge.md 054F43180E6156B27854FB83A5D7668FE5EE9B8A8100FA0B17BD89F43E084648
MS-linear.md 797A1C2EA102A46871EDCA4442623E1BA059E87E535D5338CB43E4BEBAA82A6A
```
