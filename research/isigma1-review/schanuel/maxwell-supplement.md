# A completion issue for the Maxwell formula

17 December 2026 UTC. Review supplement, separate from the proposed proof. The assembly S and companion E are identified in [01-arithmetic.md](01-arithmetic.md). This note addresses S 9403–20. The issue concerns what may be asserted on the full fixed locus in the pad completion. The restricted formula used on the localized nodes is simpler.

* [A, §§D1–D6 and E1–E7](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L7556-L9834), SHA-256 d64a5cd89ef50873c2619a3e85d5bc05fe3cc1f5b1ad7ab1a95e39b751949f9c. Its Maxwell speed lemma at 9607–49 has a localization hypothesis.
* [V, X2](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L16003-L16180), SHA-256 7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7. The sentence introducing (X.6) at 16056 likewise specifies a localized Maxwell state.
* [PA, Maxwell projection and numerical localization](../../../verification/r32/earlier/schanuel-review.tex.txt#L8700-L8749), SHA-256 4426c86f02ac009d1aa1f0544477612e5ddae2ad84778ec172dd98fdd74d99e3. Compare also lines 10805–25. The stated computation uses the length change in the preceding argument.

## SI-X1. What needs proof

Use $m$ real coordinates, even $m$ in the complex case. Write $[l,u]$ for the cap interval, $T=u-l>0$ and $g_s=e^s\,\mathrm{Id}$ in label coordinates. A Maxwell state $x$ is one for which each $x^{\otimes d}$ is fixed by the orthogonal or respectively unitary changes mixing the $d$ copies. We seek
$$
  D(g_s x,g_t x)=mT\log\big(\sqrt{e^{2s}+e^{2t}}/e^s\big).
  \tag{1}
$$
For localized $x$, rotate the row $(e^s,-e^t)$ to $(\sqrt{e^{2s}+e^{2t}},0)$ on the input. The quotient is $g_{\log\sqrt{e^{2s}+e^{2t}}}x$ by flag equivariance and the split calculation. Its length subtracted from the target length gives (1) by S 8996–9002 and 9198–9200 with exponential approximation in the common bands. This proof uses only those prior rules.

For a general completed point the two separate lengths need not be available. Mere lower semicontinuity of $D$ from fixed bands gives an **upper** bound on limits, even if there is a dense localized Maxwell subfamily. It does not supply equality. A short amendment to S 9403 is to state (1) on localized Maxwell inputs, with the corresponding orbit speed bounds also on limits of such points by continuity of the group action. Here is a longer resolution covering the whole locus, using only the preceding finite register and pad constructions. In particular it avoids any density assumption on the localized fixed points. The elementary estimate below can also simplify the routing argument of S 9127–40.

## SI-X2. Entropy price of a permutation with a cold factor

Let the state be $a\otimes c_l$ on $V,U$, with $a$ capped, where $V$ is a finite abelian label group and $U$ a uniform auxiliary alphabet. For a permutation $\pi(v,u)=(v',u')$ put $\Delta(v,u)=v'-v$. With entropy in nats under the uniform label law, the displacement satisfies
$$
            d(\pi(a\otimes c_l),a\otimes c_l)
                    \le 4T\sqrt{H(\Delta)} .
  \tag{2}
$$
A single label alphabet corresponds to one copy before any replica normalization. A simultaneous calculation with metric squares divided by $N$ divides the entropy on the right by $N$ as well.

First observe that a gate fixing a product when a distinguished fresh coordinate $Z$ is cold costs at most $2T\sqrt{H(E)}$ after heating just $Z$ to $u$, if the gate changes the value of $Z$ by $E$. Indeed compare the two flows from the same starting point toward the $Z$ reading and its transform. Each of the two $Z$ values is recoverable from the other and $E$. Their conditional entropies are at most $H(E)$, so S 8474–78 and 8491–93 apply. A permutation and its inverse have equal displacement at the input and the same bound.

Take $Z=V$ fresh and hot. The shear $L(v,u,z)=(v+z,u,z)$ fixes the product by the upper cap. Use the two gates
$$
\begin{aligned}
 \sigma(v,u,z)&=(v,u,z+\Delta(v,u)),\\
 C(w,u,z')&=(w,\pi_U(w-z',u),\,z'-\Delta(w-z',u)).
