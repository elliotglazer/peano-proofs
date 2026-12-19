# Elementary subgroups in the even Ree and Tits groups

Let $q=2^k$, $k=2a+1\ge1$, $\lambda=2^a$. Let $H$ be the fixed group in dimension 26 of [v2, §23](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4260-L4355), and $H_0=H'$ the simple output in the present application. We use [Octagon §§1–4](../../B6/Octagon.md) for the coefficient tables, unipotent coordinates, Weyl lifts, two rank-one groups and the identification of the output, including $Z(H_0)=1$. We prove the following uniform facts.
$$
 \begin{gathered}
 \text{All involutions of }H\text{ belong to }H_0.
 \text{ There are two }H_0\text{-classes, }t,z,\\
 \text{distinguished by ranks }12,10\text{ of }x-1
 \text{ in the specified }26\text{-space.}\\
 t\text{ is a product of two commuting conjugates of }z.             \tag{422}
 \end{gathered}
$$
For every elementary abelian 2-subgroup $E\le H$,
$$
       |E|\le q^5,\qquad
       |E|\le q^2\text{ if }E\text{ misses the class of }t.          \tag{423}
$$
Only the last rank test in (422) uses the native linear displacement. [The torus argument](MS-octagon-torus.md) will give lower bounds in an arbitrary binary representation of an odd central cover.

## 1. Intervals of positive rows

Use rows $1$ through $8$ of Octagon §3 in their indicated order. Write $X_i$ for the fixed positive group of row $i$. The odd rows are additive of order $q$. An even row is a Suzuki positive group of order $q^2$, with subgroup $Z_i$ of order $q$ consisting of the identity and all involutions. In its four-dimensional chart, squaring a positive element with first parameter $u$ has second parameter $u^{1+2\lambda}$ and first parameter zero. The last layer is central. These statements include $q=2$ with $X_i$ cyclic of order four.

For any interval write $N_{ij}=X_i\cdots X_j$, with an empty product trivial. We have
$$
 [X_i,X_j]\le N_{i+1,j-1}\quad(i<j),\qquad
 N_{ij}/N_{i+1,j-1}\simeq X_i\times X_j\quad(i<j).                \tag{424}
$$
Indeed a nontrivial ordinary commutator term at positive roots $\alpha,\beta$ has root $m\alpha+n\beta$ with both coefficients positive. Project a root in simple coordinates onto
$(\alpha_0+c\alpha_3,\alpha_1+c\alpha_2)$, where $2c^2=1$ and $c>0$. The slopes of the eight rows in turn are
$$
  0,\ 1,\ 2c,\ 1+c,\ 2,\ 1+2c,\ 2+2c,\ \infty .
$$
These comparisons can equally be checked by integer squaring or the finite root list. Thus the term lies strictly between the rows. The ordinary commutator formulas and uniqueness of collection give (424), including that each $N_{ij}$ is a subgroup. To see descent to the fixed subgroups, collect with the rows consecutive and use uniqueness on each stable ordinary row.

The two involutory representatives $S=w_0w_3$, $R=w_1w_2w_1w_2$ act, respectively, by
$$
            i\mapsto10-i\quad(2\le i\le8),\qquad
            i\mapsto 8-i\quad(1\le i\le7).                       \tag{425}
$$
They fix every ordinary root in row 5, respectively row 4. They act identically on the groups in these middle rows by the characteristic-two transport of letters. The rank-one groups $H_s=\langle X_1,S\rangle$ and $H_r=\langle X_8,R\rangle$ therefore normalize $N_{28}$ and $N_{17}$ respectively by (424)–(425). These are semidirect products with the indicated rank-one groups. Indeed a positive element in a rank-one group belongs to its positive part by the rank-one Bruhat form and the full unique form. Its intersection with the complementary interval is trivial.

When considering a nontrivial subgroup of the positive group $U=N_{18}$, we can always arrange a nontrivial projection on row 1 or row 8 by conjugation. Take the shortest interval supporting the whole subgroup. If it has left endpoint $i>1$ and no projection on the right terminal row, apply $S$, which takes that endpoint to $10-i$. If $i>2$ apply $R$ next, decreasing $i$ by two. Nontriviality at an endpoint is preserved by (424) and the action on the interval. This proves the assertion by iteration, also for a single occupied row.

