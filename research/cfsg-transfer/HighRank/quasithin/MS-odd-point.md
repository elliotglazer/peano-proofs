# Excluding a projected point group for the odd-index condition

Keep (344)–(350) of [MS-odd-radical](MS-odd-radical.md). Assume $q\ge8$. For any two copies in $T_*$ as allowed after (347) one cannot have $r=1$.

Choose coordinates at either end with $E_i$ the transvection group on $F x_i$ where $x_i=e_1$. This is possible simultaneously with the specified type (345). The full upper group and $H$ have just the standard point fixed, and $G_0$ has the full plane $\ell_i$ fixed with $\mathrm{GL}_2(F)$ available as changes of basis. Put
$$
 P_i=\pi_i Q_j,\qquad J_i=\pi_i K_j,\qquad Y_i=\pi_i D_j^*,
 \qquad A_i=\widetilde{x_i^\perp}=U_i\cap Q_j .
$$
Then $P_i J_i=B_i$ and both contain $E_i$. Recall $R=\widetilde{F x_i}$ at both ends. In addition to (349)–(350) we use
$$
              Y_i\cap E_i=1,\qquad
              [W_i,P_i]\perp[W_i,J_i].                            \tag{351}
$$
For the first assertion if $d\in D_j^*$ has the same image as $u\in U_j$, then $du^{-1}\in Q_i\cap Q_j\le A_j D_j^*$ by (349). Thus $u\in A_j$ since $D_j^*\cap U_j=C_j\le A_j$. For the second assertion $[U_i,Q_j]\le R D_j^*$ by (350). The group $K_j$ centralizes $D_j^*$ and fixes $R$ pointwise by the lifting rule at $i$. Thus $J_i$ fixes $[W_i,P_i]$ pointwise, which proves the orthogonality.

## 1. The point radical and the full upper group

First let $B_i=H$ or $S$. The two displacements in (351) each contain $F x_i$ and together span $x_i^\perp=[W_i,B_i]$. In fact their sum contains the displacement of every product by expanding $gh-1=(g-1)h+(h-1)$. In the symplectic plane $x_i^\perp/Fx_i$ two orthogonal subspaces spanning the plane must be zero and the entire plane, in some order. The corresponding group of displacement at most $F x_i$ lies in $E_i$ by the symplectic condition. Therefore
$$
           P_i=E_i\quad\text{or}\quad P_i=B_i,\quad J_i=E_i
                       \ \text{in the second case}.               \tag{352}
$$
Here $|P_i|=|P_j|$ since the orders of the two copies of $Q$ agree. In the second case both images $P_i,P_j$ are full.

For $S$ a full $P_i$ would imply $Y_i\ge S'$ by (348). But $S'$ meets $E_i$ nontrivially. For instance conjugating a displacement on the second coordinate of the fixed Lagrangian by the plane shear of parameter $t$ gives differences $(t^2 e,t e,0)$ as in (347). Two choices with the same nonzero $t e$ and distinct $t$ give a nonzero first entry alone. This contradicts (351).

We give the index argument for $H$ allowing the group $K_i\cap Q_i$ to be larger than $U_i$. Suppose $P_i=H$. Then $[U_i,Q_j]$ projects onto $x_i^\perp$, and contains $R$ since $U_j\le Q_j$. Hence
$$
    A_i=[U_i,Q_j]\le R D_j^*,\qquad
       U_i\cap D_j^*\le A_i,\qquad |U_i:U_i\cap D_j^*|=q^2.         \tag{353}
$$
Indeed $A_i=R(U_i\cap D_j^*)$ and $R\cap D_j^*=C_j$, using $R\le U_j$ and $C_j\le R$. This gives (353) since $|U_i:A_i|=q$ and $|R:C_j|=q$. The same equations hold with indices exchanged.