\end{aligned}
$$
At a fixed $w$ the latter is a permutation of $(u,z')$, since its last coordinate is $w-\pi_V(w-z',u)$. Both fix the input with $Z$ cold. For $\sigma$ use lower control by $V,U$, and for $C$ use control of the pair of cold labels by $V$. Both changes to $Z$ have entropy $H(\Delta)$ since $w-z'$ is uniform and independent of $u$. Now $C L \sigma(v,u,z)=(v'+z,u',z)=L(\pi\times1)(v,u,z)$. The triangle inequality for displacements proves (2). For a trivial $U$ and a permutation of $b$ bits supported on a fraction $\epsilon$ this gives the bound with entropy at most $H_2(\epsilon)+\epsilon b\log2$ when the support is exactly $\epsilon$. With a hot control use it as an additional component of $V$ with difference zero there, so no control size enters. For a matching of one fixed difference replace $b\log2$ by $\log2$.

## SI-X3. Uniform tails for rotations of arbitrary localized products

Let $z$ be any localized pad point. For each dyadic $N$ take $z^{\otimes N}$, rotate the copies by any real orthogonal $N\times N$ matrix $G$, and refold the $N$ copies at any given insertion position. We require only real rotations, also in the complex case. The outputs have common exponential localization bounds depending on $z,m,T$ but independent of $N,G$ and the insertion. For fixed $N,G$ first work on canonical restrictions of radius $n$, letting $n$ increase at fixed $N$ and fixed tail depth $i$. Use normalized squared distances and entropies divided by $N$. The implementation of $G$ on the grid has linear part $G$ repeated on the $m$ components. The inverse uses $G^{-1}$. At this fixed dimension the number of piece boundaries is bounded, the physical mesh is $2^{-n}$ and the side is $2^n$. Exceptional grid flags and their full codes contribute $o(1)$ to entropy as in S 9142–77 and A 9696–9732. One can, in particular, encode every failure on a separate flag and assign zero correction to it for the moment estimate. This does not assume small second moments of the full exceptional words. All estimates below keep $i$ fixed when discarding these failures.

Here is the scalar count used twice. A predicted position and a uniform true position with mean squared discrepancy at most $d^2$ per coordinate give corrections of mean square at most $2+2d^2/b^2$ to block indices of side $b$. When $d\le b$, the mean fraction changing blocks is at most $3\sqrt{d/b}+o(1)$. Split at displacement $\sqrt{db}$, using the square bound on the large changes and the uniform boundary strip of width $\sqrt{db}$ on either side for the remainder. The same estimates apply to a coordinate selected uniformly among all $mN$ positions even if the separate errors are not uniformly bounded. For an integer correction of second moment $A$ and nonzero probability $v$, its entropy is at most
$$
 H_2(v)+v(\log5+\log(1+A/v))\le(5+2\sqrt A)\sqrt v .
$$
Compare its conditional law with the weights $1/(5(1+j^2))$ on nonzero integers. Their total is at most one by summing the inverse squares. The information inequality follows by applying $\log s\le s-1$ and summing. Use concavity of the logarithm and $\log(1+t)\le2\sqrt{t}$. Subadditivity and concavity bound the entropy of the correction vector by $mN$ times the entropy of the random coordinate. These estimates are finite. Signed integer block differences suffice even if the group difference is reduced modulo the block count.

Put $j=\lfloor i/2\rfloor$. The old state on each wire list can split off its high part from $j$ with exponentially small error in $i$, by comparison with its radius $j$ approximation extended by the two anchor tails. Similarly it can split off the low part below $-j$. In the latter case take the retained component **capped in its own cyclic groups** by applying the corresponding fixed-coordinate grading to the canonical input. This at most doubles the error, since the split approximation is fixed in those coordinates. The errors retain their size in the normalized product metric, by the product formula.