## 2. Two elementary matrix identities

All representatives in this paragraph have prime-field entries and belong to $H$ for every $a$. Write $x_i=x_{+i}(1)$, $h=w_1x_2w_1$, $h'=w_2x_1w_2$ and put
$$
       t=x_0x_3,\qquad r=x_1x_2h,\qquad z=hh'=r^2 .
$$
Here $r=x_2x_1h'$ is fixed by the diagram exchange at parameter one, so $r\in X_8$. In particular $t,z$ are involutions in the two terminal rows. Let $b_i$ be the transport of $t$ or $r$, according to row parity, by the alternating prefix of length $i-1$ beginning with $S$. Thus $b_1=t$. Put $z_4=b_4^2$.

We use
$$
 \begin{aligned}
 (b_4 b_6)S(b_4 b_6)^{-1}&=S b_5,\\
 (r R r t S)(z z_4)(r R r t S)^{-1}&=b_5,\\
 [R,z_4]=[r,z_4]=[t,b_2]&=1,\qquad b_3 b_6 b_3^{-1} b_6^{-1}=z_4 .
 \end{aligned}                                                    \tag{426}
$$
The first identity removes the last row of a reflection twisted by a positive element. The second fuses a product with the other involution. The remaining identities give commutation and control of the small derived group. They are direct products of the specified binary matrices. Details for independent finite reproduction are in §5.

For scaling these identities, the simple root values on the fixed torus range over
$$
                (u,v,v^\lambda,u^\lambda),\qquad u,v\in\mathbb F_q^\times .
$$
Indeed the ordinary Cartan determinant is one, and the values follow by applying the endomorphism on the simple root groups. A torus element with $u=1$ centralizes $S$ and acts on the long coordinate of row 5 at $1242$ by $v^{2+4\lambda}$. A torus element with $v=1$ centralizes $R$ and acts on the long coordinate of $Z_4$ at $2342$ by $u^{2+2\lambda}$. Each coordinate parametrizes its indicated additive group by paired transport from rows 1 or 8. Both actions are transitive on nonzero parameters. Indeed $2\lambda^2=q$, so modulo an odd prime divisor of $q-1$ neither $2\lambda$ nor $\lambda$ can equal $-1$. This includes the trivial scaling assertion for $q=2$.

## 3. Peeling off the opposed pairs

First work with any involution $g$ of $H$. Move it into $U$ by Sylow and arrange nontrivial projection on a terminal row. This projection is an involution. In either rank-one group all involutions are conjugate, by Sylow and the transitive torus action on the nonzero parameters of its elementary last layer. In the larger positive group $X_8$ the long parameter of $Z_8$ is scaled by $v^{1+2\lambda}$, as is seen on the ordinary root $0120$. The representatives $S,R$ are themselves involutions. Conjugating inside the corresponding rank-one group, we therefore obtain
$$
          g=n w,\qquad (w,N)=(S,N_{28})\ \text{or}\ (R,N_{17}),
          \qquad n\in N .
$$
Now $wnw^{-1}=n^{-1}$. On the quotient by the strict interior of the interval, $w$ exchanges the two factors and hence the projections of $n$ have the form $x,w x^{-1}w^{-1}$ with $x$ in the left factor. Replace $g$ by $x^{-1}gx$. This makes both projections of the new $n$ trivial. Repeat on the shorter interval. After three steps only the middle row remains. There $w$ acts identically, so its multiplier has square one.

For $S$ the middle multiplier lies in $X_5$. The first equation of (426) and the scaling show that every such $g$ is conjugate to $S$, hence to $t$. This also shows that **any** positive involution projecting nontrivially on row 1 is conjugate to $t$, irrespective of its other projections.

For $R$ the middle multiplier lies in $Z_4$. If zero we get the class of $z$. Otherwise scale it to $z_4$. The subgroup $\langle r,R\rangle$ of the prime-field rank-one group contains the positive group and the interchange there, so conjugates $R$ to $z$ and centralizes $z_4$ by (426). Now $z z_4$ is conjugate to $b_5$ by (426), hence to $t$. This gives both involution alternatives. On the 26-space the two ranks are 12 at $t$ and 10 at $z$, so the alternatives are distinct. We have also proved the product assertion for conjugation by $H$.