Let $m=|Q_i:U_iD_i^*|\le q$. The image of $U_i D_i^*$ under $\pi_j$ has order $q|Y_j|$ by (351). Its kernel is the entire $Q_i\cap Q_j$ by (349). Consequently
$$
                         q^3=m q |Y_j|
$$
and likewise at $i$. Thus $Y_i$ has a nonidentity $h$ outside $E_i$. Its fixed space in $W_i$ has dimension two and is its displacement space. To check this, write the four-space as $F x_i\oplus W'\oplus F x'_i$ with paired first and last coordinates and use
$$
   h(v,s):\quad x'_i\mapsto x'_i+v+s x_i,\qquad
      w\mapsto w+\langle v,w\rangle x_i,\qquad x_i\mapsto x_i
       \quad(v,w\in W',\ s\in F).                                  \tag{354}
$$
These are precisely $H$, with $E_i$ given by $v=0$. For $v\ne0$ the asserted plane is $\langle x_i,v\rangle$.

Write $F_j=K_j\cap Q_j$ and calculate in $T_*/D_i^*$. Its normal subgroup $Q_i/D_i^*$ contains $W_i=U_iD_i^*/D_i^*$ with index $m$. The image of $K_j$ has size
$$
 \frac{|K_j|}{|K_j\cap D_i^*|}
 \ \ge\ \frac{q^3 |F_j|}{ |Y_j|\cdot |F_j|/q^2}
 \ =\ q^3 m .                                                      \tag{355}
$$
Indeed $K_j\cap D_i^*$ maps under $\pi_j$ to a subgroup of $Y_j$, with kernel $F_j\cap D_i^*$. This kernel has index at least $q^2$ in $F_j$ already by (353) at $j$ on $U_j\le F_j$.

Since $J_i=E_i$, intersection of the image of $K_j$ with $Q_i/D_i^*$ costs a factor $q$. Intersecting further with $W_i$ costs at most $m$. Thus the intersection with $W_i$ has order at least $q^2$. It is fixed by $Y_i$ since $K_j$ commutes with $D_j^*$. It is therefore exactly the plane in (354), so all bounds in (355) are equalities. In particular
$$
        \pi_j(K_j\cap D_i^*)=Y_j,\qquad
                      F_j=U_j(F_j\cap D_i^*).
$$
Take a vector of the plane outside $F x_i$. It is represented by an element of $U_i\cap D_j^*$, since the displacement of $h$ on $W_i$ fills the plane and $[U_i,D_j^*]\le U_i\cap D_j^*$ by normality. It is also represented modulo $D_i^*$ by an element $v_0\in K_j\cap Q_i$. Thus $\pi_j v_0\in Y_j$ and we can correct $v_0$ by $K_j\cap D_i^*$ to lie in $F_j\cap Q_i$, then by $F_j\cap D_i^*$ to lie in $U_j\cap Q_i$. This last subgroup is $A_j\le R D_i^*$ by (353) at $j$, so the vector lies on $F x_i$, a contradiction. This completes the elimination of the second case in (352).

## 2. The Lagrangian radical

Now let $B_i=G_0$. Recall that this group acts by all symmetric displacements from the dual of $\ell_i$ to $\ell_i$. We will use
$$
                     [A_i,T_*]=\widetilde{\ell_i}.                 \tag{356}
$$
Containment is immediate. For every direction $F y$ in $\ell_i$ different from $F x_i$, the upper transvections with this direction have on $A_i$ the same displacements as on $U_i$. Indeed the functional pairing with $y$ is onto on $x_i^\perp$, and fixed vectors lift. The commutator of this full parameter group with $U_i$ contains $C_i$ and is the full preimage of $F y$, by the rank-one instance of (2)–(3) in MS-symplectic. This instance needs only the parameter group of order $q$. Two independent such directions give (356).

If $P_i>E_i$, then $[W_i,P_i]=\ell_i$. Otherwise all displacements would be on $F x_i$ and the group would be contained in $E_i$. Since $[U_i,Q_j]$ also contains $R$, we have $\widetilde{\ell_i}=[U_i,Q_j]\le R D_j^*$ by (350). For every $v\in A_i$ we have $v\in A_jD_j^*$ by (349). Its vector in $W_j=U_jD_j^*/D_j^*$ has all displacements under $T_*$ on $F x_j$ since $[A_i,T_*]\le R D_j^*$. On a vector outside $\ell_j$ the symmetric matrices give the whole of $\ell_j$ as displacements, by varying the first column after a plane basis change. The vector must therefore lie in $\ell_j$, so it is fixed and $[A_i,T_*]\le D_j^*$. This contradicts (356) since $R\not\le D_j^*$.

## 3. The intersection when the two images are small

All three types now satisfy $P_i=E_i$, $P_j=E_j$. Thus $Q_i\cap Q_j$ has index $q$ in $Q_i$. By (349), the inclusions
$$
       Q_i\cap Q_j\ \le\ A_iD_i^*\ \le\ U_i D_i^*\ \le\ Q_i
$$
and $[U_iD_i^*:A_iD_i^*]=q$ yield
$$
        Q_i=U_iD_i^*,\qquad Q_i\cap Q_j=A_iD_i^*,\qquad
                    D_i^*\le Q_j,\qquad J_i=B_i .                \tag{357}
$$
The last assertion follows from $B_i=P_i J_i$ and $E_i\le J_i$.

We also need
$$
                          U_i\cap D_j^*\le R .                     \tag{358}
$$
The image of such an element on $W_i$ is fixed by $J_i=B_i$ since $D_j^*$ commutes with $K_j$. For $B_i=H$ or $S$, the fixed space is $F x_i$ and this suffices. For $G_0$ it is $\ell_i$. Here use (356) and $K_jQ_i=T_*$ to get
$$
               \widetilde{\ell_i}=[A_i,K_j]\le U_j,
$$
because $A_i\le U_jD_j^*$ and $K_j$ centralizes $D_j^*$. Thus $U_i\cap D_j^*\le U_j\cap D_j^*=C_j\le R$ as required.

## 4. A vanishing map on the two root parameters

Use (354) at $i$. For $B_i=G_0$ choose $x'_i$ and $W'$ with $\ell_i=F x_i\oplus F y$ for a vector $y\in W'$. Then $h(v,s)$ lies in $B_i$ for every $v\in F y$ and $s\in F$. For either other type take $v$ in all of $W'$. Denote this allowed nonzero parameter space by $V'$.

Take a lift $u_s\in U_j$ of $h(0,s)$ and any lift $t_v\in T_*$ of $h(v,0)$. Define
$$
      \gamma(s,v)=[u_s,t_v]\bmod R D_i^*
                       \quad\text{in } A_iD_i^*/R D_i^*
                              \ \simeq\ x_i^\perp/F x_i .         \tag{359}
$$
Indeed the commutator lies in $U_j\cap Q_i$ since the two images commute, hence in $A_i D_i^*$ by (357). The denominator is normal in $T_*$ since $B_i$ fixes $x_i$. Changes of $u_s$ in its coset modulo $A_i D_i^*$ have no effect, since the transformations (354) act trivially on the displayed target. Changes of $t_v$ by $Q_i$ have no effect by (350). Nor does changing its $s$-coordinate in (354), by lifting that change in the abelian $U_j$. These checks give additivity in both arguments by the commutator identities. In particular, $h(v,0)h(w,0)$ and $h(v+w,0)$ need not coincide, but differ by just the allowed change.

Conjugate by a lift in $L_i$ of the diagonal transformation scaling $x_i$ by $\lambda$, its partner by $\lambda^{-1}$ and fixing $W'$, for $\lambda\in F^\times$. This normalizes $T_*$ by (345) and fixes the target of (359). The new lift of $h(0,\lambda^2 s)$ is still an involution or identity. **Any two such lifts** in $T_*$ of a given nonidentity $h(0,s')$ differ by an element of $A_iD_i^*$. In fact their difference in $Q_i/D_i^*=W_i$ is inverted by that transvection, hence fixed and in $x_i^\perp$. Thus the comparison of lifts applies without requiring the diagonal element to stabilize $U_j$ or $Q_j$. For $s=0$ use additivity. We obtain
$$
                           \gamma(\lambda^2s,\lambda v)=\gamma(s,v).