For the high estimate add the new digits from position $i$ to a fresh hot tail. On the preimage of the permutation the translation to be added is a function of the original label $X$. Predict the rotated label from its old high digits starting at $j$, using the affine model at a lower corner of a physical cube of side $2^j$. Cubes meeting a boundary have vanishing probability as $n$ increases at fixed $N,i$. Off the exceptional flags the root mean square position error per coordinate is at most $2^j+o(1)$ by orthogonality. With block side $b=2^i$ the normalized correction entropy tends to at most $C_m e^{-ci}$. The prediction gate fixes the split approximation, as it permutes the fresh hot tail under control of a hot tail. For the correction use the observation preceding (2) on the genuine capped input. It fixes with the fresh target cold by lower control. Thus the high addition has exponentially small displacement uniformly after normalization. For the high swap use the reverse shear on the nearby capped representatives of the rotated point. Such representatives exist for each fixed $N$ by S 9170–77. Addition into the high part is a translation on the entire cyclic group, so this reverse shear fixes a capped output. The signed swap is a product of three shears and gives the splitting by S 8440–44.

For the low estimate swap all the new digits below $-i$ with a fresh cold tail, and pull the swap back under the implementing permutation. In the new coordinates the two points lie in the same cube of side $2^{-i}$ and both are uniform. Except for negligible flags they lie in one inverse piece, giving root mean square difference of the two old labels at most $2^{-i}+o(1)$ per coordinate. For $b=2^{-j}$ the induced change of the old block indices has normalized entropy bounded by $C_m e^{-ci}+o(1)$. Replace the original input by its low split approximation above. In (2) take $V$ to be the old digits from $-j$ up and $U$ the union of the old low bits and the fresh cold bits. No control of the changes in $U$ is necessary. This proves the normalized low swap estimate. Return to the original input by isometry.

After taking the band limit for each fixed $N$, these two estimates persist at every fixed restriction, by grading the comparison products. The high and low estimates together give a capped approximation on the intervening band with at most a constant times their sum. In detail, split off one end and replace the remainder by the corresponding capped grade at cost at most twice the first error. That remainder inherits the second splitting bound by applying its contraction to the other comparison product. Split off the second end in the same way. Refolding respects the cap tests and product tails by their literal grouped form. This proves the claim with constants independent of $N$. The same bounds hold on the closed convex hull of any of these families by using the large-band approximations on a common band first. The proof uses the estimates at fixed end depth $i$ and then at any specified finite band. No estimate interchanges the band limit with an unbounded replica limit.


## SI-X4. A localized approximation with a prescribed rotational defect

Fix a Maxwell state $x$, a positive distance allowance $\epsilon$ and a dyadic number of blocks $d\ge2$. There are localized $y$ within $3\epsilon$ of $x$ for which $y^{\otimes d}$ has arbitrarily small simultaneous $O(d)$ displacement. **The localization constants of these $y$ can be fixed before prescribing the displacement.**

Take a certified localized $z$ with $d(x,z)<\epsilon$. In the ambient pad also take a bounded-birth, finite-band approximant to $x$ within $\epsilon$. This second approximant need not be capped. Its existence follows by finite approximation in the ambient parallel sets, including approximation by bounded-birth terms there (S 8389–8405, 8450–8503). Fix an insertion later than this birth. Refolding $N$ external copies at that insertion, for any dyadic $N$, gives
$$
       d(R_N x^{\otimes N},x)\le 2\epsilon ,
$$
by the exact finite equality and the normalization of squares in S 8381–87. Here $R_N$ is the refolding map on the whole $N$-fold wire list. Compare A 9288–9309.

In the unfolded list use the metric $d_N$ divided by $\sqrt N$. Let $w_N$ be the center minimizing the squared radius $r_N^2$ of the $O(N)$ orbit of $z^{\otimes N}$. Then
$$
 r_N^2+d_N(w_N,x^{\otimes N})^2\le\epsilon^2.
$$
Indeed $x^{\otimes N}$ is fixed and is a competitor of squared radius at most $\epsilon^2$. For a center $w$ of a maximum $F$ of distance squares the inequality $F(w)+d(w,v)^2\le F(v)$ follows by applying strong segment convexity toward $v$ at small positive fractions. To compute the center here use finite nets on the orbit, S 4901–5006. Orthogonal matrices are products of a bounded number of plane rotations and signs by elimination, so rational nets and S 9179–83, 9217–31 give the nets with actual distance error bounds. Bound the working ball using one orbit point and the orbit diameter estimate $2\epsilon$. Increasing precision gives Cauchy centers by strong convexity. The minimizer is unique and fixed by the group. The finite optimizer can be started at the identity image with a ball containing the orbit hull. Its steps use only segments toward orbit points and final averages, so the center belongs to the closed convex hull. By SI-X3 the refolded $y_N=R_N w_N$ have common localization bounds, and $d(y_N,x)\le3\epsilon$.