For $q>2$, $H=H_0$ by Octagon §4. For $q=2$ the last equation of (426) puts $z_4$ in $H_0$, and then $z,t\in H_0$ by conjugation and the product assertion. The abelianization is generated by the images of the two positive groups, hence by the image of $r$ alone. Since $b_2$ is conjugate to $r$, the centralizers of $t$ and $z$ both map onto the abelianization by (426) and $z=r^2$. The two $H$-orbits are thus $H_0$-orbits. This proves (422), without assuming the exact order of the Tits group's outer automorphism group or the abelianization.

## 4. Elementary groups

Take $1\ne E\le U$ elementary and arrange an active terminal row by §1. Its projection on that row has order at most $q$. Choose $g\in E$ with nonidentity projection. Apply the rank-one conjugation and opposed pair reduction of §3 to the whole subgroup. This preserves the radical $N$ and the size of $E/(E\cap N)$, and makes $g$ the representative $w$ times a middle-row multiplier. We do not apply the subsequent fusion step.

On each of the three successive opposed row pairs, the image of the intersection of $E$ with that interval is fixed by $g$. The middle multiplier acts trivially on the pair by (424), so the image projects injectively on one factor. Being elementary, it has size at most $q$. On the last interval the image also has size at most $q$. This gives $|E|\le q\cdot q^4$, including when the projecting row is of Suzuki type.

Suppose now that the class of $t$ is absent from $E$. Necessarily $w=R$ and the middle multiplier is trivial by §3. Thus $R\in E$, $N=N_{17}$. The first opposed pair of $E\cap N$ projects trivially since any nonzero projection on row 1 already gives the forbidden class. Row 7 follows by the exchange. For the second pair, rows 2 and 6, keep the bound $q$. In the kernel of this projection the third pair, rows 3 and 5, has zero projection as well. Otherwise row 3 is nonzero and conjugating by $RS$ sends the interval $[3,5]$ onto $[1,3]$ with that endpoint on row 1. Finally $E\cap X_4$ is trivial, since any nonidentity member lies in $Z_4$ and its product with $R$ is of the forbidden type. This gives $|E|\le q\cdot q$ and proves (423).

The argument used projection on the two extreme rows only for elements of a single interval subgroup. In particular it did not assume that arbitrary root coordinates are homomorphisms or that conjugation of the subgroup into a radical preserves its original positive coordinates.

## 5. Finite checks

For (426), use rows of 26 bits. Form each positive and negative letter at one by adding its three coefficient matrices modulo two, form each $w_i$ as the product positive, negative, positive, then apply the displayed words. For $AXA^{-1}=Y$ test $AX=YA$. The literal rank checks use elimination over $\mathbb F_2$ on $t-I,z-I$ and $(SR)^4-I$ and give $12,10,12$. The chosen $h$ has ordinary root $0110$ and $h'$ has $0120$. The checks $r^2=z$, $r^4=1$, $r=x_2x_1h'$ and the two reflection permutations precede their uses. All these prime-field products are independent of $a$. The height-shift and ordinary collection identities for arbitrary parameters are supplied separately by Octagon §1.

The attached [octa.mjs](checks/octa.mjs) imports only the two Node built-ins and [the same coefficient extract](../../B6/half-data.json). Replay from the workspace root with Node v24.22.3.

```
node --max-old-space-size=256 outputs/HighRank/quasithin/checks/octa.mjs
```

The [record](checks/octa-results.txt) includes three rejected perturbations of the two transporters. The last check, redundant for the proof, enumerates the 4096 positive elements at $q=2$. Of the 143 involutions, 27 have native rank 10 and 116 rank 12. To list the elementary subgroups, extend each ordered basis by the least element outside its span in the desired subgroup, with the identity indexed zero. Reject if a product with the old group is absent from the identity and involution list or if the new coset has a smaller member. The product test implies commutation since both factors are involutions or identity. The least-member rule gives each subgroup once. Counts in dimensions 0 through 5 are $1,143,995,1135,241,8$. For the subgroups missing $t$ the counts in dimensions 0 through 2 are $1,27,13$. In particular the two exponents in (423) cannot be decreased uniformly.

The bound on subgroup search is the number of lists of at most six members of the 143-element list, with a failure exit at dimension six. Matrix and root word lengths for (426) are fixed absolute constants. The positive interval proof uses at most eight rows. No induction over a family of presentations is used.
