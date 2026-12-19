# Exclusion of the larger split linear neighbor

## V1. The endpoint pair

Consider the last split case of [R4](LinearLabels.md). The dimensions are $m=k+2$, $n=k+1$ with $k\ge3$, $p\mid m$ and $Q=q$. Use the aligned block $K$ on $I$ in $J$ and write $r,s$ for the two further positions of $J$. Assume (27), as we may by I1.

The group $B$ acts on $J$ by diagonal matrices in a suitable choice of the two complementary positions. To verify this, extend the given diagonal action on $K$ by one on $r,s$ and remove it from the projective automorphism of $J/Z(J)$. The remaining automorphism centralizes $K$. As in I6 the two middle matrix units with common row exclude the graph, and the parameter-one units force a scalar middle block and preservation of its complement. All parameters then force trivial field action. Normalize the original action matrices at one fixed middle entry to have that entry one. This removes projective ambiguities, giving a commuting group of matrices of exponent $p$. Diagonalize on the complement. The action of $x$ is still diagonal.

Every determinant-one $p$-scaling in this chart lies in $B$, by adjoining it in the normalizer of a root group as in I2. The projective image of these scalings has rank $m-2$ because $p\mid m$. By $C_B(J)=\langle y\rangle$ this is the whole projective image of $B$. In exponent coordinates it consists of vectors of sum zero modulo the constant vector.

The action of $x$ fixes the middle block, so after setting its middle exponents equal to zero the complementary exponents must be $a,-a$ with $a\ne0$. Write $h_{uv}(c)$ for the determinant-one diagonal having multipliers $c,c^{-1}$ at $u,v$ in $J$. In additive notation in $B$,
$$
                          x=h_{rs}(\lambda^a)+b y
$$
for some $b$, by the kernel on $J$. The interchange $\tau=P_{rs}$ in $J$ sends $x$ to $-x+2b y$. By (27) we have $b=0$. Thus $x$ is the actual paired scaling.

The involution $\tau$ normalizes $L$ by preserving $\langle x\rangle$ and the uniqueness of the component of that type in $C_G(x)$. It centralizes $K$, so its action on $L$ reduces to one multiplier by I6. The multiplicative group has odd order, hence $\tau$ centralizes $L$. Every $h_{rs}(c)$ for $c\in\mathbf F_q^\times$ also normalizes $L$ and centralizes $K$. Its action on $L$ is inverted by $\tau$ and consequently trivial by odd order. We have proved
$$
                     [h_{rs}(c),L]=1
                         \quad(c\in\mathbf F_q^\times).
                     \tag{31}
$$

## V2. A permutation fixing the original mark

Use $u_i,s_i$ from R5. The exponents of $u_i$ on $J$ are $1$ at $i$, zero on the other middle positions, and $-1/2$ at $r,s$. Indeed the middle entries are fixed by the known action on $K$. The complementary entries agree because $\tau$ centralizes $L$, and the zero sum determines them. All permutations of $J$ normalize $B$ by the same swap calculation as R5.

Choose three distinct middle positions $i,j,l$ and put
$$
                 \pi=P_{jr}P_{ls}\ \text{ in }J,\qquad
                 g=\pi s_i\pi^{-1}.
$$
The element $g$ fixes $x$, since $\pi^{-1}x\pi=h_{jl}(\lambda^a)$ lies on two middle positions away from $i$. Moreover by (31) it centralizes every $h_{jl}(c)$. We have
$$
               g\cdot y=y+\pi\cdot u_i .
$$
On the middle positions the action of this element has exponent vector, modulo constants,
$$
                     (1,-1/2,-1/2,0,\ldots,0)
                     \quad\text{in order }i,j,l,\ldots .
                     \tag{32}
$$
But $g\in N_G(B)$ fixes $x$. By (30) it takes the single-coordinate scaling $y$ of $L$ to another such scaling up to a common nonzero exponent. When restricted to the middle positions, this must have at least $k-1$ equal entries. For $k\ge5$ this contradicts (32), whose largest multiplicity is at most $\max(3,k-3)<k-1$.

If $k=4$ then $p=3$ and (32) is $1,1,1,0$. Thus the new single coordinate must be the remaining middle position, with multiplier exponent $-1$. The operator on (30) is minus a permutation of order dividing two. Its fixed space on the quotient has dimension at most two, as the permutation of five positions has at most two disjoint swaps and the field has odd characteristic. Indeed a fixed coset for the negative permutation has a fixed representative by averaging. Therefore $g-1$ has rank at least two there. But $g$ is conjugate in $N_G(B)$ to $s_i$, for which the rank on all of $B$ is one. This contradiction leaves $k=3$.

## V3. A second prime at the smallest dimension

Now $k=3$, $m=5$, $p=5$, and $5\mid 2^f-1$. Since $2$ has order four modulo five, $4\mid f$ and also $3\mid q-1$. The middle pattern in (32) modulo five is $1,2,2$. Thus on the diagonal group of $L$ the monomial action of $g$ sends position $0$ to $i$ with exponent $-1$ on the fifth roots. Since $g$ has order two the positions $0,i$ are interchanged. Positions $j,l$ must also be interchanged because the paired scaling $h_{jl}(\lambda)$ is fixed and inversion alone does not fix it. As $h_{jl}(c)$ is fixed for **every** nonzero $c$, the common entry transformation from the field and graph parts of (9) is inversion on the entire multiplicative group. Here $h_{jl}(c)$ lies in the common chart $K$. Consequently on exponents at three the induced action on the projective diagonal group in $L$ is
$$
                     -(0\ i)(j\ l).
                     \tag{33}
$$

Take the determinant-one diagonal three-group of $J$ on the five positions $i,j,l,r,s$. It is faithful since scalar kernels here have order dividing five. Write a vector as $(a,b,c,d,e)$ over $\mathbf F_3$ with sum zero. Its elements centralize $x$, normalize $L$ and induce diagonal actions there by the argument of I6, since their restrictions to $K$ are diagonal. In the order $0,i,j,l$ the action on $L$ therefore has exponent vector
$$
                    (\theta(a+b+c),a,b,c)
                         \quad\text{modulo constants}
                    \tag{34}
$$
for some $\theta\in\mathbf F_3$. Indeed normalize the last three coordinates by the prescribed actual entries. The first coordinate is a linear functional of the original vector, independent of the choice of $d,e$ at a fixed sum by (31). It is invariant under all permutations of $i,j,l$, which are in the common group $K$ and act trivially on position $0$. This proves (34).

If $\theta(a+d+e)=a$, then $\pi^{-1}$ applied to the element of this torus gives an element commuting with $s_i$. Its induced diagonal action on $L$ has equal entries at $0,i$, and this action determines conjugation in the actual $L$ by perfection. Consequently $g$ centralizes the original torus element. Its action (34) is fixed by (33) modulo constants, giving
$$
                      \theta(a+b+c)+a=b+c .
$$
Substitute $a=-\theta(b+c)$, which is exactly the sufficient condition since $a+d+e=-b-c$. This gives
$$
                         -\theta^2(b+c)=b+c .
$$
Choosing $b+c=1$ is possible by choosing $a$ as indicated and $d,e$ of the required sum. The equation $\theta^2=-1$ has no solution in $\mathbf F_3$. This excludes the last case.

All the calculations are on two marked charts and their torus subgroups, bounded as in I7. In V3 the new prime is the fixed number three, and the action is tested on the sum-zero subspace in five positions. The proof uses no assumption about $e_3(G)$, and the exclusion is uniform in $I\Sigma_1$.