Inside $O(dN)$ use the subgroup $O(N)^d$. The center of its orbit is $w_N^{\otimes d}$, with squared radius $r_N^2$. One can first retract onto the split product by S 9292–9301. On the product the maximum of the mean of the $d$ squared errors is the mean of the $d$ maxima, since the group elements in the respective blocks may be chosen separately. The same conclusion follows with finite nets. Thus
$$
 d_{dN}(w_N^{\otimes d},w_{dN})^2\le r_{dN}^2-r_N^2.
$$
For any $\delta>0$ try $N=d^j$ successively. Since $0\le r_N^2\le\epsilon^2$, more than $4\epsilon^2/\delta^2+2$ trials and errors below $\delta^2/16$ on the individual squared radii suffice to find a difference at most $\delta^2$. Every rotation mixing the $d$ blocks fixes $w_{dN}$. Consequently
$$
       d(Oy_N^{\otimes d},y_N^{\otimes d})\le2\sqrt d\,\delta
                        \qquad(O\in O(d))
   \tag{3}
$$
in the unnormalized $d$-block metric, by refolding within each block. The real rotations intertwine with this operation by the repeated grid permutations in A 9300–09. Only changes of absolute determinant one are involved in (3).

## SI-X5. An upper bound at each band

For a finite common band $I$ take $X_i$ the labels of the independent factors $\rho_I g_{s_i}x$, meaning the product state. In formulas $h$ denotes the reading on this product, so a full factor has $h(X_i)=-\ell(\rho_I g_{s_i}x)$. For integers $R_i$ with one pivot $R_0=1$ put
$$
     \sigma^2=\sum_i R_i^2 e^{2s_i},\qquad k=mT.
$$
We claim
$$
      h\Big(\sum_i R_i X_i\Big)-h(X_0)
               \le k\log(\sigma/e^{s_0}).
      \tag{4}
$$
An opposite overall sign does not affect a positive reading. Pad to dyadic $d$ by zero coefficients.

First use a localized point $y$ in place of $x$. The left side is a shear defect into factor zero. It is bounded by the defect on a sufficiently large common band up to an arbitrarily small error. In fact S 8981–95 applied to both digit flags gives that comparison for the restrictions of the large representatives. Those converge on $I$ by contraction. This uses no transitivity assumption for the canonical restrictions. As the radius increases, the large-band defect is the difference
$$
      \ell(g_{s_0}y)-\ell\big(Q_R(\bigotimes_i g_{s_i}y)\big)
$$
up to vanishing error. Here $Q_R$ grades out the first coordinate after the shear adding the remaining terms of the row. The first-coordinate length is the negative reading by S 8903–15. The shear is integral unimodular. Hence it commutes with the canonical restrictions on capped inputs (S 9198–9202). Coordinate grading on the large-band representatives and then extension by product tails approximates the pad grading exponentially by contraction and tensorization. For the length, the finite Lipschitz loss is only $O(\sqrt n)$ at radius $n$, as in S 9091–98. Both lengths have the same exterior reference on the $m$ real wires.

Choose $O$ with first row $(R_i e^{s_i}/\sigma)_i$. The real flag rule in S 9235–38 identifies the second output with $g_{\log\sigma}$ applied to the first-coordinate grade of $Oy^{\otimes d}$. Indeed the two quotient matrices agree, and a linear change acting trivially on a quotient does not affect its grade, by the shear and section rule and a change on the kernel. If $y=y_N$ from SI-X4, this output has distance at most $2\sqrt d\,\delta$ from $g_{\log\sigma}y$ by (3). Both have common localization bounds independent of $\delta$, by SI-X3–4 and the fixed matrices and flag. Thus choose a common length band by S 9091–98 first. At that fixed radius $n$ the length discrepancy is bounded by the two tail errors plus $\sqrt{2nm\log2}\,2\sqrt d\,\delta$. Now make $\delta$ small. The length difference with $g_{\log\sigma}y$ in place of the actual output equals the right side of (4) by S 9198–9200.

