# A failed shift would force central commutators in the linear case

Assume PUHyp, PUMin, IsSL3Full and critical distance $d>4$ as in [MS-linear-shift](MS-linear-shift.md). Work with a critical pair $a,b$, writing $\gamma$ for the vertex two steps after $a$ and $c$ for the one two steps before $b$. Assume the failed shift
$$
                                  W_a\le Q_c .
$$
Write $F=\mathbf F_q$, $q=2^k$. At any $M$-vertex $i$ take $U_i$ as its natural space of three columns. The group $M_i/Q_i$ is exactly $\mathrm{SL}_3(F)$ by (122) and [MS-linear-factors §1](MS-linear-factors.md). Write $Z_i=C_{X_i}(L_i)$, so $X_i=U_i\times Z_i$, and
$$
              B_i=\{x\in W_i:[x,L_i]\le X_i\},\qquad
              W_i^\circ=[W_i,L_i].
$$
Call a vertex $j$ at distance two from $i$ active at $i$ if $X_j\not\le B_i$. At the incidence joining them put $T=T_{ij}$, $K=\Omega_1 Z(T)$, $P_i=[X_i,T]$ and $P_j=[X_j,T]$. We specify directions whenever necessary because the plane at a vertex depends on the chosen incidence. No symmetry of activity is assumed.

We prove
$$
\begin{split}
   &|T:Q_i|=q^2,\qquad |X_i:K|=q,\qquad
       [W_i,Q_i]\le Z_i,\qquad |[W_i^\circ,Q_i]|=q^2,\\
   &[W_i^\circ,Q_i]=[X_j,Q_i]=P_j
                        \quad\text{for every }j\text{ active at }i .
\end{split}                                                        \tag{173}
$$
In particular $P_j\le Z_i$ in that formula. We allow $q=2$ throughout. The diagonal of a symmetric binary matrix in §5 is a genuine possible correction before the incidence argument.

## 1. The full edge action

Since $d>4$, each $W_i$ is elementary abelian. Its involutory generators have vertices pairwise at distance at most four and thus commute. Use (124)–(126) of MS-linear-shift. In particular $W_i/N_i$ for $N_i=[W_i,Q_i]X_i$ has exactly one nontrivial summand, which is natural or dual. The critical groups $X_a,X_b$ are active at $\gamma,c$ respectively, by the rotation argument of that note. We have
$$
      [W_a,X_b]=P_b,\quad |P_b|=q^2,\qquad
             R=[X_a,X_b],\quad |R|=q,\qquad
              \pi_a(X_b),\pi_b(X_a)\text{ full roots}.              \tag{174}
$$
Here $\pi_i:M_i\to M_i/Q_i$ denotes projection, and a full root refers to a transvection group with every parameter in $F$.

We claim that $W_a$ projects onto the full plane radical at $b$. Indeed $W_a\le Q_c\le T_{cb}$ is elementary abelian and centralizes $P_b=[W_a,X_b]\le W_a$. Its image at $b$ thus lies in the pointwise stabilizer of the plane $P_b$, of order $q^2$. The index in $W_a$ of $(W_a\cap Q_b)X_a$ is at least $q$, since that subgroup centralizes $X_b$ modulo $X_a$, whereas on $W_a/N_a$ the full root $\pi_a(X_b)$ has fixed index $q$. The additional index of $W_a\cap Q_b$ in $(W_a\cap Q_b)X_a$ is $q$ by (174). This proves the claim.

More generally let $j$ be any vertex active at $c$. Its $M_c$-conjugates generate via their groups $X_j$ a subgroup containing $W_c^\circ$ by (126). We have $W_c^\circ\not\le Q_a$ since $W_c=J W_c^\circ$ with $J$ at the incidence towards $a$ contained in $Q_a$, whereas $X_b\le W_c$ is not contained there. Indeed all the generators of this $J$ have distance at most $d-2$ from $a$. Thus we can arrange by rotation at $c$ that $X_j\not\le Q_a$. This makes $a,j$ another critical pair with the same failure $W_a\le Q_c$. Applying the preceding argument, then undoing the rotation and transporting from $c$ to any $i$, gives
$$
       [X_j,Q_i]=P_j,\qquad
       \pi_j(Q_i)\ \text{contains the full plane radical at } j
                       \qquad(j\text{ active at }i).                \tag{175}
