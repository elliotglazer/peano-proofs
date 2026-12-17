# Two terminal comparisons in the plane proof

Additional author calculation for ER-09, 16 December 2026. The statements here isolate the last two uses of the finite computation and square estimates in [the manuscript](../erh.tex). They do not supply the intervening routing and smoothing estimates. We use the [price record](prices.md), §P1 and §F1.

## ER-PX1. The two errors do not cancel the determinant

Use base two in this calculation. Write $n=2^E$. In §F1 the first controller branch is the identity on rail assignments. In the second branch the setting is a canonical string. For fixed setting, old selector and descriptor there is one side trace if valid and none otherwise. The valid old selectors are summed with multiplicity even if their prescribed nonrail pins agree. Thus the claimed simulation gives $Z(u)=I+F(u)$, with a plus sign. In particular the decomposition to be used is

$$ I=(Z(u)-\widehat Z(u))-(F(u)-\widehat Z(u)). $$

The first parenthesis in (F.10) has level $100E$. Taking the difference with (F.11) leaves an integral high part of level at least $20E$, and an absolute entry error at most $2^{-100E}+2^{-19E}\le2^{-18E}$. No additional rank is needed for the second parenthesis. Use distinct letters $B_0$ for the auxiliary output budget of the controller and $B_1$ for a common dyadic denominator exponent for $C$. The bound on $B_1$ in (F.10) is $e h^{O(1)}$. Since the fixed positive $\sigma$ satisfies $\sigma e<E/100$, we have $B_1/E\le C_0 h^c$ for a fixed $C_0,c$. This estimate requires no uniform bound in $\sigma$.

Suppose therefore

$$ I=C+G+L,\qquad 2^{B_1}C\ \text{integral},\quad
 G\in 2^{20E}\mathbb Z^{n\times n},\qquad |L_{ij}|\le2^{-18E}. $$

Set $r=\operatorname{rank}_{\mathbb Q}C$. Each absolute row sum of $L$ is at most $2^{-17E}$. A largest coordinate of a nonzero vector rules out $Lx=x$. The Leibniz expansion, bounded by the product of absolute row sums, now gives

$$ 0<|\det(I-L)|\le(1+2^{-17E})^n<2^n. $$

Expand $\det(C+G)$ in rows. Each term using more than $r$ rows of $C$ is zero. One using $i\le r$ of those rows belongs to $2^{20E(n-i)-B_1 i}\mathbb Z$. This statement allows a negative exponent, when it means a dyadic subgroup of the rationals. The subgroups are nested. Their sum lies in $2^{20E(n-r)-B_1r}\mathbb Z$. Nonvanishing and the archimedean upper bound imply

$$ (20E+B_1)r>(20E-1)n,\qquad
 \log_2 r>E+\log_2(20E-1)-\log_2(20E+B_1)
              \ge E-O(\log h). $$

This contradicts the upper bound $\log_2 r\le(1-d_*/4)E$ from (F.10), since the acceleration gap $d_*>0$ is fixed and $E=2^{h+o(h)}$. The determinant argument only uses finite sums, comparisons and induction on the number of rows. In particular there is no need to pass to a limit of matrices over varying dimensions.

The remaining upstream question is the derivation of (F.10) and (F.11) together with the exact side trace multiplicities for one controller and all of the stated inputs. This argument checks the implication from those bounds.

## ER-PX2. Distinct directions of quantification for the hidden square

Revert to natural logarithms and use the notation of (P.5). The retained point has width two on the square. The assertion about ordinary extensions supplies at least one extension with the required upper bounds **for each** ordinary retained point in the chosen neighborhood. The assertion about blocked extensions gives a lower bound for **every** blocked extension there. These do not assert that the ordinary extension is blocked. Confusing the directions would invalidate elimination of the hidden sites.

Here is the numerical separation after those two estimates. Fix the label parameter $A$, put $N=2A+H(T)>2$, and suppose the retained bounds hold for all sufficiently large $J$. At an ordinary point $p$ with cutoff value $t\in[0,1]$, the two retained differences divided by $m_0$ approximate

$$ f(t)=-1+t(N-1),\qquad g(t)=(1-t)(M+1)+t(N-5) $$

to within $1/4$, where $M>N$. The cutoff is one at the reference point and zero off the selected neighborhood.

* At the reference point, $f(1)-g(1)=3$. The two approximations leave a gap of at least $5/2$ in the required direction $H(D)>H(Y)$ after division by $m_0$.
* At an ordinary point with $t>0$ choose its good extension. The upper bound on nonnegative-weight closures is $N-10$ after subtracting $p(C)$ and dividing by $m_0$ and the repetition factor. Since $g(t)\ge N-5$, the residual gap is at least $19/4$. At $t=0$ the rough upper bound $M$ suffices, leaving $3/4$. The comparison is strict throughout.
* For a full blocked diagram with positive retained width, normalize the retained width to two. At $t>0$ the lower bound on $G_J$ is $(N-1)J$, while $f(t)\le N-2$. This leaves $3/4$ after approximation and normalization. At $t=0$ the sign of $f(0)+1/4$ is negative, so the $C^J$ factor already suffices. If the retained set is collapsed, a nonzero retained array has value zero and the required weak comparison follows without division by the width.

The average in the ordinary estimate has to be taken over tile occurrences across the **whole product** of closures. Nonnegative total weight gives an aggregate proportion of $Z_v$ of at least $\alpha$ for a common place $v$. Thus (P.5) applies to the aggregate. It need not apply to each individual chunk. The positive errors $e_x$ may be summed with the full number of repetitions of that tile as coefficient, because each occurrence selects exactly one of $E_v$ and $Z_v$. The per-tile type count contributes at most the multiplicity times $W_*\log(2)/J$. Along with the mean error at most one this leaves room in the $100W_*$ margin. If the number of origins is $(1+o(1))J^2$, the resulting normalized cost is at most

$$ (2A+1)+H(T)-100W_*+1+W_*\log 2+o(1) < N-10 $$

for large $J$, since $W_*\ge1$ and the parameters of the tile are then fixed. The cutoff, its rational approximation and the tensors $C,D,Y$ must precede $J$. The choice of the good ordinary extension may follow the retained point and $J$. These checks establish the stated separation conditional on the two square estimates, leaving the construction of those estimates and the subsequent blocked simulation as separate review items.