Finally the finite test on $I$ is continuous, with Lipschitz constant at most $2\sqrt{md |I|\log2}$ in the common input, by contraction, isometry, the product metric and the two reading speeds. First choose $\epsilon$ for this test, then choose $z$ and the common localization bounds, then $n$ and finally $\delta$. This proves (4) at $x$. The same proof with a different fixed band in each scalar coordinate is valid. In the comparisons below the common bands alone suffice.


## SI-X6. Two compatible quotient readings with a power-of-two determinant

Here and below the constants in $o(1)$ concern a **fixed** finite set of factors, powers, coefficients and scales. Use a band $I=[-n-j,n-j)$ with $0\le j\le n/2$ integral, allowing both $n,j$ to vary. All $o(1)$ assertions hold uniformly in this range of $j$. Thus every band contains a symmetric band of radius $\lfloor n/2\rfloor$. Write $L=2n$ for its number of bits per scalar. Let $X,Y,Z$ be independent factors at logarithmic scales $s,t,w$ respectively on $I$. Use per-scalar arithmetic modulo $2^L$. For positive odd $p,q$ with $p+q=2^b$, set
$$
        U=X-Y,\qquad V=pX+qY .
$$
Once $L>b$ we have
$$
\begin{aligned}
 h(U)+h(V)&\ge h(X)+h(Y)+kb\log2-o(1),\\
 h(V+Z)+h(V-Z)&\ge h(V)+h(Z)+k\log2-o(1).
\end{aligned}
 \tag{5}
$$
In particular the second inequality does not require a separate localization statement about the joint reading $V$ on $X,Y$.

For the first inequality choose common coordinates
$$
     A=U\bmod 2^b,\quad B=\lfloor U/2^b\rfloor,\quad
     C=\lfloor V/2^b\rfloor,\quad
     D=\lfloor Y/2^{L-b}\rfloor .
$$
These are bijective coordinates. $V\bmod 2^b=pA\bmod 2^b$, and $V=pU+2^b Y$ determines the remaining bits of $Y$. The positive $U,V$ directions are the $AB,AC$ directions in the common anchor flat because $p$ is odd. For a flat direction $v$ let $h(v)$ be the scaled Busemann reading in that direction. The subtracted squared-distance comparisons of S 8967–74 give subadditivity on a flat. Indeed for the point $r(v)$ of the flat, $d(a,r(v))^2-\|v\|^2$ is convex by segment comparison, and after scaling and passage along rays the function is positively homogeneous. Thus
$$
 h(X)+h(Y)\le h(U)+h(V)+h(-A)+h(D),
$$
where $-A$ is the negative velocity on the $A$ factor of **this particular flat**. It is not the positive reading of the negated label. The top $b$ bits of $Y$ can be split off at temperature $u$ with $o(1)$ error. This follows by comparison with a fixed approximation with exterior anchors and then increasing that fixed approximation. Thus $h(D)=-umb\log2+o(1)$ by the fixed reading speed. We show that
$$
                   h(-A)=lmb\log2+o(1).
                   \tag{6}
$$

Here is the required dependence on the complementary coordinates. Put $c=\lfloor n/2\rfloor$. Call a cell the set with all original digits except the bottom $c$ in each scalar prescribed. In each cell $A$ is uniform since $c\ge b$. A column holds $B,C,D$ fixed and varies $A$. Along one column the ordinary representative changes in $U,V$ are bounded by $2^b$. Consequently the change in $Y$ modulo $2^{L-b}$ is bounded by $1+p$, and $D$ stays fixed. Except near a cell boundary, $Y$ changes by at most this bound as an ordinary representative. Then $X$ changes by at most $1+p+2^b$ modulo $2^L$. Hence all but a fraction $O_{p,b,m}(2^{-c})$ of columns lie in single cells. To see the count, a label farther from every cell boundary than twice these fixed bounds is in a good column, since $2^c$ divides $2^{L-b}$. The union bound on the uniform labels suffices.