$$
The second assertion here specifies the radical fixing $P_j$ pointwise. There is no need to assume that the original $T/Q_j$ was elementary.

At a fixed incidence at $i$, all $P_j$ there lie in $B_i$. For active $j$ this follows from (175) and $[W_i,Q_i]\le B_i$ by (125). Otherwise it follows from $P_j\le X_j\le B_i$, and $P_i\le X_i$. Apply [MS-linear-edge §1, (141)](MS-linear-edge.md), which works for all $d>2$. It follows that $P_i\le K$. Its order is $q^2$ by (174) and transitivity. Thus $T/Q_i$ is exactly the plane radical by the lower bound already proved. In particular
$$
           K=P_i\times Z_i,\quad |X_i:K|=q,\qquad
           [x,T]=P_i,\ C_T(x)=Q_i\quad(x\in X_i\setminus K).
                                                                    \tag{176}
$$
This applies at every incidence. In (175), every individual $x\in X_j\setminus K$ satisfies $[x,Q_i]=P_j$.

The displacements $[X_j,Q_i]$ for **all** $j$ through the incidence lie in $P_j\le K\le X_i$. Thus $[W_i,Q_i]\le X_i$ and $N_i=X_i$. We get, from (125) or directly from (115) at the critical root of (174),
$$
        W_i/X_i = D_i\oplus B_i/X_i,\qquad
        D_i=W_i^\circ X_i/X_i\simeq U_i\ \text{or}\ U_i^*.          \tag{177}
$$
The second summand $B_i/X_i$ is fixed by $M_i$. The choice of natural or dual is uniform under transport. Write $d_i(w)$ for the projection of $w$ to $D_i$ and $e_i(w)$ for its projection to the fixed part.

## 2. Two alternatives for the commutator maps

Suppose for contradiction that $[W_i,Q_i]\not\le Z_i$, consequently at every vertex. At $i$ suppress the index and define, for $y\in Q$,
$$
       m_y:W/X\longrightarrow U,\qquad
               m_y(wX)=\operatorname{pr}_U[w,y].
$$
These maps are binary linear in $wX$ and additive in $y$ by $[W,Q]\le X\le Z(Q)$. The family is equivariant for $M$, transporting the $Q$ argument by conjugation.

If $x\in X_j$ at an inactive $j$ then $xX$ is fixed, so the subgroup of values $m_Q(xX)$ is $G$-invariant on $U$ for $G=M/Q$. It lies in $P_i$ because $[X_j,Q]\le P_j\le K=P_i Z_i$. Hence it vanishes. Thus some active $X_j$ has nonzero projected commutators. In fact
$$
                 [W^\circ,Q]\not\le Z,\qquad
                P_j\not\le Z\quad\text{for every active }j.         \tag{178}
$$
For the first assertion, if the maps vanish on $D$ then for every generator $x\in X_j$ they depend only on $e_i(x)$, so the same fixed-vector argument applies. Now (126) proves the second assertion since $[X_j,Q]=P_j$.

For active $j$ take any $x\in X_j\setminus K$. Put $d=d_i(x)$ and $e=e_i(x)$. Its commutator group $[x,Q]=P_j$ projects nontrivially into $P_i$, so $d\ne0$ as above. The group $P_j$ in $X$ is invariant under the stabilizer $G_d$, since that group fixes $xX$. The same is true for its projection on $U$. Write
$$
           m_y(d,e)=M_y d+l_y(e)
$$
using (177). We obtain these possibilities.