$$
Every binary bilinear map from $F\times F$ to $F$ has a unique expansion in $s^{2^a}t^{2^b}$ for $0\le a,b<k$. Independence is the polynomial root bound in the two variables, and the dimensions agree. Apply this to $v=t v_0$ and to each coordinate of the target. A nonzero coefficient would require
$$
                         2^{a+1}+2^b=0\pmod {2^k-1}.
$$
Reduce the two exponents modulo $k$. The resulting positive sum is at most $2^k$, and it cannot equal $2^k-1$ since the latter has at least three binary digits equal to one. This proves $\gamma=0$.

Consequently $[U_j,t_v]\le R D_i^*\cap U_j=R$ by (358) with indices exchanged. On $W_j$ the displacement of $\pi_j t_v$ is confined to $F x_j$, forcing $\pi_j t_v\in E_j$. Thus $t_v\in U_iQ_j$, which projects to $E_i$ at $i$. This is impossible for any nonzero $v\in V'$. The point case is excluded.

## 5. Checks and comparison

The argument applies to a point pair under automorphisms of $T_*$, with the given common type in (345). It allows the two transvection directions to be independently coordinated. The exceptional scalar equation does have a solution at $k=2$, for instance $a=b=0$. No exclusion at that field size follows from the proof.

The cancellation in (355) retains $F_j=K_j\cap Q_j$ throughout. Equality permits the two successive corrections of the representative. Treating $F_j$ as $U_j$ without a separate multiplier calculation would be unjustified. Likewise the map (359) uses the full intersection in (357). A comparison only between chosen lifts in $U_j$ would fail to justify the diagonal action. The polynomial estimate covers even the first value $q=8$, where a sum of two powers of two at most $4$ each cannot be $7$. All indices, module maps and commutator arrays are bounded by products of the two group tables and field powers of fixed degree.

