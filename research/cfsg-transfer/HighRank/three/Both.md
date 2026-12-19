# Every involution class meets both mixed types

Let $G$ be finite nonabelian simple, $H$ strongly 3-embedded with $r_3(H)\ge3$, and let
$$
                            \pi:H\longrightarrow S_3\times S_3
$$
be onto. Use the sign convention of [Grid](Grid.md).

**Theorem.** For every class of involutions in $G$, the two counts $u,v$ of Grid are both positive. Thus each class has representatives in $H$ projecting to a reflection in the first coordinate alone and also to a reflection in the second coordinate alone.

We do not claim that the representatives centralize a lift of a rotation in the other coordinate. In fact [Mixed](Mixed.md) rules out the simultaneous existence of those stronger witnesses.

## 1. A lower bound for the signed degrees

The grid of signed degrees is
$$
                \begin{pmatrix}
                    1 & a & a+1\\
                    b & c & b+c\\
                    b+1 & a+c & D
                \end{pmatrix},\qquad
           D=1+a+b+c,\qquad a,b,c\equiv1\bmod3 .
$$
All the entries except the first have absolute value at least six. Indeed the columns defining the grid are rational-valued, so their unique common signed terms are real-valued, and each nonprincipal representation is faithful. Its restriction to an elementary triple at three needs three independent conjugate pairs of nonzero weights. In particular $D<0$ implies $D\le-8$.

We have the stronger bounds
$$
                d\in\{a,b,c\}\quad\Longrightarrow\quad
                           d\ge10\text{ or } d\le-8.               \tag{1}
$$
It suffices to exclude a positive seven. Suppose a signed sign row $X$ has this degree, so it is an ordinary irreducible. Take $P$ Sylow at three in $H$, $P_0=P\cap\ker\pi$. We have $P/P_0=C_3^2$ and $X|_P-1$ vanishes off $P_0$ by Grid, (1). Consequently the coefficients of this difference on $\operatorname{Irr}(P)$ are constant on orbits under twisting by the nine characters of $P/P_0$. They are all nonnegative, since even the coefficient at $1$ coincides with the coefficient at a nontrivial linear character. Their total degree is six. The linear orbits cost nine dimensions, so there is none. Nonlinear degrees are powers of three, and nontrivial rows come in distinct conjugate pairs, as justified in [ThreeSigns, §2](ThreeSigns.md). Hence
$$
                    X|_P=1+\theta+\overline\theta
$$
with $\theta$ of degree three fixed by all nine twists. In particular $\theta$ is faithful and $\theta\overline\theta$ is exactly the sum of the nine linear characters by adjunction and degree. Thus $P_0$ acts by scalars in $\theta$, since it acts trivially on the full endomorphism space.

Let $B\le P$ be elementary of rank three. The seven weights on $B$ consist of the trivial one and three independent pairs. Hence $X(x)=1$ on precisely twelve members of $B$, since exactly one of the three coordinates must vanish. If $B\not\le P_0$ then at least eighteen members have that value by Grid, impossible. But $B\le P_0$ is impossible too, since $P_0$ is faithful in a scalar group. This proves (1).

## 2. A missing type would force two competing estimates

Assume after interchanging the coordinates that $v=0$. Then $w>0$ by the two dihedral quotients, and $u>0$ by Grid, §4. Put
$$
     r=1/b,\quad s=1/a,\quad t=1/c,\qquad
                        p=\sqrt{1+r},\quad q=\sqrt{1+s}.
$$
For a grid entry write $\alpha_{ij}$ for $\sqrt{[G:H]/2}$ times one minus its normalized trace at the chosen class. The normalization divides the signed trace by its signed degree. Thus $\alpha_{00}=0$ and all others are positive by faithfulness. The two principal columns of the grid give
$$
                         \alpha_{10}=p(u+w),\qquad
                         \alpha_{01}=qw
