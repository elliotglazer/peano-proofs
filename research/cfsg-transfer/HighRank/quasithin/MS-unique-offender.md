# A single projected offender at an incidence

This is a geometry and module lemma used to exclude the exceptional linear alternatives at critical distance greater than two. It is stated for reuse when the simple quotient has not yet been identified. Assume PUHyp, use [MS-offenders](MS-offenders.md), and put $d=2n$ with $n\ge2$. We count distances in **steps** between $M$-vertices, one step through a single incidence. We write $\ {}^g A$ for transport by left conjugation.

In fact
$$
                      d_X^{\rm path}=d_U^{\rm path}=d .            \tag{326}
$$
Indeed at the first pair for $X$ the element group $X_b$ acts nontrivially on $U_a$ by (310). Thus $U_a\not\le Q_b$, since $X_b$ centralizes $Q_b$. This gives the reverse inequality in (311). At distance $n$ a pair is critical exactly when $[X_a,X_b]\ne1$, using (310) and the endpoint stabilizers. This is symmetric. All pairs at distance less than $n$ satisfy $X_a\le Q_b$ and commute.

## 1. Hypotheses and conclusion

Suppose the following conditions hold for every incidence $\rho$ at $a$. Denote its common subgroup by $T_\rho$ and the quotient map by $\pi_a:M_a\to M_a/Q_a$.

1. For all critical pairs $a,b$ through $\rho$ at $a$, the image $\pi_a X_b$ is the same nontrivial subgroup $E_{a\rho}$ in $T_\rho/Q_a$.
2. In $T_\rho/Q_a$ the centralizer of $E_{a\rho}$ lies in $E_{a\rho}$.
3. $R_{a\rho}=[X_a,E_{a\rho}]$, calculated by the action on $X_a$, is not normal in $M_a$.

Then $n=2$. At every vertex $a$ let
$$
                      W_a=\langle X_j : j=a
                                \text{ or a neighbor in steps}\rangle .
$$
There is a binary quotient $B$ of $W_a$ stable under $M_a$, with a nonsingular invariant alternating pairing, nontrivial $L_a$ action, and
$$
                      d_B(X_b)\le \log_2 |E_{a\rho}|               \tag{327}
$$
for any critical $a,b$ through $\rho$. The action here is by the actual $X_b$, since $Q_a$ need not act trivially on $B$. On every simple $M_a$-factor it acts through $E_{a\rho}$ since a normal 2-group acts trivially on a simple binary module by fixed points. The pairing is obtained on one quotient, the same for all the pairs at $a$.

## 2. Rotation

