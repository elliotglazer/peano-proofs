# T01 · Characteristic, order and the first three layers

This is a research contribution for [Part VI](../../Abelian/PROJECT.md) at base revision `a353e318d13a88a08780c78c7e65853d8389bec6`. Scope is [T01](../../PLAN-30.md). Work here is for assembly and mathematical review, with no separate release, tag or public upload.

**Input for both theorems.** In $I\Sigma_1$, take any nonabelian simple table $G$ of size $N$, a marked involution $t$, and an isomorphism

$$
H=C_G(t)=\langle t\rangle\times(L\rtimes\Gamma),
\quad L=\mathrm{PSL}_2(q),\quad q=p^f>5,\quad q\equiv3,5\pmod 8,
$$

where $\Gamma$ is a group of field automorphisms of odd order $g\mid f$. The coordinates on $L$ come with the marking. Write $r=[G:H]$. This is the output shape of VI.1.3, or a fresh instance such as a model table. No hypothesis on classification of proper sections is used.

**T01-C.** Then $p=3$, $f$ is odd and $f\ge3$. Supply the descent at a subgroup of prime order in the field group, including the case of subfield size three, and the rotation action to T02. In particular $q^2\mid gr$ and four distinct ordinary irreducibles share degree $gr(q-1)/q^2$ outside $(q,g)=(27,3)$. See [the rotation proof](01-rotation.tex) and [the characteristic proof](02-characteristic.tex). The intervening [split torus theorem](../T02/01-torus.tex) uses these results and applies also at $g=1$.

**T01-U.** If $g=1$, then $|G|=q^3(q-1)(q^3+1)$. For any ordered pair of distinct projective points of $L$, let $X$ be the translations at the first, $V$ the square multipliers, $s\in L$ an involution interchanging the pair, $T=V\times\langle t\rangle$. Use the two Hall tori to derive [the order and signed character data](03-order.tex), [the following action](04-action.tex) and [coordinates](05-law.tex). There exists a Sylow three-group $U$ with $N_G(U)=U\rtimes T$, whose coset action is faithful doubly transitive of degree $q^3+1$, $U$ regular away from its fixed point, $T$ the ordered pair stabilizer, $s$ interchanging the two points. With $Z=Z(U)$ and $M=X\times Z=U'=\Phi(U)$, for every $x\in X^\#$ and $y\in U-M$,

$$
 C_G(x)=C_G(X)=M\rtimes\langle t\rangle,\qquad
 C_G(y)=Z\langle y\rangle,\qquad |C_G(y)|=3q,\qquad [U,M]=Z.
$$

Use left actions. There are coordinates on $U$ over $\mathbf F_q$, first axis $Z$, second $X$, and a scalar labeling $w\mapsto [w]$ of $T$, $[-1]=t$. For some $\sigma=3^j$ with $1\le j<f$, $(j,f)=1$, $(\sigma+1,q-1)=2$, $(\sigma+2,q-1)=1$,

$$
\begin{aligned}
 (x,y,z)(x',y',z')={}&
 (x+x'+zy'+z^2(z')^\sigma+z^{\sigma+1}z'-z^\sigma(z')^2,\\
 &\quad y+y'+z^\sigma z'-z(z')^\sigma,\ z+z'),\\
 [w]\,(x,y,z)[w]^{-1}={}&(w^{\sigma+2}x,w^{\sigma+1}y,wz),\\
 (x,y,z)^3={}&(z^{\sigma+2},0,0).
\end{aligned}
$$

T02 may use T01-U on smaller eligible marked simple sections with $g=1$. T03 uses the signed positions and action to determine $j$ and compare actions. T04 must check the model and transport the faithful actions to obtain the actual tag $2$ list at $(14,0,3,f)$. No catalogue answer is inferred here just from an order or group law. Constructions and checked dependencies, including section induction and the replay of VI.14.1, are recorded in [Checks](Checks.md). [Five](Five.md) gives an alternative proof of the only restriction needed from that enumeration.