$$
by Grid, (4)–(5). Since the average on $M_2$ is zero, $\alpha_{20}=\alpha_{21}=\alpha_{22}=\ell$ by the same identities. At an involution the signed traces are additive along the rows and columns, as are their degrees. Consequently
$$
      \alpha_{10}=p^2\ell,\qquad
                 a\alpha_{01}+c\alpha_{11}=(a+c)\ell .
$$
Set
$$
        h=u/\ell,\qquad z=w/\ell,\qquad
      \alpha_{01}/\ell=1+s\beta,\qquad
      \alpha_{11}/\ell=1-t\beta .
$$
Thus $h,z>0$, $p=h+z$ and $qz=1+s\beta$. The sign columns $M_1,L_1$ give respectively
$$
 \begin{split}
               (r+t\beta)^2&=(r+t)z^2,\\
               (s+t)^2\beta^2&=(s+t)(2z-p)^2 .                     \tag{2}
 \end{split}
$$
Here $w/\ell=z$ and $(w-u)/\ell=2z-p$ are the scaled differences of counts. Neither $r+t$ nor $s+t$ is zero by the nonzero grid degrees. Thus $r+t>0$. Also $2z\ne p$, since otherwise (2) gives $\beta=0$ and $pq=2$, impossible by (1). Hence $s+t>0$.

On $L_2$ the same formulas give
$$
           (\alpha_{02}-\alpha_{12})^2
                 =\frac{2D}{(a+1)(b+c)}\,u^2 .
$$
Define
$$
             C=\frac{D}{(a+1)(b+c)}=\frac1{a+1}+\frac1{b+c}>0.
$$
Using $\alpha_{02}=w/q$ and $D\ell=(a+1)\alpha_{02}+(b+c)\alpha_{12}$, we obtain
$$
                  |q-z|=L h,\qquad
               L^2=\frac{2(b+c)}{aD}
                         =2\left(s-\frac{1+s}{D}\right).             \tag{3}
$$
In particular $L^2\le2(1/10+11/60)<1$ since $|D|\ge6$. Therefore $p>q$, $r>s$, and
$$
                    h\le\frac{r-s}{(p+q)(1-L)}.                     \tag{4}
$$

A second estimate comes from adding the two expressions for $z^2$ furnished by $qz=1+s\beta$ and the first equation of (2). Explicitly
$$
 \begin{aligned}
       z^2&=1+s\beta^2-\frac{s}{1+s}(1-\beta)^2,\\
       z^2&=r+t\beta^2-\frac{rt}{r+t}(1-\beta)^2.
 \end{aligned}
$$
The two final coefficients sum to $C$. Since $(s+t)\beta^2=(2z-p)^2$, their sum gives $C(1-\beta)^2=2h^2$. Hence, with $\gamma=\sqrt{C/(2(s+t))}$, we have
$$
      |2z-p|=\sqrt{s+t}\,|\beta|\le\sqrt{s+t}+h/\gamma ,
        \qquad
                  h\ge\frac{\gamma}{1+2\gamma}(p-\sqrt{s+t}).       \tag{5}
$$
For the inequality on the right use $p-2h=2z-p$. The two estimates (4) and (5) are consequences of all the grid columns. In particular (3) uses the difference from the weighted average $\ell$, which differs by a factor $(b+c)/D$ from the difference between the two terms on $L_2$.

## 3. Positive $a$

If $a>0$ then $b>0$ and $10\le b<a$. First take $c>0$. Then $L^2<2/a\le1/5$, so $bh<1$ by (4). On the other hand
$$
       \gamma^2\ge\frac12\min\left(\frac a{a+1},\frac c{b+c}\right)
                          \ge\frac5{b+10},
$$
by taking the ratio of the sums defining $C$ and $s+t$. Thus $b\gamma\ge5$ and $p-\sqrt{s+t}>1/2$. Equation (5) gives
$$
                   bh>\frac12\frac5{1+10/b}\ge5/4 ,
$$
impossible.

If $c<0$ write $k=-c$. Then $s+t>0$ gives $k>a>b$ and $C>0$ forces $D<0$. Write $d=-D\ge8$, so $k=a+b+1+d$. We have
$$
       \gamma^2=\frac{a k d}{2(a+1)(k-b)(k-a)}
                       \ge\frac{10}{11}\frac4{b+9}.