For a critical path $a=a_0,a_1,\ldots,a_n=b$, write $\rho$ for the first incidence, $b^-=a_{n-1}$ and $R=R_{a\rho}=[X_a,X_b]$. The opposite description is $R=R_{b\rho'}$ at the last incidence. In particular $R$ lies in both $X_a,X_b$. It is normalized by $T_\rho$, since that group fixes $a,\rho$ and sends the path to another with the same first incidence. There are critical paths through every prescribed initial incidence by transitivity.

The subgroup $X_a X_{a_1}$ is **not** normal in $M_{a_1}$. Otherwise transport by an element of $M_{a_1}$ taking $\rho$ to the next incidence on the path. The new $a$ is at distance at most $n-1$ from $b$, since it is adjacent to that next incidence. Both its $X$ and $X_{a_1}$ belong to $Q_b$, contrary to criticality at the original $a$. It follows that for some $\delta$ through $\rho$ the subgroup
$$
                           A=X_a X_\delta
$$
is not normal in $M_a$. Indeed transport $a_1$ to $a$ by the incidence group, taking the old $a$ to $\delta$. The product is a subgroup because the vertices are at distance one from each other in steps. It is normalized by $T_\rho$.

We claim the following rotation. Given **any** such $\delta$ and any $T_\rho$-normalized subgroup $D$ not normalized by $M_a$, there is $g\in M_a$ with
$$
                 g\delta,\ b^-\text{ critical},
                    \qquad X_b\not\le N({}^g D) .                  \tag{328}
$$
To prove this, choose $g$ so $X_b$ normalizes neither $\ {}^g A$ nor $\ {}^g D$. Indeed the conjugates of $X_b$ under $M_a$ generate $M_a$ together with $T_\rho$. The normal closure contains $L_a$ by the argument of (322), since $X_b$ has nontrivial image in the 2-group $T_\rho/Q_a$. Suppose every conjugate were contained in one of the two proper normalizers $H_1,H_2$ in $M_a$, both containing $T_\rho$. The conjugates not contained in $H_2$ generate a subgroup $C\le H_1$ normalized by $H_2$. They exist by generation, and $M_a=CH_2$. Hence $C$ is normal in $M_a$ and contains one conjugate, so contains all. This contradicts generation with $T_\rho\le H_1$.

Now if $g\delta,b^-$ were not critical, their distance is at most $n$, so $X_{g\delta}\le Q_{b^-}$. It belongs to the last incidence group and centralizes $X_a$ by distance. Its projection at $b$ therefore lies in $E_{b\rho'}$ by condition 2. Consequently
$$
                 [X_{g\delta},X_b]\le [X_a,X_b]\le X_a .
$$
This makes $X_b$ normalize $X_a X_{g\delta}$, contrary to the choice, proving (328).

## 3. The middle group and the distance

First $R$ is normalized by $M_{a_1}$. If not, choose $k$ in the incidence group taking $a_1$ to $a$, and in (328) use $\delta=ka$, $D={}^k R$. The preceding nonnormality and $T_\rho$-normalization conditions hold since $k$ normalizes $T_\rho$. The new critical path from $gka$ to $b^-$ passes through $a$ and begins with $gk\rho$, because the concatenated path has exactly $n$ steps and is critical. By condition 1,
$$
                  {}^{gk}R=[X_{gka},X_{b^-}]
                        \le X_{b^-}\le Q_b .
$$
Thus $X_b$ centralizes $\ {}^{gk}R$, contradicting (328).

Moreover $L_{a_1}$ centralizes $R$. The centralizer in $M_{a_1}$ is normal there, and contains $Q_a X_b$ since $R\le X_a\cap X_b$. This product in $T_\rho$ has order strictly greater than $|Q_a|=|Q_{a_1}|$ by criticality. Hence the centralizer contains a 2-element projecting nontrivially at $a_1$. Its normal closure contains $L_{a_1}$ by the same argument as in (322).

We also need nonnormality of $X_a X_{a_1}$ in $M_a$ itself. Apply (328) with any available choice of $\delta$ and $D=R$ to move the path one step backwards, dropping the last step and adjoining a step before the first. Iterating $n-1$ times gives a critical path **ending** in $a,a_1$. Reverse it and use the first nonnormality statement of §2. Thus (328) applies for the particular choice $\delta=a_1$ on every critical path.

Now suppose $n\ge3$. Use (328) at $a$ with $D=R$, obtaining $x=g\delta$ and the critical path $x,a,\ldots,b^-$. Write $b^{--}=a_{n-2}$. Use (328) again at $x$ on this path, this time taking the specified adjacent vertex $a$ as the vertex to rotate. We get $h\in M_x$ with $ha,b^{--}$ critical through $x$ and first incidence $hg\rho$ at $ha$. Thus
$$
                {}^{hg}R=[X_{ha},X_{b^{--}}]\le X_{b^{--}} .
$$
By the first assertion of this section $\ {}^{hg}R$ is normalized by $M_x$, so $\ {}^{hg}R={}^g R$. But $X_{b^{--}}\le Q_b$ since $2<n$, contrary to (328) for the first rotation. We conclude $n=2$.

## 4. The paired quotient

Fix $a$ and omit subscripts at this vertex. We have $W\le Q$ by (326), and $W$ is normal in $M$. For every incidence $\rho$ let $J_\rho$ be generated by the $X$-groups through $\rho$. It is elementary abelian by (326), since any two of these vertices are at distance at most one step. Since $M=L T_\rho$ and $T_\rho$ fixes $\rho$, the conjugates of $J_\rho$ by $L$ generate $W$.

Each pair of generators $X_i,X_j$ of $W$ either commutes or is a critical pair with middle vertex $a$. By §3 its commutator group $R$ is centralized by $L$ and normal in $M$. It is centralized by the $J_\rho$ through $i$ at $a$, since $R\le X_i$. Thus it is centralized by all $W$ by the generation just proved. These commutators are elementary abelian, so
$$
     1\ne W'\le Z(W),\quad W'\text{ elementary abelian},\quad
                   [W',L]=1,\qquad W'=[[W,L],W] .                 \tag{329}
$$
Nontriviality follows by transporting the middle vertex of any critical pair to $a$. For the last equality use $W=J_\rho[W,L]$ and $J_\rho'=1$.

Choose a nonzero binary functional $\lambda$ on $W'$ invariant under $T_\rho$, possible by the 2-group fixed-point count on the dual. By (329) it is $M$-invariant. The pairing
$$
                       (x,y)\longmapsto\lambda([x,y])
$$
on $W/W'$ is alternating, bilinear and $M$-invariant, and $W/W'$ is binary since the generators are elementary abelian. Quotient by its radical to get $B$. The last equality in (329) shows that $[B,L]\ne0$, for otherwise $\lambda$ would vanish on every such commutator. The radical contains the image of $Z(W)$.

Take any critical path $a,i,b$ through $\rho$. The subgroup $W\cap Q_i$ belongs to the incidence group towards $b$ and centralizes $X_a$. By condition 2 at $b$,
$$
                 [W\cap Q_i,X_b]\le [X_a,X_b]\le X_a\le Z(W).
$$
Hence $d_B(X_b)\le\log_2|W:W\cap Q_i|$. Now $W\le Q_a\le T_\rho$. Each generator $X_j$ of $W$ lies in $Q_i$ or gives a critical pair $i,j$ through $\rho$ at $i$, since $j$ is at most two steps from $i$. By condition 1 the image of $W$ at $i$ is contained in $E_{i\rho}$, of order $|E_{a\rho}|$ by transitivity. This proves (327).

On $W/W'$ the function $xW'\mapsto\lambda(x^2)$ is a well-defined invariant quadratic function with the indicated alternating pairing, since $W'$ is central of exponent two. It descends to $B$ if and only if it vanishes on the radical. Only the alternating pairing, which always descends, is needed for the linear application.

## 5. Comparisons and bounds

The relevant statements occur in the [pinned MS93 source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). This version uses full containment of the projected centralizer in condition 2, and does not assert the rotation lemma under the weaker Zc23At condition without that hypothesis.

| File | Git blob |
| --- | --- |
| Sec2Two | 0b381d06a0b10a56d921fc8ebe6c3fab41be062f |
| Sec2Three | 59a44b8e81fb282184ab91ced8a63bdb43221fa8 |
| S38Crit | 7003f2392e05a7f0ef1bcf898f7556d8e1597492 |
| S38PU | fde8188417db1c23439102ad7e46136e4514463a |
| S38EndStmt | de8a7da5aa03c5fdc67ee380e08427fef8b17865 |
| S38EMain | 7427e1bc22fb9872c802840643e2e0e4984e4932 |

* The product $Q_a X_b$ used at the middle vertex is taken inside the first $T_\rho$, which contains both groups even for longer paths. We do not transport the full $Q_a$ all the way to $b$.
* The first shift at a critical path uses a vertex $\delta$ chosen by the incidence action. The ability to take the actual adjacent vertex as $\delta$ is proved separately using the $n-1$ shifts, before the final two rotations.
* The action of $X_b$ on $B$ in (327) need not factor through its image in $M_a/Q_a$ before passage to simple factors. The bound uses the subgroup $W\cap Q_i$, not the entire $W$ in the last incidence group.
* The argument uses (310), (311), (312) and normal closure as in (322). For that closure only quasisimplicity of $D$ and the centralizer calculation in MS-offenders §1 are needed. The initial length is at most $2\log_2|Q|$ in edges. Each shift replaces one end and drops the other. At most $n+2$ such shifts per test path suffice, with a bounded number of local transports and ordinary subgroup operations in each. Pairings and their radicals are finite binary matrices.

SHA-256 of inputs follows.

```
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
MS-two-linear.md 9C58D55D2627E183392A172CABE77DDB23A21E7E6BCC374D5B0A5FC575C083A9
```