**Columns.** The stabilizer of a nonzero column $d$ contains the full group of additions from a complement to $Fd$ into $Fd$, together with the determinant-one group on the complement. Any invariant binary subspace containing a vector outside $Fd$ must therefore be the whole column space. Consequently the projected $P_j$ lies in $Fd$, and by transitivity
$$
                M_y d'+l_y(e)\in Fd'\qquad(0\ne d'\in U)
$$
for the same $e$. Here for each $d'$ we use a transported $xX$, with the $Q$ argument still entirely free. Applying this inclusion to two independent vectors and their sum puts $l_y(e)$ in their plane, for every plane. It is zero. A binary linear map carrying each vector to its own $F$-line is scalar, by comparing two independent vectors and their sum and using an independent vector also for proportional pairs. Hence for **every** $w\in W$
$$
                     m_y(wX)=s(y)d_i(w),\qquad s(y)\in F.            \tag{179}
$$
Indeed the generators from inactive $j$ give zero already, and the same argument at each active generator kills the corresponding fixed correction. Also the projection of $P_j$ has order $q$ for active $j$. To see this, all $q-1$ nonzero images $d_i(x)$ from $X_j/K$ lie on the same $F$-line since the projected $P_j$ is nonzero and common to them all. Their images are distinct by the zero kernel. Multiplication by any one nonzero value $s(y)$ therefore fills that line.

**Dual columns.** Here $d$ is a nonzero covector. The only possible proper nonzero $G_d$-invariant binary subspace in $U$ is $\ker d$, by the translations fixing this plane pointwise and the transitivity of the determinant-one group on its nonzero vectors. Thus $P_j$ projects onto $\ker d=P_i$. Since $P_j$ has order $q^2$, it is an invariant graph from this plane into $Z_i$. The graph map is zero by the determinant-one action on the plane. We have proved
$$
             P_j=P_i,\quad d_i(X_j)=F\lambda_i,\quad
              \ker\lambda_i=P_i\qquad(j\text{ active at }i),         \tag{180}
$$
where $\lambda_i$ belongs to the chosen incidence and the second equality uses injectivity on $X_j/K$. Also $i$ is active at $j$. Indeed $Q_iQ_j=T$ by (175), so $[X_i,Q_j]=P_i=P_j$, with nonzero projection to $U_j$, which is impossible at an inactive vertex.

For each active generator $x$ with fixed part $e$, transitivity on nonzero covectors gives
$$
                    d'(M_y d'+l_y(e))=0\qquad(d'\in U^*).           \tag{181}
$$
Polarization gives $\alpha(M_y\beta)=\beta(M_y\alpha)$ for all covectors, so $M_y$ is $F$-linear by scaling one argument. Thus its matrix is symmetric. If $q>2$, comparison of $d'$ and a nontrivial multiple gives $l_y(e)=0$ and $M_y$ is alternating. If $q=2$, $l_y(e)$ is the column of the diagonal entries of $M_y$. It is the same for all active generators outside $K$. On inactive generators, as before, the projected commutators vanish.

## 3. Excluding the column alternative

Return to the critical pair with failure. Write $S_a$ for the plane radical of $T_{a\gamma}/Q_a$ and $P_a$ for its plane. We have $W_c\le Q_\gamma\le T_{a\gamma}$ by the distance $d-4$ between $\gamma,c$. Also $W_c$ centralizes the group $X_\ell$ of any vertex $\ell$ through the incidence of $\gamma$ towards $c$. Indeed such $\ell$ is at distance at most $d-4$ from $c$. We may choose one active at $\gamma$ by rotating $a$ at $\gamma$ onto that incidence.

Put
$$
           Y=W_c\cap Q_a,\qquad E=\pi_a(W_c),\qquad
                        q\le |E|\le q^2 .
$$
The lower bound follows since $X_b\le W_c$ projects to a full root. For any $x\in X_a\setminus K_{a\gamma}$, the map $y\mapsto[x,y]$ on $W_c$ identifies its image with $E$ as additive groups, by (176). The image lies in $P_a$.

If $D$ is natural, (179) at $\gamma$ gives $s_\gamma(W_c)=0$ since $W_c$ centralizes the active $X_\ell$. Thus $[X_a,W_c]\le Z_\gamma$. This subgroup is contained in $P_a$, a plane projecting to a line on $U_\gamma$ by the column alternative at $\gamma$, since $a$ is active there. Consequently $|E|=q$.

Now $Y$ centralizes $P_b\le X_b\le W_c$. But $P_b=[W_a,X_b]$ projects nontrivially to $D_a$, since $\pi_a(X_b)$ is a full root. Thus $s_a(Y)=0$ by (179), giving $[W_a,Y]\le Z_a$. On the other hand $W_a\le Q_c$ and $[W_a,X_b]=P_b\not\le Z_c$ by (178) at $c$. There is an active $j$ at $a$ and an $x\in X_j$ with $s_c(x)\ne0$. To see this, $W_a^\circ$ projects by $s_c$ as a subgroup of $W_a$, but it is enough to use a single normal closure $\langle X_j^{M_a}\rangle$ with $j$ active. It contains $W_a^\circ$ and $X_a$ by (126), the latter by the common $K$ and (122). Its commutator with $X_b$ is all of $P_b$. Indeed this commutator contains $R$ from $X_a$ and projects onto a subgroup of order $q$ in $D_a$ from the full-root displacement on $W_a^\circ X_a/X_a$. Since $|P_b|=q^2$ the two bounds give equality. One conjugate of $X_j$ therefore has a nonzero value under $s_c$, and it is still active at $a$.

For this $x$, the projection on $U_c$ of $[x,Y]$ has order at least $q^2$ by (179) at $c$, since the image of $Y$ in $D_c$ has index at most $q$ and $s_c(x)\ne0$. But
$$
                      [x,Y]\le P_j\cap Z_a
$$
has order $q$ at most by §2. This contradiction eliminates the natural case.

## 4. The alternating case of the dual alternative

Suppose the dual alternative holds and all $M_y$ are alternating with zero correction on generators at one vertex, hence at each vertex by transport. This already covers every $q>2$. For each $x\in X_a\setminus K_{a\gamma}$ consider its pairing with $W_c$ from the viewpoint of $c$. We have $x\in Q_c$ and
$$
                     \operatorname{pr}_{U_c}[x,W_c]
                         = M_x(D_c)\ne0 .
$$
For nonvanishing, $[x,X_b]$ has order $q$ by the root projection at $a$, and lies in $P_b=P_c$ for the incidence towards $b$, by (174) and (180). A nonzero alternating three-by-three matrix has rank two, since a nonzero off-diagonal pair gives a nonsingular two-space and the residual one-space is alternating. Thus $|E|=q^2$, and $[X_a,W_c]=P_a$.

At $\gamma$ choose the active $\ell$ towards $c$ as in §3. We have $P_a=P_\gamma$ for the incidence towards $a$ by (180). Each $M_y$ at $\gamma$ for $y\in W_c$ kills the line of $d_\gamma(X_\ell)$ by commutation. The space of alternating matrices with a prescribed nonzero covector in their kernel has dimension one over $F$, by using that covector as the first basis vector. Also $d_\gamma(X_a)$ is a single $F$-line. It follows that the projection of $[X_a,W_c]$ onto $U_\gamma$ lies in an $F$-line. This contradicts $[X_a,W_c]=P_a\le U_\gamma$ of order $q^2$.

Notice a sufficient condition for this case, valid also over the binary field. If at any vertex there is an active generator $x\notin K$ with $e_i(x)=0$, then (181) gives the alternating condition for every $y$ there. Thus the corrections for all other active generators at that vertex vanish too, and the inactive generators contribute zero already.

## 5. The symmetric correction over the binary field

Suppose $q=2$ and use (180). At $c$ take the active neighbors $\delta$ obtained by rotating $b$ under $M_c$. Their nonzero classes from $X_\delta/K_{c\delta}$ project in $D_c$ to every nonzero covector $d'$ by transitivity. The plane $P_\delta$ at that incidence is exactly $\ker d'$ in $U_c$. Fix $x\in X_a\setminus K_{a\gamma}$ and write $M=M_x$ at $c$ and $u=\operatorname{diag} M$. Then
$$
           \operatorname{pr}_{U_c}[x,X_\delta]
                        =\langle M d'+u\rangle .                    \tag{182}
$$
In fact this is the actual commutator subgroup since $[X_\delta,Q_c]=P_\delta\le U_c$. Inactive neighbors of $c$ commute with $X_a$. Indeed if one projects nontrivially at $a$, its vertex forms a critical pair with $a$ through $c$, forcing activity at $c$ by the rotation of (126). It follows that $[x,W_c]$ lies in $U_c$. Its dimension $r$ is $\log_2|E|=1$ or 2. This is also the rank of $M$ since the vectors $Md'+u$ span $\operatorname{im}M$. For the latter assertion the differences among nonzero $d'$ span all of $D_c$, and $u$ lies in $\operatorname{im}M$ since each vector annihilated by the symmetric $M$ pairs trivially with its diagonal by (181).

Whenever $Md'+u\ne0$, the pair $a,\delta$ is critical and the shift still fails through $c$. Thus
$$
  P_\delta=[W_a,X_\delta]\le W_a,\qquad
       P_\delta\cap X_a=[X_a,X_\delta]\text{ of order two}.          \tag{183}
$$
Indeed the commutator group of order four projects onto the full nonzero displacement line on $D_a$ by (174). Moreover the image of $P_\delta$ in $W_a/X_a$ is the **same** line for each such $\delta$. Every nonidentity element of $S_a$ has that line as its displacement on the dual $D_a$, and acts trivially on the fixed summand in (177).

If $r=1$, write $M=ww^t$ for a nonzero binary column $w$ by symmetry and rank. Then $u=w$ and (182) is nonzero at exactly the three nonzero covectors killing $w$. Thus all three planes of $U_c$ containing $w$ occur in (183). They span $U_c$, so $U_c\le W_a$. Its image modulo $X_a$ is the common line, so $U_c\cap X_a$ is a plane containing $w$. It is one of the three just listed. This contradicts the intersection order in (183).

Suppose $r=2$. Then $[x,W_c]=P_a\le U_c$. For each of the three nonzero vectors $w\in P_a$ choose a $\delta$ as above with $Md'+u=w$. This is possible since each fiber of the rank-two map has two members, at least one nonzero. The corresponding three planes are distinct. As before they span $U_c\le W_a$, and
$$
                              U_c\cap X_a=P_a .
$$
Hence none of these $P_\delta$ is $P_a$. Also $P_a\le U_\gamma$ by (180), since $a$ is active at $\gamma$.

Choose again an active $\ell$ at $\gamma$ through the incidence towards $c$, and let $\lambda$ be the nonzero covector $d_\gamma(X_\ell)$, meaning its unique nonzero element. Select $0\ne w\in P_a\cap\ker\lambda$, possible for two planes in the three-space $U_\gamma$. Take a corresponding $\delta$ above, and $y\in X_\delta$ with $[x,y]=w$. At $\gamma$ write $M'=M_y$, $u'=\operatorname{diag}M'$. Then
$$
                    M'\lambda+u'=0,\qquad
                    \operatorname{im}M'\le U_\gamma\cap P_\delta .
                                                                    \tag{184}
$$
Indeed $W_c$ centralizes $X_\ell$. Also $W_\gamma\le Q_c\le T_{c\delta}$ by the distance $d-4$, so $[W_\gamma,y]\le P_\delta$. The commutator on $W_\gamma^\circ X_\gamma$ here projects to $\operatorname{im}M'$ on $U_\gamma$ and is actually contained in $U_\gamma$. To verify the latter directly, $D_\gamma$ is spanned in $W_\gamma/X_\gamma$ by differences of conjugates of any one active generator. Its nonzero dual coordinates run through all nonzero covectors, and differences of these cover the entire dual space. Each such conjugate commutes into its plane in $U_\gamma$ by (180), giving the assertion.

Now $w\in\operatorname{im}M'$ by the diagonal property used after (182), or by applying (181) to $x$. If $M'$ had rank one it would equal $ww^t$, whose diagonal is $w$ and whose value at $\lambda$ is zero. This contradicts (184). Consequently (184) gives $P_\delta\le U_\gamma$, whence $U_c=U_\gamma$ since $P_a,P_\delta$ are distinct planes of $U_c$ lying in $U_\gamma$.

But $U_c$ was spanned by the groups $P_\delta=[W_a,X_\delta]$ in (183), so has zero fixed component in $W_a/X_a$ by (177). We now have $U_\gamma=U_c$, and $Z_\gamma\le K_{a\gamma}\le X_a$. By symmetry in (180), $\gamma$ is active at $a$. Hence we have found an active generator with zero fixed component at $a$, and the final observation of §4 gives a contradiction also in this last case.

## 6. Conclusion

Thus $[W_i,Q_i]\le Z_i$ for every $i$. For active $j$ at $i$, (126) and (175) give $[W_i^\circ,Q_i]\le P_j$, since $P_j\le Z_i$ is central in $M_i$. It remains to check the reverse order. At $c$ the image of $W_c^\circ$ at $a$ is the whole image of $W_c$, since the incidence group $J$ towards $a$ lies in $Q_a$ as in §1. It therefore contains a full root. Hence $[W_a,W_c^\circ]$ projects onto at least a line of $D_a$ and contains $[X_a,W_c^\circ]\ge R$ of order $q$ inside $X_a$. This gives order at least $q^2$. Since $W_a\le Q_c$, we obtain $|[W_c^\circ,Q_c]|\ge q^2$. Transport gives the required bound everywhere, proving (173).

## 7. Scope, references and tests

The target is the failed-shift part of [S4A43Stmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S4A43Stmt.lean), namely Concl431B and Concl432 with the edge consequences in S4A433. In that file a failure is Star, the active neighbors are nablaSet, and $W_i^\circ$ is Vcirc. The source route through the two orientations uses the additional MS17i and MS17ii inputs. Here the elementary commutator maps and the binary argument of §5 replace those steps. Relevant blobs I consulted in the pinned directory are:

| File | Git blob |
| --- | --- |
| S4A43Stmt | 73ce6b52710d15090e8f248207a50553908578d7 |
| S4A431E | adc00d1629e60e9f7921d73a06a0d9a5ac2d598e |
| S4A433 | 601c046fe8fb279fb27b4deb61cc3d8ee30e3ccf |
| S4A432 | 8538dff3aa6f6cfacbb552f61780262e8a9a4ede |
| S4A432N | e5e840719ce7f15a8a6676f17a4f2d06065cd19e |
| S4A432H | 47f3d060aaac6412b8a5f73a14f86fb280aa67cf |
| S4A432K | aca5703125332b240326643e0e40c1856c04a705 |
| S4A432O | 2c00f94ac0249027e23b2e5b44e75bd02d7ee4be |

Local SHA-256 inputs:

```
MS-linear-edge.md 054F43180E6156B27854FB83A5D7668FE5EE9B8A8100FA0B17BD89F43E084648
MS-linear-shift.md 7585B57F2D94DDB453AD1336ECAE3328B73AE8030CCD6DE9547A92D1F334BC5C
MS-linear-root.md DF3E73E1EC0C7C45613C5AE501883BCCC084D2E72EB2772053303A091AB02054
MS-linear-factors.md 35170DAAE6771481301B575B08387D14586F614B95386E55DE0EA9175E111066
```

* Only §1 of MS-linear-edge is used. Its contradiction supposes the displacement plane is not central in the incidence group, so the possible order-four image at the start of that test is justified. The root rank in (174) is on the top module first, then on the split $W/X$ after (176).
* In (178) invariance under the stabilizer of $d$ uses the splitting (177) including its fixed part. We have not silently identified all $X_j$ with subspaces of the nontrivial summand. In binary dual coordinates, the fixed correction might be nonzero even when each output is perpendicular to its own covector. For example $M=ww^t$ with correction $w$ passes (181). This is precisely the obstruction treated in (182)–(184).
* The use of $\ell$ is valid at $d=6$ also. Then $\gamma,c$ have distance two, and a vertex through that incidence has distance at most two from $c$. In §5 a generator with zero correction suffices by transitivity of the entire vertex group on nonzero covectors. It is not necessary that the incidence stabilizer be transitive on them.
* In §6 the same symbol $P_j$ varies with the incidence before the conclusion. Its identification with $[W_i^\circ,Q_i]$ is the outcome of the two index inequalities, and applies only when $j$ is active at $i$.
* All calculations are on finite subgroups, the bounded incidence balls of MS-endpoint and the given binary vector spaces. The exceptional test uses just the seven nonzero covectors of a binary three-space, with the fiber sizes proved by rank and nullity. No numerical program is needed.

These implications are conditional on a failed shift. They do not yet show that a failed shift is impossible or prove the long-distance structure in its absence.