$$
Thus $b\gamma\ge4$ and $p-\sqrt{s+t}>2/3$. Equation (5) gives $bh>(2/3)\,4/(1+8/b)\ge40/27$. But with $w_0=b/a<1$,
$$
       L^2\le\frac14+\frac94s\le\frac14+\frac9{40}w_0,\qquad
       bh\le\frac{1-w_0}{2(1-L)}\le\frac{1-w_0}{1-L^2}\le4/3
$$
by (3)–(4). Again this is impossible.

## 4. Negative $a$

Now $c>0$ and $c<|a|$ by $s+t>0$. If $b<0$ then $r>s$ gives $|b|>|a|>c$, forcing $C<0$. Thus $b>0$. Put $k=-a$, so $C>0$ forces $D<0$ and $k=b+c+1+d$ with $d=-D\ge8$. We have $q\ge1/p$ since $k\ge b+1$, hence $p+q\ge2$. Also
$$
       \gamma^2=\frac{d k c}{2(k-1)(b+c)(k-c)}
                    \ge\frac{40}{(b+10)(b+9)} .
$$
Thus $\gamma>6/(b+10)$ and $p-\sqrt{s+t}>2/3$. By (5),
$$
                          bh>\frac{4b}{b+22}.                       \tag{6}
$$
Use (3) in the form $L^2=2(b+c)/(kd)$. Then $2L\le\sqrt{(b+c)/k}\le1-(d+1)/(2k)$ by the square of the last bound. By (4),
$$
        bh\le\frac{1+b/k}{2(1-L)}
             \le\frac{k+b}{k+(d+1)/2}
             \le 1+\frac{b-9/2}{b+19+9/2}
             =\frac{2b+19}{b+47/2}.
$$
The penultimate inequality uses $k\ge b+19$ and $b\ge10$ (and is immediate if $b-(d+1)/2<0$). This contradicts (6), since $2b^2+31b-418>0$ at $b\ge10$. The theorem follows.

## 5. A restriction on the 2-kernel

Suppose in addition that $K=O_{3'}(H)$ and $D=H/K=P\rtimes\Sigma$ with $P$ a normal Sylow 3-subgroup and $\Sigma$ an abelian Sylow 2-subgroup. Suppose the map $\pi$ factors through $D$ and is onto. Then **a Sylow 2-subgroup $U$ of $K$ is nonabelian**.

Indeed, lift $P,T_1$ in $N_H(U)$ as in [Bridge, §1](Bridge.md), with $T=U T_1$ Sylow in $H$. At each mixed type there is an involution in $T$ by the theorem and Sylow conjugacy. Write it as $u t$ with $u\in U$, $t\in T_1$. The image of $t$ in $\Sigma$ has order two. On $P$ it centralizes some element $c$ projecting onto a nontrivial rotation in the other coordinate, by coprime fixed-point lifting to the odd group $P$ from its projected rotation quotient. Here the conjugation by $t$ on the lift of $P$ factors through $\Sigma$ even if $t$ has higher order, since $P$ maps injectively to $D$.

If $U$ is abelian the set of involutions in $U t$ is a nonempty coset of the kernel of $v\mapsto v v^t$ on $U$, by squaring and using $t^2\in U$. Its order is a power of two. It is stable under $c$ since $c$ normalizes $U$ and centralizes $t$. Thus $c$ fixes one of these involutions by orbit counting. Applied to both mixed types this contradicts [Mixed](Mixed.md). This conclusion does not use an odd normal complement to $U$ in $K$.

More generally, at one of the two mixed types every coset $U t$ of this type in $T$ has its involutions in free orbits under a cyclic subgroup of the lifted $P$ projecting injectively onto the opposite rotation group whenever such an order-three lift exists in $C_P(t)$. Without the order-three lift the orbit count still gives divisibility by three of the number of involutions in that coset by the same argument with the element $c$ of 3-power order.
