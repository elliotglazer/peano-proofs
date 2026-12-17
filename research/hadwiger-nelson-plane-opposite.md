# A single opposite pair and a shared separation scale

**Research draft.** The [antipodal comparison](hadwiger-nelson-antipodes.md) (AA) can use just one pair of consecutive states at the second root. At the first root we choose a direction of a prescribed state and allow a smaller projection. This gives a lower bound for the mass of the opposite pair independent of the angular mesh. Thus the coarse mask already suffices to preserve the two states after moving the centre. Together with the [fixed tower schedule](hadwiger-nelson-plane-fixed.md) (TT), the [single depth list](hadwiger-nelson-plane-protected.md) (SC) and the [branching construction](hadwiger-nelson-branches.md) (BB), the resulting vertex and coordinate degree bounds are below $T_{15}$, with polynomial heights and isolating interval data below $T_{16}$. Here $T_1=2$ and $T_{i+1}=2^{T_i}$.

## 1. Four families

Use the [angular estimates](hadwiger-nelson-plane-angular.md) (O) with the binary classes of TT §1.3. Take (TT2)–(TT5) and the first two families of TT with just one coarse mask, indexed by 1. The raw error is $\varepsilon_1=2^{-60}m^2$. Keep (O7) for $j=1$, (O8) with $\mu=m$ and the $J_M,E_4$ formulas of (O9). Use the following last two families.

In family 3 take $n_3=C(b_1)$ with **both** the remaining four-cycle classes and the remaining five-cycle classes. This needs at most $15+12$ classes. Set $a_1=t_3/4$ with $t_3$ from (TT3). Four- and five-cycles have common lower and upper separations $a_1,b_1$.

For family 4 put

$$
v'=v_A=2^{-24}m,\qquad E=\min(E_4,m/64),\qquad v=\min(v_1,v_A).
\tag{OP1}
$$

Use the rest of (O11) with these values. Family 4 has count $n_4=F(\beta_3)$ for the final mask 3 with $\varepsilon_3=2^{-16}\chi\omega$. Use the auxiliary cap rule of TT §1.2 in both requests 1 and 3. Put $J=J_3=\mathcal P(64L_3/\beta_3)$, with no enlargement. Take

$$
b_{\min}=2^{-12}\chi v'a_1/J .
\tag{OP2}
$$

Finish (O12) using the replacements of TT §1.1 with this $b_{\min}$, omitting the redundant second coarse request. In particular $\tau=\min(\beta_0,\beta_1,\beta_3)$ and the minimum over $R_j/4$ uses $j=1,3$. In (TT6) use $D_5$ for $D_6$.

There is no need for (O10), the contact test of O §7 or the frequency argument of AA §2 in this schedule. All raw error, binary class and four-cycle arguments of TT apply unchanged. In particular, (O25) is used for the four-cycle and the margin in O §5.2 for that case only. Each application of (O25) there and in O §6 has determinant at least $v_1$ or $v_A$. The five-cycle argument below uses the small disk test of AA §3.3. We prove it gives separation for the shared class parameters.

## 2. A frequent pair at one root

Let $x,y$ be two roots of the same labelled five-cycle with all five states of length at least $m$ at each root on the good sets $G_x,G_y$ of (O24). Use state $i$ for the pair $D_i=\{i,i+2\}$ modulo five. Let $s(t)$ denote the state at $y$ on $G_y$, and define

$$
 P_j=\{t\in G_y:\{s(t),s(t+\pi)\}=\{j,j+1\}\}.
$$

For some $j$ we have

$$
 |P_j|\ge\frac{4}{6\cdot5}(2\pi-E)>1/2 .
 \tag{OP3}
$$

In fact, the six successive steps through $\kappa=\pi/3$ at $y$ have increments $\pm1$ modulo five, since consecutive groups are disjoint. The sum of these six signed increments is an even multiple of five with magnitude at most six, hence zero. There are three increments of each sign. An opposite pair of states fails to be consecutive exactly when the three intervening increments have the same sign. There is at most one such starting position per sign, since all three copies have to be consecutive. Thus at least four positions in the six have opposite states that are consecutive. Integrate this count over $G_y$ and use its rotation invariance to obtain (OP3).

## 3. Choosing the other state

Suppose $y=x+dH$, with $|H|=1$ and $a_1\le d\le b_1$. The groups of (OP3) together exclude four labels, missing only $j+4$. At $x$ the state $j+4$ itself has length at least $m$ on $G_x$. We can therefore choose its good direction $e$ with

$$
 |e\cdot H|\ge v',
 \tag{OP4}
$$

since the removed angular length is at most $8v'<m$. This weaker projection condition suffices. Indeed the constants of (O7)–(O8) give