The corresponding portions of the [pinned MS93 directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93) include the following. The point and full upper alternatives use the orthogonality test (351) in place of case-specific coordinate products. The final torus test uses the same two weights in all three alternatives.

| File | Git blob |
| --- | --- |

| S37Bad | 38e5eb39cbb729b1f47a17df20faaa79d1bfffda |
| S37Bad3 | 12f6069f7c8bf7878b316b3fd9cac7d7606d098f |
| S37Bad4 | e18a37442a61c76c4116c3d60c6449a50013b9f6 |
| S37Good | 7a1daa44f76055b7802493136bb908518d54c548 |
| S37GoodLine | 661af5d9c57bb31a07f779e306fd539298218b71 |
| S37Q1 | d0dbf15927642cce6a8a1a1c88904cfd60a9be9c |
| S37Tor | f3850c93637b25d43c8e52788ed8dff6dd2869f0 |
| S37SQ | 27ace28ae3091b9b0e6dce4aa137cd77d572bb36 |

Local inputs by SHA-256 follow.

```
MS-odd-radical.md 56D6DA77D8508A367DA674BD8CEDDFF803CDEA313427C77736083EAF31CCAA84
MS-symplectic.md 0F3021B869EBC642BCFF1D1BA511E5A10B6EB6B75BFA5922F85D19B88190C3C0
MS-two-sp.md 5F176EF209456084E1C811EF92A9FCFE654617283F4895D516D75734EB06BB71
EvenFour.md 02B7CB00232CF07071F2E9DD03DEBF0247FE96786760AA7633EACC93D615535F
```