Keep each good column. In each cell the unused positions have exactly the same count for every $A$, since good columns use one each. Distribute the remaining column names among these vacancies, keeping the same assigned cell for each value of $A$. This is a permutation of the coordinate chart supported on the bad fraction. When transferred to the original alphabets it moves the capped product by $o(1)$ by (2), since the logarithm of its full alphabet size is $O_m(n)$ and the support is exponentially small. It therefore changes the negative reading by $o(1)$ at its **fixed** speed $\sqrt{mb\log2}$.

In the modified chart the cell name is determined by the complement alone. Enumerate the columns within each cell using a common alphabet of the same size. Relabeling the complement affects neither direction on $A$. Now replace the product by the canonical representatives on the bands omitting the bottom $c$ digits, extended by those digits at $l$. This has $o(1)$ cost by convergence of the restrictions, uniform since the reduced bands still contain growing symmetric cores. The retained factors are capped in their own groups. Therefore the cell name may control any permutation of the fresh cold digits, by S 8529–44. Within a cell, the coordinates $(A,\text{column index})$ are just such a permutation of the cold digits. This proves (6). The first inequality of (5) follows, with $k=m(u-l)$.

For the second inequality, keep a complement $K=rX+aY$ with $pa-qr=1$, possible since $\gcd(p,q)=1$. On $(V,Z)$ use the pair $V-Z,V+Z$, with $b=1$ and pivot $p=q=1$ in the preceding coordinate argument. Give $K$ velocity zero throughout. The total positive direction is the joint reading of $V,Z$, equal to $h(V)+h(Z)$ by tensorization. The top bit is now from $Z$. As the shared bottom bit varies, $K$ stays fixed and the bounded change in $V$ gives bounded changes in $X,Y$ modulo $2^L$ by the integral inverse with entries $a,-r$. Thus the same column count works on the original three-block cells. The shared low bit is uniform on those cells, for instance by varying $Z$. The small permutation and cold control arguments apply to the original three capped factors, proving the second assertion of (5).

## SI-X7. The return row

Write $g_v=e^v\,\mathrm{Id}$ as before and set
$$
       \ell_I(v)=\ell(\rho_I g_v x),\qquad
       F_I(v)=\ell_I(v)+kv,\qquad
       U(s,t)=\tfrac{k}{2}\log(1+e^{2(t-s)}).
$$
Take $w=\frac12\log(p^2 e^{2s}+q^2 e^{2t})$ in (5). At the pivot $Z$, (4) gives $h(V\pm Z)\le h(Z)+\tfrac{k}{2}\log2$. Cancel with the second line of (5) to obtain $h(V)\le h(Z)+o(1)$. The first line now gives
$$
\begin{aligned}
 D_I(s,t)&=h(X-Y)-h(X)\\
         &\ge \ell_I(w)-\ell_I(t)+kb\log2-o(1)\\
         &=U(s,t)+F_I(w)-F_I(t)-E-o(1),\\
 E&=\tfrac{k}{2}\log\left((1+e^{2(t-s)})
             \left((p/2^b)^2 e^{2(s-t)}+(q/2^b)^2\right)\right).
\end{aligned}
 \tag{7}
$$
The quantity $E$ is nonnegative by Cauchy's inequality and can be made arbitrarily small by taking $p/2^b$ odd dyadic near $e^{2t}/(e^{2s}+e^{2t})$. Also $D_I(s,t)\le U(s,t)$ by (4). Consequently the same argument at **any** fixed pair of scales gives
$$
                        F_I(w)\le F_I(t)+E+o(1).
 \tag{8}
$$

To reverse the loss in (7) it suffices to apply (8) once more, returning to $t$ up to a dyadic shift. Put $z=e^{t-w}\in(0,1)$, since $p,q\ge1$. Choose $q'/2^{b'}=\alpha$ odd dyadic arbitrarily near $z^2$ with $0<\alpha<z$, and $p'=2^{b'}-q'$. Set
$$
       t'=w,\qquad e^{2(s'-t')}=(z^2-\alpha^2)/(1-\alpha)^2 .