$$
 c=2^{-28}v_1/K(v_1)<2^{-6}/J_1,\qquad
 b_1\le\frac{2^{-30}(v')^2}{K(v')^2J_1}.
 \tag{OP5}
$$

Choose $u=e(t)$ with $t\in P_j$ at $y$. Require $|u\times e|,|u\cdot H|\ge v'$ as in (AA6), and use (AA7) to define $\widehat u,\widehat e,z$. Thus $\widehat u-\widehat e=u-e+dH$ and

$$
 z=y+u-\widehat u=x+e-\widehat e .
$$

By (OP5), writing $K'=K(v')$, the change of each angle is at most $K'd$. The first angular map $t\mapsto\widehat t=\arg\widehat u$ has derivative within $K'd<1/2$ of one and is injective on each of the two arcs $|u\times e|\ge v'$ as in AA §3.

Require that the directions $-u,-\widehat u$ are both good and that they have the same state. For this use the **coarse** mask 1 at $y$. Exclude the following sets in the search over $P_j$.

* The two projection and determinant failures in (AA6) cost at most $32v'$.
* Exclude $t+\pi$ within $K'd$ of a coarse boundary, at cost at most $2J_1K'd$.
* Exclude $\widehat t+\pi$ outside $G_y$, at cost at most $4E$ by the derivative and multiplicity bounds.
* Exclude $t+\pi$ or $\widehat t+\pi$ in the raw errors of mask 1 for the five actual samples at $y$, at cost at most $5\varepsilon_1$.

The total cost is bounded by

$$
 32v'+2J_1K'b_1+4E+5\varepsilon_1<1/2
 \tag{OP6}
$$

using (OP1), (OP5) and $m\le1$. Choose a surviving $t$. Both directions are good, lie in one coarse cell and avoid its raw error. At each direction the actual sample labels include both labels of its fine state and are contained in the coarse mask of size at most two. Thus the fine state agrees with the common coarse state at both directions, by O §4.2. The two good directions $u,-\widehat u$ have exactly the required states $j,j+1$ in some order.

## 4. The disk contradiction

For clarity, the bounds in (AA9) continue to hold with (OP4). Write $l_x=|z-x|$, $l_y=|z-y|$. Differentiating the correction through the shift using the determinant at least $v'/2$ gives $l_x,l_y\le2d/v'$. Then

$$
 \begin{aligned}
 l_y&\ge |(\widehat u-u)\cdot e|\ge v'd-l_x^2/2,\\
 l_x&\ge |(\widehat e-e)\cdot u|\ge v'd-l_y^2/2 .
 \end{aligned}
$$

By (OP5), $2d/(v')^2<v'/4$. Consequently $l_x,l_y\ge v'd/2$. All the hypotheses used in (AA10)–(AA12) hold with (OP1)–(OP2), since $r\le b_{\min}$, $\eta\le2^{-20}\gamma b_{\min}^2$ and $v\le v'$. In particular the disk radius $b=2^{-12}\chi v'd/J$ still uses the final cell count $J$, while the preservation step (OP6) uses $J_1$. This distinction is what permits the shared separation scale.

The good directions $u,-\widehat u$ at $y$ bound each of the four labels of $D_j\cup D_{j+1}$ by a fraction below $\gamma$ in this disk. The good direction $e$ at $x$ of state $j+4$ bounds the sole remaining label by the same fraction. This contradicts $5\gamma<1$ and proves separation.

## 5. Bounds

Use (SC2)–(SC11) for these four families. The list, rational sample construction, angular tests, filling and final contradiction require no changes beyond using (OP1)–(OP2) and the new family count. In TT §5 the first family still fits $G_6$ and the next three inverse radii fit $G_7,G_8,G_9$. The single depth list of SC §4 therefore gives $\log_2(1/\epsilon)\le G_{10}$. The explicit parameters are

$$
 L=T_{10}/2^{32},\qquad
 u=2^{\lceil(L-13)/2\rceil-6},\qquad
 Z=(65568+u)^{2^{22}},\qquad I=E_3(Z-1).
 \tag{OP7}
$$

At this $L$ the [shell certificate](hadwiger-nelson-shell.md) (B9)–(B11) has normalized gap at least $1/u$. Since $Z<T_{11}$, (BB1)–(BB2) on $\mathcal C_I^2$ give fewer than $T_{15}$ vertices and the claimed coordinate bounds. Minimizing the induced graph as in TT gives chromatic number six. Alternatively (A1)–(A2) of the [matching powers construction](hadwiger-nelson-powers.md) use $I=E_4(Z-1)$ and give bounds $T_{16},T_{17}$.

The [finite checks](../scripts/check_hn_opposite.py) enumerate the six-step words, missing labels and scalar margins. The arithmetic procedures for actual sample centres, angle choices and disk tests are the same as in the cited arguments.
