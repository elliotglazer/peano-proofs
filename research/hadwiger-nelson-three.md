# Two six-colour Fourier obstructions in three dimensions

These are test inputs for the [quantitative transfer theorem](hadwiger-nelson-quantitative.md). The first uses the three translated regular tetrahedra of [de Oliveira Filho and Vallentin, §3.1](https://arxiv.org/pdf/0808.1822#page=8). The coefficients, reduction to a labelled certificate and integer verification below are given explicitly so that no numerical optimisation result is needed.

Section 4 gives a smaller example over $\mathbb Q(\sqrt2)$ with both margins at least $1/1000$. For the first example the margins are

$$
-F_{\rm obj}=\frac{11}{25000},
\qquad
\inf_{t\ge 0} F(t) \ \ge\ \frac1{2500}.
$$

Here $F_{\rm obj}$ and $F$ are respectively the left sides of (2.6) and (2.7) in [Davies, Theorem 2.2](https://arxiv.org/html/2610.12301v1#S2). A finite transfer with total loss less than the first margin yields a finite graph with chromatic number **at least seven**. Taking an inclusion-minimal induced subgraph with that property gives chromatic number exactly seven, since adding one vertex raises the chromatic number by at most one.

## 1. The configurations

Each configuration consists of the origin and four vertices of a unit regular tetrahedron. Write $x=(a,b,c,d)$ for the four squared distances to the origin. The first three entries are exact. The fourth is the smaller root of

$$
G_x=3+4\sum_i x_i^2-\left(\sum_i x_i\right)^2-2\sum_i x_i=0 .
$$

| $a$ | $b$ | $c$ | Centre of an interval for $d$ of radius $10^{-9}$ | $10^5 b_q$ |
| ---: | ---: | ---: | ---: | ---: |
| $3/10$ | $2/5$ | $2/5$ | $417157288/10^9$ | 4687 |
| $19/10$ | $19/10$ | $19/10$ | $189372038/10^9$ | 6895 |
| $2$ | $2$ | $2$ | $225148227/10^9$ | 1086 |

To realise the points, let $v_i$ be the four sign triples with sign product $+1$, divided by $\sqrt8$. Take $p=-\sum_i x_i v_i$. Then $v_i\cdot v_j=\delta_{ij}/2-1/8$, and $G_x=0$ gives $|v_i-p|^2=x_i$. Use the four points $v_i-p$ in the indicated order. The interval endpoints have opposite signs in the displayed quadratic and lie to the left of its vertex. All radii lie between $2/5$ and $\sqrt2$.

## 2. The local inequality and the two margins

Let $I_{ij}$ denote equality of the colours at sites $i,j$, where $0$ is the origin. For every assignment,

$$
1-\sum_{i=1}^4 I_{0i}+\sum_{1\le i<j\le4} I_{ij}\ge 0. \tag{1}
$$

If $r$ of the four colours agree with the central colour, the left side is at least $1-r+\binom r2\ge0$. The last sum keeps the inequality valid even on assignments with repeated tetrahedron colours.

Set $z_0=3962/10^5$, $z_1=45366/10^5$, $B=\sum_q b_q=12668/10^5$. Thus $z_0+z_1+4B=1$. Multiply (1) in configuration $q$ by $6b_q/5$. Using $L_{ij}=(6I_{ij}-1)/5$, the new left side is

$$
8b_q/5-b_q\sum_i L_{0i}+b_q\sum_{1\le i<j\le4}L_{ij},
$$

where the first sum runs over $1\le i\le4$. For an actual Boolean-quadratic matrix on sites and labels, replace $1$ in (1) by $h_0^2$ and $I_{ij}$ by $\sum_l X_{il}X_{jl}$, where $X$ is Boolean and $h_i=\sum_l X_{il}$. Add $144\sum_{i=1}^4(h_i-h_0)^2$ before scaling and use the symmetric matrix of this form. If counts differ the penalty dominates the four negative products. For common count $h>0$, division by $h^2$ gives the expectation of (1) under independent uniform choices from the occupied labels at each site. Count zero gives zero. Thus the matrix belongs to the required dual cone. Its permutation average on one-label assignments is the expression just computed. In particular the penalty there vanishes identically and contributes no off-diagonal simplex terms.

Take $z=z_0$ and $a=z_1+6B$ for the forbidden distance $1$. The objective is

$$
z_0-(z_1+6B)/5+8B/5
=\frac{6(z_0+B)-1}{5}=-\frac{11}{25000}.
$$

In three dimensions the first coordinate of the uniform sphere is uniform on $[-1,1]$. With $s=2\pi t$ and $\operatorname{sinc}(s)=\sin(s)/s$ extended by $1$ at zero, the radial side becomes

$$
P(s)=z_0+z_1\operatorname{sinc}(s)
  +\sum_q b_q\sum_{i=1}^4 \operatorname{sinc}(\sqrt{x_{qi}}s).
\tag{2}
$$

The six tetrahedron edges have cancelled $6B\operatorname{sinc}(s)$. A bound for the absolute sum of coefficients **before** cancellation is $a+10B<5/2$. For instance a simultaneous error $10^{-5}$ on each off-diagonal term costs less than $1/40000$.

## 3. Integer verification of the radial inequality

For $s\ge50$, the lower bound $z_0-(z_1+10B)/50>1/2500$ follows from $|\sin|\le1$ and the radius bound. On $[0,50]$, use nodes $j/20$, $0\le j\le1000$. The identity $\operatorname{sinc}(s)=\int_0^1\cos(us)\,du$ gives $|\operatorname{sinc}'|\le1$ and $|\operatorname{sinc}''|\le1/3$. Hence $|P''|\le (z_1+8B)/3\le1$ and linear interpolation loses at most $1/3200$.

Replace each fourth squared radius by its tabulated centre. This changes the corresponding radius by at most $2\cdot10^{-9}$. Evaluate each term at each node with $y=x(j/20)^2$ by

$$
\sum_{l=0}^{128}\frac{(-y)^l}{(2l+1)!}.
$$

Taylor's formula for sine through degree 258 bounds the error at $0\le y\le5000$ by $5000^{129}/259!<10^{-9}$. The total change including radius rounding is below $2\cdot10^{-7}$, since all coefficients in (2) are nonnegative with sum one. The computed rational values all exceed $80/10^5$, leaving more than $1/2500$ after the two errors and interpolation.

Run [the integer checker](../scripts/check_hn_three.py) from the repository root with `python3 scripts/check_hn_three.py`. It checks the algebraic brackets, enumerates the $6^5$ local assignments and verifies the inequalities above by clearing denominators. The smallest mesh value of the rational approximation occurs at $91/20$ and its floor after multiplication by $10^9$ is $829941$. This calculation checks the input to the transfer. Its cost is independent of the size of the output graph.

## 4. A smaller certificate with two marked tetrahedra

Use the same unit tetrahedron $v_i$ as in §1, now marking two points $p=u(1,1,1)/\sqrt8$ in two separate copies. The parameters $(u,b_q)$ are $(0,1/10)$ and $(7/4,17/100)$. The site called $0$ in (1) is the mark. All coordinates belong to $\mathbb Q(\sqrt2)$, and all squared lengths are rational. Use exactly the forms and Boolean extension in §2. The squared radii in units of $1/128$ are $48,48,48,48$ and $27,251,251,251$.

Put $z=91/1000$ and $a=262/100$. Then $B=27/100$, so $z-a/5+8B/5=-1/1000$. With $s=2\pi t$ the radial side is

$$
 P_2(s)=\frac{91}{1000}
 +\sum_q\frac{w_q}{1000}\operatorname{sinc}\left(\sqrt{q/128}\,s\right),\qquad
 (w_{128},w_{48},w_{27},w_{251})=(1000,400,170,510).
$$

Here the index $q$ in the sum runs over the four squared-radius numerators. For $s\ge32$ the absolute sum outside the constant term is at most $(5/2)/s$, by using the lower bounds $1,3/5,9/20,7/5$ on the four radii in the order shown. On the remaining interval $|P_2''|<1$ since $\sum_q q w_q<3\cdot128\cdot1000$.

At $s=j/16$, $0\le j\le512$, evaluate the rational lower polynomial for each term

$$
 \sum_{l=0}^{79} \frac{(-qj^2/(128\cdot16^2))^l}{(2l+1)!}.
$$

The next term is nonnegative and the remaining magnitudes decrease by the ratio test, since $qj^2/(128\cdot16^2)<160\cdot161$. The checker verifies that the sum including the constant is at least $8/5000$ at every node. Its minimum occurs at $73/16$ and the floor in units of $10^{-9}$ is $1702184$. Linear interpolation loses at most $1/2048$, giving $P_2(s)>1/1000$ everywhere. Both certificates thus pass the hypotheses of Theorem 1, with the second using the smaller input list in the explicit bound.