$$
Then $w'=t+b'\log2$ exactly, and $E'$ for these data tends to zero as $\alpha$ tends to $z^2$, since at $\alpha=z^2$ the chosen ratio is $\alpha/(1-\alpha)$. Thus by (8)
$$
                F_I(w)-F_I(t)\ge
                F_I(t+b'\log2)-F_I(t)-E'-o(1).
 \tag{9}
$$
Both rows and all their scales are fixed before taking long bands.

Finally let $P$ be the step, cold below position zero and hot at and above it. Only its ambient distance and its separate finite readings are needed. Put
$$
  B_j=\ell_{I_j}(t)-\ell(\rho_{I_j}P),
        \qquad I_j=[-n-j,n-j).
$$
Then $|B_j|\le\sqrt{2nm\log2}\, d(g_t x,P)$ by the reading speed. Literal dyadic translation intertwines canonical restriction with translation of the band, first on the fixed finite presentations and then by contraction (A 9256–65). Therefore, for $0\le j\le\lfloor n/2\rfloor$ and $n$ large compared with $b'$,
$$
    F_{I_j}(t+b'\log2)-F_{I_j}(t)= B_{j+b'}-B_j .
$$
The reference length decreases by $kb'\log2$, accounting for the sign. The average of the right side is bounded in absolute value by $2b'\sqrt{2nm\log2}\,d(g_t x,P)/(1+\lfloor n/2\rfloor)$, which tends to zero. By (7) and (9) the average of the corresponding finite defects is at least $U(s,t)-E-E'-o(1)$. In particular some single finite band has this lower bound. As $E,E'$ were arbitrary and (4) supplies the opposite bound at **every** band, this proves (1). The proof did not take a signed difference of two potentially unnamed suprema, assume an additive character on an external cut or require comparison of a localization rate with the rate at which the fixed locus is approached.


## SI-X8. Arithmetic scope and downstream use

All assertions above refer to one current pad as in S 9063–89. No projection was made in an old space and then declared onto the newly fixed points of a smaller cut. In particular the center of SI-X4 uses a **bounded** orbit for fixed $N$, sampled by an explicit finite orthogonal net with its modulus. For $d,\epsilon,\delta$ fixed, the whole array of possible $N$ has a primitive recursive bound. Its input is the one certified $z$. Compute all finite radius tests on this array using the common distance records, the old grid chart bounds, and the finite optimizer, with all permissible nearly active branches available. Maxima and approximate comparisons use rational slack. One can use the Cauchy center notation by S 4990–98, or retain enough accuracy on each test and allow a further arbitrarily small error in (3). Every point of the finite optimizer belongs to the orbit hull so this last change does not alter the uniform localization. The competitor comparison with $x$ is valid by approximating $x$ to a single accuracy for the resulting finite family. Comparison with an arbitrarily given $x$ does not assume an enumerated net of *Maxwell* inputs.

The lower argument uses only a fixed number of scales and two sets of row coefficients. The positive margins needed to choose the odd dyadics and the scale in (9) are available by strict tests on the given scales, using rough integer upper bounds on their magnitude. Alternatively choose those scales algebraic up to the prescribed positive slack and take limits at the fixed test positions. At the averaging step one cannot replace an estimate whose error merely vanishes with an estimate vanishing faster than an arbitrary rate. Here the errors of (5) are uniform over the sliding list by a single fixed approximation on an inner band for each of the finitely many inputs. The error in testing (6) multiplies only a fixed reading speed. The only growing speed in the final telescope is $O(\sqrt n)$, divided by a list length of order $n$. For actually summing approximate readings on that list, first fix $n$ then approximate the inputs at a common finer accuracy for those finite tests. Each whole list can be generated with numerical indices at the fixed levels already used for restriction and readings. No induction on a predicate quantifying over arbitrary completed states is required.

Alternatively, the upper part SI-X2–5 by itself suffices for the orbital estimates. Apply the shear bound on canonical restrictions and (4) with a sign change and the source scaled by $|z|$ to obtain squared displacement $\le kT\log(1+|z|^2)$, since phases fix the state. The value $z=0$ gives identity. The shear of size $2\sinh t$ has singular values $e^t,e^{-t}$ up to order. Hence $d(x,g_t x)\le C T\sqrt m\min(|t|,\sqrt{|t|})$, and singular value decomposition on any fixed number of copies gives local Lipschitz bounds as in A 9636–49. These estimates do not require individual lengths at the completed state. The simpler localized-length proof SI-X1 applies unchanged wherever localization is actually supplied. This supplement changes no proposed manuscript and is offered for independent scrutiny.


## SI-X9. An unfolded variant avoiding a birth assumption

An independent review suggested this simplification of SI-X4–5. It gives (4) directly and is my preferred proof if an ambient bounded-birth approximation to an inherited point is in question. In particular it works even when the birth indices of the original representatives no longer belong to the current cut.

Leave $w_N$ unfolded, using $d_N=d/\sqrt N$ throughout and dividing every entropy, length and defect by $N$. The center and subgroup calculations in SI-X4 then give, with no refolding step,
$$
 d_N(w_N,x^{\otimes N})\le\epsilon,\quad
 d_N\big((O\otimes1_N)w_N^{\otimes d},w_N^{\otimes d}\big)
             \le 2\sqrt d\,\delta .
$$
Here the metric on $d$ blocks is still divided by $\sqrt N$, and the second assertion holds simultaneously for $O\in O(d)$ by comparison with $w_{dN}$. The canonical band test on $x^{\otimes N}$ gives exactly the scalar test on $x$ after division by $N$. Each of the two lengths entering a defect has normalized reading speed $\sqrt{m|I|\log 2}$ with this metric. Apply the proof of SI-X5 on $N$ wires per factor, with $R_i$ acting on the entire $i$-th block. Its finite-test comparison therefore costs at most $2\sqrt{md|I|\log2}\,\epsilon$. The statement is for each fixed finite $N$, including a nonstandard value.

For the requisite uniform tail estimate the argument of SI-X3 applies to already jointly localized $mN$-wire lists in the normalized metric and to arbitrary determinant-modulus-one matrices with operator and inverse norms bounded by a common number $C$. Indeed the two replacements of orthogonality there only change the upper bounds on root mean square displacement to $C2^j+o(1)$ and $C2^{-i}+o(1)$. The cube count and entropy of a random coordinate have identical proofs. Exceptional pieces go to zero first for **each fixed** $N$. All other arguments use normalized distances or normalized entropies, and the same proof applies on $d$ blocks with a factor depending on $d$. Coordinate grading preserves common tail bounds by contraction on each joint approximation and exact grading of the product tails. For the dilation $g_s$ on a full block, balance against $g_{-s}$ on an independent copy, then take the relevant factor. The balanced matrix has norm and inverse norm at most $e^{|s|}$ independently of $N$. The fixed block shear, orthogonal change and all needed flags are therefore covered. The determinant contribution to the length under $g_{\log\sigma}$ before division is $-NmT\log\sigma$, with the same decrease convention as in SI-X5. After division the right side of (4) is unchanged. Choose the length band by these uniform estimates before $\delta$, then carry out the finite center trials. This proves (4) and leaves SI-X6–8 unchanged without using the first refolding paragraph of SI-X4.


Two scope details from the further check. The alphabets used in SI-X2 have the available dyadic cardinalities of the register construction, as in A 7671. The two optimization errors in SI-X7 are explicitly
$$
 E=\frac{k}{2}\log\left(1+\frac{(1+r)^2}r(a-1/(1+r))^2\right),
 \qquad E'=\frac{k}{2}\log\left(1+\frac{(\alpha-z^2)^2}{z^2-\alpha^2}\right)
$$
where $r=e^{2(s-t)}$, $a=p/2^b$. Both can be bounded at the chosen fixed tolerances before the band comparison. For another reduction of the uniform tail requirement, $w_N^{\otimes d}$ belongs to the closed convex hull of the $O(N)^d$ orbit of $z^{\otimes dN}$ by the same split center argument. Its block rotation is therefore in the full $O(dN)$ orbit hull. One can cancel the two fixed dilations in the length comparison separately at each fixed $N$ by the determinant law. Then only the lengths for $w_N$ and the first-coordinate grading of its rotated tensor power require uniform tails. SI-X3 just for rotations followed by coordinate grading suffices.

