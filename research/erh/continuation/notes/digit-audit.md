# The high digits in arithmetic

Mathematical notes on `E.tex` §§19–20 and the accompanying Lean sources, pin `d8a83e95f2784780115951f4e26343f0de305676`. The SHA256 of `E.tex` is `7231eac3da04b6f8792231b635667fc9b011441e90845778a89990e4068f2916`. Line references to Lean below are relative to `lean/Clock/` unless otherwise indicated. These are derivations and tests of individual arguments. They do not assert verification of an assembled manuscript.

## Input contract and changes of method

Use the high seed of E 7799–7838, the digit precision E 6990–7001, the test E 2820–2856 and 2903–2932 with the countable direction convention below, and the conclusion E 7084–7115. In particular the factors in one packet $w$ are $x,y$ in that order. The common parameters satisfy $q\ge10000$, $1000q\le M\le\operatorname{poly}(R)$, $0<\xi<1$, $N=\lfloor m^{1+2\xi}\rfloor$, $N/2\le j<N$, $R=(N-j+\log m)^{20}$. The prime $q$ and the number field are fixed before increasing $m$. Bounded constants below can depend on them. The estimate $R\le m^{61}$ holds eventually. The seed's list consists of vectors, with one specified sector and holding data per entry. Its bound on the sum of sector integrals counts used entries once. An arbitrary permutation of lanes can depend on labels. It is held with support at least $1000|s|$.

The following two simplifications work together.

* The clock has range of length $4/q$. One window suffices. The parameter and span ideas are in `Params.lean` 35–53, `Geometry/Frame.lean` 33–61, `Geometry/Grid.lean` 108–137, `Window/Span.lean` 266–320 and `Window/Template.lean` 182–199. The proof below uses the signed endpoint displacements of E 10103–10231 and the integer interpolation E 10233–10330. It retains E's choice of depth for $\gamma$, dyadic ranges for the test parameter and angular budget via sector integrals. The Lean sources use additional slack, a different mesh and an overlap hypothesis in `Bits/Result.lean` 38–83.
* The implemented correction explicitly uses a selected pad through blocks of large signed displacement. This avoids the auxiliary tensor of E 11227–11256, the quotient and the extra graded summands in E 11258–11344. The idea of projecting one marked occurrence before the integral realization and the proof by propagating known profiles are in `Window/Cancellation.lean` 5–36, 97–169 and `Peel/Propagate.lean` 9–29, 55–158. Below the marked projection follows by moving a single commuting factor to the right and then using that fixed order in a recurrence indexed by color counts. No differentiation of a series is needed. Once the matrix is masked it need not commute with anything.

All finite lists, graphs, and integer enumeration bounds here use number codes. The tag argument applies with a fixed countable presentation of the spectral algebra, including its equality and cut maps. Emptiness and exclusion assertions used under induction will be number tests on that presentation. The only geometric extension inputs to the construction are the lattice split and the fan split of E 7590–7653, 7666–7711, 7753–7767, already needed for the seed. Knowledge uses only the finite rules of E 3510–3529 and the ring isomorphism of E 6903–6909.

## Clock, directions and finite parameters

Write $P=(s,r)$, $a_x=\max I_x$, $g=\min I_y-a_x$, $\ell(P)=(r-a_xs)/g$, and $L=\|\ell\|\le2M^2$. On the positive-horizontal sectors of $x,y,w$, respectively, the ranges of $\ell/s$ are contained in
\[
[-q^{-2},0],\quad [1,1+q^{-2}],\quad [1-2/q,1-1/(2q)].
\]
The last assertion uses the seed ratio at precisely $a_x,\min I_y$. These endpoints matter when defining the time.

Let $B$ be the least positive integer with $2^B\ge m^{2\xi}$. Use intervals $[d_i,2d_i]$ for $d_i=2^i m^{-\xi}$, $0\le i<B$. Thus $B=O(1+\log m)$ and all allowed $l$ are covered. Put
\[
 k=4mB,\quad D=2mB=k/2,\qquad a=\frac1{10qk},\quad b=\frac{10}{qk}=100a,
 \qquad U_0=mM,\quad V=U_0^{40},\quad Z=U_0^{60}.
\]
Here $D$ counts scaled slots. We use $(V,0)$ for a low site. Letters for a slot are called bit, low and pad. For the bit itself use $\theta$, to keep it distinct from the upper threshold $b$.

For $P\ne0$, define
\[
 t(P)=\operatorname{clip}_{[1-1/q,\,1+3/q]}
 \left(\frac{s}{\max(\ell(P),\|P\|_\infty/(100M))}\right).
\]
On the Euclidean unit circle the denominator is bounded below by $1/(100\sqrt2 M)$ and has Lipschitz constant at most $2M^2$. Thus $t$ is Lipschitz in chord distance with constant at most $100\sqrt2 M+40000M^4\le M^7$. This holds across the clip. Subdivide each side of the square $\|P\|_\infty=1$ into $\lceil2U_0^{30}\rceil$ equal parts. Insert the two rays bounding $I_w$ and discard duplicate cuts. Keep the antipodal corner rays. The angle variation along a square side of length $h$ is at most $h$, by integrating $1/(1+u^2)$ in the side parameter. Equivalently its normalized chord variation is at most $2h$. Each cell $C$ is the closed cone between consecutive rays. Take $t_C$ at any point of its arc, e.g. its square-side midpoint. There are polynomially many cells in $m$, and
\[
  |t_C-t(P)|\le U_0^{-20}\quad(0\ne P\in C).
\]
An end cell has arc contained in the $w$ sector. Interior points of that sector can belong only to end cells. No lower bound on the shortest arc is needed in the balanced fan split.

The apertures, sector boundaries, square fan rays, clocks and signs are determined by the existing data, field operations, integer rounding and comparisons. In particular one can work over the ordered field generated by the endpoint, scale and site data. In E 7693–7711 the fan normals and their perpendiculars can both be normalized in the maximum norm. They then have the same Euclidean length in $[1,\sqrt2]$, which leaves the wall lower bound intact and changes the integral estimate only by an absolute factor. Alternatively include all unit normals in the direction table. The list of exact directions, including all $\ell$, is fixed before taking a compact limit. Finite linear inequalities and intersections of polytopes only use field operations. Closed sides of affine cuts with the specified normals and a dense set of horizontal thresholds will suffice. If the test has been rescaled by an arbitrary positive real, choose horizontal thresholds strictly in the indicated open ranges below using the resulting dense set.

A finite subset of directions is sufficient in the clock comparisons once the spectral algebra is given. For the compactification and the earlier product transfer use a countable ordered field containing these data and the rational directions. Rounding a *normal* can change a finite value at infinity into an infinite one. For example along $(T,T+c)$ the functional $r-s$ is constantly $c$, whereas $r-(1+\varepsilon)s$ tends to $-\infty$ for every fixed $\varepsilon>0$. This is the distinction in `baseline/spectral-cuts.md` 5–10.


## A single window and integer coefficients

Fix a cell set $\mathcal C$. Write $\delta=t_{\rm dst}-t_{\rm src}$ for a block displacement. Work in the endomorphisms of a direct sum over the cells. In a tag computation the summands are copies of a countably presented additive group. Code only the endomorphisms built by finite expressions from its multiplication, the specified linear cuts and addition. Evaluation on a vector uses a finite stack with calls to fixed tables. Equality of the induced maps is extensional equality on number-coded vectors, an arithmetic predicate. In particular no induction on a family of arbitrary functions occurs here.

For $r$ slots, use central commuting variables $\lambda_i$ with $\lambda_i^2=0$. The coefficient array is indexed by subsets of $\{1,\ldots,r\}$ and multiplication sums over disjoint subdivisions. A block in positive degree $n$ has slope $\delta/n$. For any partition of the line into consecutive intervals, a series $E$ of constant coefficient 1 has a unique factorization into factors supported in those intervals in decreasing order, each of constant coefficient 1. Indeed the positive-degree part is nilpotent. Products of terms supported in one interval stay in that interval since degrees add and displacements telescope in every matrix product. Thus each class of supported factors is closed under products and inverses by the finite geometric sum. In degree $n$, subtract the contributions using only smaller degrees and assign each remaining block to its unique interval. This proves existence and uniqueness by induction and also shows that coarsening multiplies adjacent factors in their given order.

Take $E=\prod_i(1+\lambda_i M_i)$ in a fixed order. Each block of any coefficient of a factor or its inverse is an integer sum of paths using each indicated slot exactly once. This follows from the same recursion, including block masks, and proves multilinearity without commutation. For commuting letters the order can be chosen independently for each calculation. Write $F(u)$ for the factor on $[u,\infty)$ and $S(u)$ for the factor below $u$. Let $U_u=F(u)^{-1}$. For $a<b$ the inverse of the factor on $[a,b)$ is
\[
 W=U_a F(b),\qquad U_a=W U_b.
\]
For these identities take the refinement at $a,b$ in the factorization of the *same* $E$.

There is a useful one-slot operation. In a coefficient of $W$ on commuting letters one may place a specified slot $i$ last in $E$ and then replace $M_i$ by the mask retaining only $\delta\ge a$. Indeed the complementary contribution with $\delta<a$ has its rightmost factor $1+\lambda_i M_i^{<a}$ absorbed in the below-$a$ factor of the other letters. Hence the middle factor and its inverse have zero component using $i$. Multilinearity with that **fixed order** gives the assertion. Placing $i$ first instead permits retaining only $\delta<b$ by absorption above. These two conclusions are separate. They need not hold on the same expansion or for multiple masked letters. A mask can destroy commutation, as the matrix units in E 10071–10076 illustrate.

Use $2k-1$ slots all carrying a matrix $M$ with $M^2=M$, and denote coefficients on any $n$ slots by a subscript $n$. Since $S(a)=U_a E$,
\[
 S(a)_n=\sum_{i=0}^{n}\binom ni (U_a)_i M^{n-i}.
\]
Set $P(X)=\sum_{u=k}^{2k-1}\binom{2k-1}u X^u(1-X)^{2k-1-u}=\sum p_iX^i$. Then $P(X)+P(1-X)=1$, and $P$ is divisible by $X^k$. By idempotence,
\[
 P(M+Y)=(1-M)P(Y)+M P(1+Y)
        =M+\sum_{i=k}^{2k-1} p_i(1-M-(-1)^iM)Y^i
\]
for central $Y$. Multiply the preceding formula for $S(a)_n$ by $p_n$ and sum. Rearranging gives
\[
 M=\sum_{n=k}^{2k-1}p_n S(a)_n+
   \sum_{i=k}^{2k-1}(U_a)_i\bigl(-p_i+(1+(-1)^i)p_i M\bigr).
\]
In particular the term with $i=2k-1$ has no trailing $M$. All operations are integral and the absolute coefficients are bounded by $2\cdot3^{2k-1}$ by the binomial theorem. The slow blocks in the first sum have $\delta<2ka=1/(5q)$.

For the remaining terms the subdivision at $b$ gives
\[
 (U_a)_i=\sum_{h=0}^i\binom ih W_{i-h}(U_b)_h .
\]
If $h\ge D$, a nonzero block of $(U_b)_h$ needs $\delta\ge Db=5/q$, exceeding the full time span $4/q$. Hence only $h<D$ can survive. For every such term $i-h\ge k-D+1>D-1$. There are enough slots *in $W$* to assign exactly $2m$ to each of the $B$ test intervals. The factors to their right act first and need no pad substitutions.

Suppose for each interval the commuting letters satisfy $M=M_{L_i/\gamma}-M_{A_i/\gamma}$. Substitute this expression separately in the assigned slots. In a term with fewer than $m$ pad letters, every interval retains at least $m$ low letters. Call these terms Keep. Call the remaining terms corrections. Group within each interval by its number $r_i$ of pads. With $u\in\{0,1\}$ the possible trailing power of $M$, the grouped coefficient for $i',h,u,(r_i)$ is
\[
 \binom{i'}h\begin{cases}
       -p_{i'}&u=0,\\
       (1+(-1)^{i'})p_{i'}&u=1
 \end{cases}
 \prod_{i=0}^{B-1}(-1)^{r_i}\binom{2m}{r_i}.
\]
Here $i'$ denotes the index in $[k,2k-1]$ and terms of zero coefficient can be discarded. This grouping uses symmetry in the slots of the unmasked coefficient. There are at most $2(2k)^2(2m+1)^B=\exp(O((1+\log m)^2))$ groups and each coefficient has log absolute value $O(k)$. For each correction choose one representative arrangement. Choose **one** of its pad occurrences in $W$, place its factor last as above, and mask this occurrence to $\delta\ge a$. This preserves the window value in the tag model. It defines a single circuit to be realized in integers, regardless of possible differences between actual runs for different arrangements. It is not necessary to realize the Keep terms.

## Multidegree and the evaluation graph

Use the construction in E 10332–10426 with the following modification. Give the marked occurrence its own singleton color. The other colors are the bit and the $2B$ low and pad types. Order the factors by colors, with the marked one rightmost. Subsets with the same count vector therefore have identical products even if the marked operator no longer commutes. Relabeling occurrences within a color leaves every factorization coefficient unchanged by uniqueness.

For a window of $r$ slots write $\eta$ for the count vector, $|\eta|$ for its sum and $\rho\le\eta$ for a subvector. Set $D_*=\prod_c(1+\eta_c^{\rm out})\le(r+1)^{2B+2}$. If $G=E^{-1}$, its coefficient $G_\rho$ on any fixed subset of counts $\rho$ is $(-1)^{|\rho|}$ times the reversed ordered product of the corresponding letters. This reversal is essential for a noncommuting marked letter. To construct $F(u)$ for $u=a,b$ use $GF(u)=S(u)^{-1}$ and project away slopes $<u$. This yields
\[
 F(u)_\eta=-\pi_{u,|\eta|}
   \sum_{0<|\rho|,\ \rho\le\eta}
        \binom\eta\rho G_\rho F(u)_{\eta-\rho},
 \qquad \pi_{u,n}\text{ retains }\delta\ge nu
\]
in positive degree, with $\binom\eta\rho=\prod_c\binom{\eta_c}{\rho_c}$. For each starting cell retain just that component of the input, then each projection merely selects destinations depending on this fixed start and total degree. Reuse the earlier vectors in all calls before summing over starting cells. Inverse coefficients come from
\[
 (U_u)_\eta=-\sum_{0<|\rho|,\ \rho\le\eta}
       \binom\eta\rho F(u)_\rho (U_u)_{\eta-\rho}.
\]
Cache the inverse outputs for the same vector, using the first construction to apply each required $F(u)_\rho$. One more coefficient convolution gives $W=U_a F(b)$. Apply the trailing bit and $(U_b)_h$ first, and then this window. Degree-zero factors are identities. In particular they do not incur a new fan split.

With $J$ cells, each fast call has at most $J D_*^2$ recursion pairs, at most $r$ letters per pair and polynomially many other operations in $J,r$. A masked letter can be computed by summing over sources, applying the ordinary letter on just that source, and masking the destinations for that source. This costs $O(J)$ letter applications in parallel with $O(J^2)$ mask entries. Inverses cost at most $D_*^2$ fast calls and the final convolution at most $D_*$ pairs of calls. These are fixed nesting depths. Thus both graph size and the number of scalar fan calls are polynomial in $J,D_*,r$, hence $\exp(O((1+\log m)^2))$ for each grouped correction. There is no enumeration of paths in the physical graph.

Every node has a multi-index of letter counts. At a letter gate add its unit vector. Masks, sums and integer scalar combinations preserve the common index of their inputs. At an isolated input of a composite call add the input's multidegree to all local indices. Zero masks keep the same degree. Each output has exactly $D$ low or pad letters, at least $m$ of them pads, and total degree at most $2k$. A jump of $s=|\rho|>0$ uses $O(s)$ edges on a path, including masks, and its binomial coefficient has logarithm at most $s\log(2k)$ by $\binom\eta\rho\le(2k)^s$. For a fast call the jumps add to the degree. For an inverse call they again add to that degree, where each jump now includes one fast call of that degree. The final convolutions and concatenations have total input degrees adding to the output degree. Consequently path lengths are $O(k)$ and sums of positive log coefficient weights are $O(k\log(2k))$. Using $O((1+\log m)^2)$ as the extra log fan-in bound at each node is harmless. A source-restricted multiply with a destination mask can be treated as a single block of the graph for the proof about known profiles below.


## Lattice realization, low signals and costs

For each **used entry** of the common list, split $x$ once per lane at the two $I_x$ boundaries and their antipodes, using walls $Z$ and retaining its previous holding polytope. The number $J_x$ of used entries is bounded by the seed packet count. Assign tolerance $m^{-200}/(1+J_x)$ to each scalar split, totaling at most $nm^{-200}$. This inverse polynomial choice, the seed width and the fan estimates give log widths $\operatorname{polylog}(m)$ and holding polytopes of quasi-polynomial size, with a common choice of walls per entry. The retained piece $x^+$ is held on $U$ with $h_U(P)\ge Z\|P\|$ off the open $I_x$ sector. Every discarded piece has support bound $M^{10}\|P\|$ everywhere, using its new walls outside its own open sector and the inherited bound inside.

Take a fixed integral basis $e_t$ of $\mathcal O_K$. Its inverse embedding matrix gives $|\operatorname{coord}_t(z)|\le C_K\max_\sigma|\sigma z|$. Take a single bit length $H=O_K(1+\operatorname{polylog}(m))$ with $2^H$ strictly larger than the resulting coordinate bound. For each coordinate expand positive and negative parts separately by successive Euclidean divisions by two. This gives $x^+=\sum_\nu c_\nu\theta_\nu$ in the ring, where $c_\nu=\pm 2^i e_t$, $0\le i<H$, and $\theta_\nu$ is a $0,1$-valued label across the lanes. All bits are available by deterministic local processing at every vertex of $U$. There are $2[K:\mathbb Q]H$ of them, and all $\log|\sigma c_\nu|$ have a polylogarithmic upper bound. This is the signed-coordinate expansion in `Bits/Expansion.lean` 11–72, 84–116. A sign applied to the bit itself would lose idempotence in odd characteristic.

Use one independent pad $A_i$ per used entry, lane, bit and dyadic interval. Reuse these same pads for every packet needing that bit. Take a set of exactly one representative per residue modulo $\alpha$, e.g. the rational integers $0,\ldots,q-1$. These have bounded size since $q$ is fixed and $\mathbb Z/q\to\mathcal O_K/(\alpha)$ is an isomorphism. Hold the fresh diagonal on $U$ and set
\[
 r_0=\lfloor m^\xi\rfloor,\qquad \gamma=\beta_{r_0},\qquad
 L_i=\gamma\theta+A_i,\qquad s_i=d_i a/8,\qquad S_i=[s_i,q s_i].
\]
Each $L_i$ is held on $U$, with log width $O_K((1+\log q)m^\xi)$ by balance. For $d_i\le l\le2d_i$,
\[
 l[a/4,4b]\subseteq [2s_i,6400s_i]\subset(s_i,qs_i).
\]
This is the reason to fix $q>6400$. The horizontal low site is $(V,0)$. The parameter $l$ is chosen only in a test, after all these bands are fixed.

Each $S_i$ is a full fundamental interval with logarithmic length $\log q$. Lane-normalized counts and sizes, including inverses of $s_i$, are quasi-polynomial since $a^{-1}=O_q(m(1+\log m))$, $m^{-\xi}\le d_i\le m^\xi$, $V$ is polynomial, and all bit and holding bounds above are uniform. Since $Z>2V$, the integral for an entry in E 2777–2781 is bounded by $\int_{C(I_x)}s\,d\mu$ on the entire sector. The weight per scalar bit over dyadic intervals includes
\[
 \sum_i s_i^{-1}\le 16m^\xi/a.
\]
After the factor $1+h_i=O(m^\xi)$, the number of bits and sum of sector integrals give total cost $O(nm^{1+2\xi}(1+\log m)^C)\le nm^{1+10\xi}$ eventually. Multiplying this estimate by the full packet count would be unjustified. Reuse of one split and one family of pads per list entry is needed here.

For each packet, lane, bit and grouped correction run the preceding graph, with the *integral* letters $\theta$, $L_i$ and $A_i$. Split the anchor $y$ to begin. At an ordinary letter node sum the input cells, multiply by the letter and split into fan components. At a masked letter use one such operation for each source cell separately and retain exactly the prescribed target cells for that source. Use fresh independent labels for each split, even when the input happens to be zero. All these inputs are known at the center. A holding polytope consisting of the origin suffices as input to each of these splits. Use wall height $Z$ and tolerance $\epsilon=\exp(-(\log m)^4)$. Every vector component is an integer combination of signals confined to its assigned cell. By confinement we mean a holding support of at least $Z\|P\|$ outside the open cell. This property of linear combinations is used through the minimum of their knowledge profiles, or the union bound on spectra. A common holding polytope for all summands need not be claimed.

Let $R_e$ be the sum of the end-cell components of the run for group $e$ (with the packet, lane and bit understood). Write $C_e$ for its signed grouped coefficient. Replace $\beta_j w$ by
\[
 \beta_j w-\sum_{\nu} c_\nu\sum_{e\ {\rm correction}} C_e
                           \frac{\beta_j}{\gamma^D}R_e .
\]
Apply the seed's signed permutations and add. Thus the output is $z=\beta_j o-\mathcal R$. The integral quotient in this formula exists because
\[
 r_0D=O(m^{1+\xi}(1+\log m))=o(N),\qquad
 (\beta_j/\gamma^D)=(\alpha)^{j-r_0D}
\]
as fractional ideals and $j\ge N/2$. Perform this exact division in the number field before reducing the resulting integral element. Independent choices of balanced generators are allowed. The exact identity $\gamma^D(\beta_j/\gamma^D)=\beta_j$ is the one used at the test prime. Compare E 10741–10757 and `Upgrade/Packet.lean` 188–218.

For the width estimate put $c=(\log q)/[K:\mathbb Q]$ and $\eta=cr_0$. We have $\log|\sigma\gamma|=\eta+O(1)$ uniformly. Use nonnegative log-width upper bounds. Low letters have bound $\eta+O(1)$, pads and bits $O(1)$. A split on input bound $h\le m^4$ adds $O((1+\log m)^5)$, by E 7666–7681 with $Q=(2+h)JZ/\epsilon$, where $J$ is the cell count. Each sum pays at most the maximum incoming width with its coefficient plus the log fan-in. Source masks, zero coefficients and projections can simply keep the incoming bound. If a zero input is split using new labels, the propagated bound includes the split charge. It cannot be assigned width zero afterwards merely from its being a split of zero. Thus by propagation to the first alleged violation of the input bound, the width of every node is at most
\[
 \operatorname{polylog}(m)+O(k\eta+k(1+\log m)^5)=o(m^4),
\]
which validates the use of the split estimate throughout. In these sums we include the cost of adding all cells or source-restricted products. The multidegrees give the sharper final bound
\[
 \log|\sigma R_e|\le (D-m)\eta+O(k(1+\log m)^5)+\operatorname{polylog}(m)
\]
because each path pays for at most $D-m$ low letters. The integral outside multiplier has log absolute value $cj-D\eta+O(1+D)$. Summing the bit and group contributions including $C_e$ adds $O(k)+\operatorname{polylog}(m)$ to the upper bound. At each labeling a permutation selects just one input lane per output and packet, so there is **no** $\log n$ loss. The number of packets is polynomial in $R$. Hence
\[
 \log|\sigma\mathcal R|\le cj-m\eta+O(k(1+\log m)^5)+\operatorname{polylog}(m)
                         \le cj-\tfrac12m\eta
\]
eventually. Indeed $c>0$ is fixed and $m^\xi$ dominates every fixed power of $1+\log m$. Now $\log|\sigma o|\le\operatorname{polylog}(R)$ gives the required $cj+\operatorname{polylog}(R)$ for $z$, even at $j=N-1$. The saving in $\mathcal R$ is essential to change back from $\operatorname{polylog}(m)$ to $\operatorname{polylog}(R)$.

The number of scalar splits after padding is $n\exp(O((1+\log m)^2))$ including all packets, bits, groups, source masks and cells. With the preliminary splits their total error is at most
\[
 nm^{-200}+n\exp(O((1+\log m)^2)-(\log m)^4)=O(n/R).
\]
All upper bounds and all tolerances can be fixed from integer bounds in advance. Powers of two within a factor of two below the tolerances are equally good. One can round positive log-width bounds upward to integers and choose box sides by integer powers of two in the lattice split. All resulting coefficient, mask and fan choices and finite label sets then use number recursion relative to the single table of original data and ordered scalar comparisons. The bounds are independent of the length of the lane vector except for the stated linear factor.

Since $\gamma\equiv0\pmod\alpha$, a low residue is exactly the residue of the fresh pad. Therefore the residue copy at $(V,0)$ is a relabeling of a copy of that pad and can be inserted at the pad's creation in the computation of $J(T_*)$. At that moment it is an independent diagonal, so the difference between its contribution there and that in $H(T)$ is exactly
\[
 (\log q)\bigl(W(\operatorname{conv}(U\cup\{(V,0)\}))-W(U)\bigr).
\]
These differences sum to the low allowance. The nominal split costs agree in the two computations, and their total error is as above. For the normalized increment from reading $o\bmod\alpha$ at $\tau F$, compare two $J$ computations with and without this old read supplied before all extensions. The pad increments agree and the aggregate split costs differ by at most their total tolerance. The masks, old read baseline and tensor after reordering are unchanged. This proves both lower bounds of the digit contract from the seed, using the contextual form of E 7043–7067. The independent-pad price calculation in `Bits/Result.lean` 84–117 and the accounting in E 10839–10868 apply exactly here.


## Compact path witnesses and the tag calculation

### Closed tuples for paths of variable length

For each fixed coded algebra in a test use the compactification given by the countable direction table and closed addition graph. Fix the table of terms before the first induction on a path, and retain all intermediate terms obtained by the specified finite sums, products and cuts. A union, scalar or projection exclusion for a label computed by this graph is expressed on its spectrum by disjointness from the relevant closed set, allowing open inequalities by a union of rational closed boxes. The arithmetic tests in the compact data construction suffice.

Here are details to avoid any iterated choice of real witnesses. Take a path of $s_0$ composable blocks, where $0\le s_0\le 2k$, starting from a cut of the anchor. Its value at step $i$ is $v_i=D_{C_i}(u_i v_{i-1})$, with $v_0=D_{C_0}y$. Any occurrence of a nonzero integer multiplier can be discarded when tracing the last spectrum. Suppose a particular $P$ belongs to the last spectrum of $v_{s_0}$. For a suffix beginning at $j$, form one closed subset of the product of $2s_0+1$ copies of the compactification (unused coordinates free) by requiring
\[
 P_{s_0}=P,\qquad
 P_i\in\operatorname{spec}_m(v_i)\ \ (j\le i\le s_0),\qquad
 Q_i\in\operatorname{spec}_m(u_i),\quad P_{i-1}+Q_i=P_i\ \ (j<i\le s_0).
\]
All the additions are instances of the closed ternary relation. Nonemptiness is a number test, uniform in $j$ with $P$ as a fixed parameter. It holds for $j=s_0$. Given a point of the set for $j>0$, the cut shrinks the spectrum and the product rule supplies one predecessor pair in the last spectra, giving a point for $j-1$. This is induction on an arithmetic predicate. At $j=0$ take **one** tuple in the resulting closed set. Cell membership of every $P_i$ follows from the cuts. The argument never invokes associativity of the multivalued compactification addition. Nor does it use an internally long iteration of an operation selecting fresh real tables.

For sums over an internally finite list, membership in the last spectrum gives an index with membership there by the finite union rule. This follows by induction with $P$ fixed. Every further use of a path expansion reduces to this observation and the closed suffix argument. The reasoning uses one countable presentation of the algebra including its cuts. For the proof of passage from finite tests, the actual choice of that presentation is made by the separate upper argument.

### Direction and displacement bounds

If both ordinary coordinates of a point are finite all direction coordinates are given by the plane vector, by taking limits in the finite linear expressions. At any other point a sequence of approximating plane points has norms tending to infinity. Compactness of the unit circle gives a limiting direction, unique since two different directions are separated by a rational functional taking strictly opposite signs. Indeed their difference has opposite pairings with them, and a rational perturbation preserves both strict signs. A polytope with support positive in that direction has support $+\infty$ at the point, by choosing a single positive vertex pairing. Every homogeneous closed half-plane constraint imposes the corresponding closed constraint on that direction. Thus an element held with support at least $Z\|P\|$ outside an open cone has last spectrum in the open cone or the ordinary ball of radius $Z^{-1}$, using $G=3/4$. For infinite points the cone statement is about direction. Closed cones from the linear cuts impose the corresponding constraints also on infinite directions. In particular an open cell and another closed cell never overlap away from zero in these uses.

For any listed linear coordinate, lower bounds on the two summands in a closed addition triple add. If the sum coordinate is finite then both summand coordinates are finite and add ordinarily. Indeed approximate by plane graph points, or observe that in the extended line a limit of two lower bounded coordinates can diverge only upwards. The same statements hold for upper bounds. The graph closure alone need not assign a value to opposite infinities.

Write $E_w$ for the ordinary endpoints with $0.9\le s\le1.1$ and $r/s\in I_w$. Suppose a path as above reaches an endpoint $P\in E_w$, where each $u_i$ has spectrum in the open $I_x$ sector or ball of radius $Z^{-1}$. The anchor lies in the $I_y$ sector or ball of radius $M^{-10}$. The initial and letter horizontal coordinates are bounded below by $-M^{-10}$ and $-Z^{-1}$, respectively. Thus $s(P_i)\ge -M^{-10}-i/Z$ by forward induction. The previous paragraph starting with the finite endpoint now makes every horizontal coordinate finite by backward induction. An infinite point in one of the bounded slope sectors would have $s=+\infty$, so the initial and letter vectors are finite. All the additions are then ordinary plane additions. This specific argument avoids trying to perturb a normal at infinity.

Let $\varepsilon=2k(1+L)/Z$. Along the path the total decrease in $s$ and total increase in $\ell$ are each at most $\varepsilon$, by the sign conditions on the letter sector and the small ball bound. Consequently
\[
 \ell(P_i)\ge0.9(1-2/q)-\varepsilon,\qquad s(P_i)\le1.1+\varepsilon .
\]
The first excludes the small-ball anchor since $LM^{-10}\le2M^{-8}$. Hence $s(P_0)\ge\ell(P_0)/(1+q^{-2})$, $s(P_i)\ge s(P_0)-\varepsilon$, and $\ell(P_i)\le(1+q^{-2})s(P_0)+\varepsilon$. In particular
\[
 0.8\le s(P_i),\,\ell(P_i)\le1.2,\qquad
 \|P_i\|\le 6M
\]
by $r=a_x s+g\ell$ and $g\le2M$. The regularizing maximum in $t$ therefore chooses $\ell$.

Check the clip separately. For the raw values $R_i=s(P_i)/\ell(P_i)$,
\[
 R_i-R_{i-1}
  =\frac{s(Q_i)}{\ell(P_i)}
   -\frac{s(P_{i-1})\ell(Q_i)}{\ell(P_i)\ell(P_{i-1})}.
\]
For a sector letter this lies between $s(Q_i)/2$ and $2s(Q_i)$ since $1/0.8+1.2/(0.8^2q^2)<2$. For a ball letter it has magnitude at most $4(1+L)/Z$. The accumulated negative change is at most $4\varepsilon=o(1/q)$. Hence
\[
 \frac1{1+q^{-2}}-4\varepsilon\le R_i
     \le\frac1{1-2/q}+4\varepsilon .
\]
Both endpoints of this interval are strictly inside the clip for large $m$, uniformly in $M$. Thus $t(P_i)=R_i$ along the entire path. In each displacement the two sampling errors and any ball error are at most $2U_0^{-20}+4(1+L)/Z=o(a)$. The full displacement is at least $1/(3q)$ using $R_0\le1$ and $R_{s_0}\ge1/(1-1/(2q))$, so a slow block of a nonzero summand cannot reach this endpoint. Here one first fixes a nonzero block of $S(a)_n$, then expands it into paths with the same endpoints. A cancellation between paths of one block cannot shift the two endpoint cells.

### Applying the identity and excluding Keep terms

From now on apply $h$ and reduce at the test place before applying the map to the algebra. The conjugate of $\gamma$ generates an ideal supported above $q$, hence is a unit at every test prime $p\ne q$. For the binary fan, compose the chosen linear cuts, including both children at each subdivision, obtaining maps $D_C$ with $\sum_C D_C=1$. At each tag the spectrum of $D_C u$ is contained in that of $u$ restricted to the closed cell. Neither commutation nor idempotence of the cuts is used. Define the column $\mathbf D$ and summation $\Sigma$ and put $T_u=\mathbf D M_u\Sigma$, with $M_u$ multiplication by $u$. Then $T_uT_v=T_{uv}$ by $\Sigma\mathbf D=1$. Thus the letters commute, $T_\theta^2=T_\theta$ and $T_\theta=T_{L_i/\gamma}-T_{A_i/\gamma}$. The element $1$ in a matrix polynomial is the identity of the direct sum. In general $T_1=\mathbf D\Sigma$ is only an idempotent.

Apply the identity to $\mathbf D y$. All bit, low and pad letters before masking have the sector-or-ball confinement already proved. The slow part misses $E_w$. For a Keep term pick the interval containing $l$, and $m$ occurrences of its normalized low letter in the window. Split the letter by horizontal cuts at $a'\in(a/4,3a/10)$ and $b'\in(3b,4b)$, giving pieces in $s\le a'$, $a'\le s\le b'$ and $s\ge b'$. The middle piece passes tag one everywhere. Indeed its possible spectrum forces $l s\in\operatorname{int} S_i$ and $V s\ge Va/4>3/4$, where the low test applies, and scaling and cutting preserve that tag. Its last spectrum avoids the origin.

Expand by multilinearity, still with commuting letters since the pieces enter as $T_u$ for algebra elements $u$. If a side piece occurs, choose just one such slot for this term. For the lower piece, the rightmost-factor argument gives an expression retaining $\delta\ge a$ there. On any contributing path the step would have $\delta\le 2a'+o(a)<a$. For the upper piece the leftmost-factor argument retains $\delta<b$, whereas $\delta\ge b'/2-o(a)>b$ since a ball step is impossible. Both contradict the path estimates. If all designated pieces are middle ones, the number of tags passed everywhere increases by at least one at each such step up to $m$. Every contributing decomposition of that product has a nonzero letter momentum and hence uses the additive rule. Other letters preserve the old lower bound even at two origins by the maximum rule. Cuts preserve tags. Induct on the path with the arithmetic predicate that the closed spectrum at the required positive index is empty (degree zero in tags is vacuous). After $m$ designated letters the last spectrum is empty. The finite path expansion and union rule finish the Keep argument. A simultaneous projection of several side slots would have required a commutation assertion that is unavailable.

These estimates correspond to E 11038–11171 with a shorter clock range. The Lean modules `Tag/Speed.lean` 21–65, `Geometry/Motion.lean` 143–235, `Tag/Grades.lean` 51–228 and `Window/Credit.lean` 116–181 track local forward and backward conditions and graded matrices. The closed-tuple argument here works directly with the finite paths and dispenses with a data type of grades of arbitrary endomorphisms.


### Discrepancies of actual splits, including a masked occurrence

Use agreement at $P$ to mean exclusion from the last spectrum of the difference, as in E 10870–10893. At an ordinary split of a total $v$ into components $v_C$, the discrepancy in cell $C$ is
\[
 v_C-D_Cv=\sum_{B'\ne C}(D_{B'}v_C-D_Cv_{B'}).
\]
Each summand has last spectrum in the ball $\|P\|\le Z^{-1}$, by the open confinement of the integral split outside this ball and the closed-cell cut. The formula still holds after common scaling. For a source-restricted product followed by target masking, apply the same formula to the full split *before* the target mask and then keep only the selected components, setting all others to zero. It would be false to require the retained pieces themselves to sum to the unsplit product.

At a node of degree $d_*$, scale the integral value in the tag model by $\gamma^{-d'}$, where $d'$ counts low and pad occurrences to that node. These indices agree on all inputs to a sum. Compare with the corresponding value computed by the formal matrices, starting at $\mathbf D y$. The last spectrum of each discrepancy lies in
\[
                \ell\le (d_*+1)L/Z .
\]
At degree zero use the anchor split. An unmasked letter maps old errors through $T_u$ and adds a fresh split discrepancy. On the entire normalized letter spectrum $\ell\le L/Z$ since it is negative in the open letter sector, including at infinite directions, and otherwise bounded by the ball. Addition of upper bounds on the closed addition graph therefore gives the next bound by the last-spectrum product rule. For a masked letter, apply this argument to each restricted source vector and project destinations, then sum over sources. Individual linear operations preserve the bound. This proves the induction using arithmetic tests of exclusion from the open half-space above the displayed threshold. The bound is $o(1)$ at all contributing nodes, while $\ell>0.7$ in $E_w$. Hence $\gamma^{-D}R_e$ agrees on $E_w$ with the end-cell sum of the formal masked term, which equals that of the original commuting term. Compare `Tag/Compare.lean` 45–119 and E 10991–11035.

For an interior slope in $E_w$, all contributions to $T_\theta\mathbf D y=\mathbf D(\theta y)$ come from end cells. Thus $\theta y$ agrees there with $\sum_e C_e\gamma^{-D}R_e$. Also $w$ agrees there with $xy$ by the seed, and $xy$ agrees with $x^+y$. Indeed the discarded pieces have spectrum in the ball of radius $M^{-10}$. If $P$ is in $E_w$ and $Q$ is in that ball, $P-Q$ is finite and has slope differing from that of $P$ by at most
\[
 (1+M)M^{-10}/(0.9-M^{-10})<g/(2q).
\]
The anchor sector has slope separation at least $g/(2q)$ from $I_w$, and the small-ball anchor is impossible by the horizontal coordinate. The product rule gives the agreement. Multiply by the integral coefficients, using the exact identity for the quotient before reducing, and add over bits. This proves the adjusted packet passes the last tag there.

For the rest of the band $0.9\le s\le1.1$, including both boundary rays of the output sector, the holding bound of $w$ and the open confinement of every integral end component separately exclude that spectrum. At an infinite point of the band the vertical coordinate is infinite. In plane approximants the horizontal coordinate is eventually in $[1/2,2]$ and the slope leaves every bounded seed sector, so the support bound $100$ on $w$ still applies by continuity. For a permutation of lanes, write the permuted packet as a sum over input lanes using the zero-one matrix entries of the permutation. Each entry is held with support at least $1000|s|$ and hence has last spectrum only in $|s|\le(3/4)/1000$. To contribute at $s=1$ the other factor would need finite horizontal coordinate in the excluded band. This proves the tag condition after permutation and summation, even beyond the requested aperture. The spectrum argument uses a sum over lanes. The width bound instead evaluates the selected lane pointwise.

## Free reading without an auxiliary extension

Work in $G_N=\mathcal O_K/(\alpha^N)$ with the original, unconjugated values. The equality $(\alpha^N)\cap\mathbb Z=q^N\mathbb Z$ follows from the valuation of $q$ being one and that of every other rational prime zero at $(\alpha)$. Both residue rings have size $q^N$ by the degree-one norm. Thus $G_N\cong\mathbb Z/q^N\mathbb Z$ and products are biadditive operations allowed by E 3518–3521. Use the profiles
\[
 H_0(P)=10\ell(P)_+,\qquad f_A(P)=\max(h_U(P),Vs).
\]
All profiles used in this argument are minima and maxima of support functions of polytopes containing zero, or their infimal convolutions. In particular $H_0$ and $s_+$ are segment supports. A value confined to a cell is known on a finite profile $f_C\ge Z\|\cdot\|$ off its open cell. Every integral letter reduced in $G_N$ is known on $H_0$, since $H_0=0$ on the letter sector and $Z\ge 10L$ handles its complement.

The low residue leg is a physical copy of a label in bijection with the whole pad. At that individual site apply the inverse bijection, then reduce the representative modulo $\alpha^N$. This is a deterministic operation on the site label. The output is known on $f_A$ by taking the maximum with its profile on $U$. No homomorphism lifting $\mathbb Z/q$ to a system of representatives in $\mathbb Z/q^N$ is assumed. For $N\ge2$ such a homomorphism splitting reduction cannot exist, because every element killed by $q$ maps to zero modulo $q$. The local copy provides information that an abstract zero-increment certificate for the residue alone would not supply by this argument.

Here is the precise local recovery rule. Suppose $u=\sum_D u_D$ is a sum of confined components and $u$ is known on a profile $f$ that dominates $H_0$ on the open cell $C$. Subtract the other components. The profile $\min(f,\min_{D\ne C}f_D)$ is at least $H_0$ on the open cell $C$. Its maximum with $f_C$ dominates $H_0$ everywhere, also on the boundary. Thus $u_C$ is known on $H_0$. This proof uses the exact sum identity and applies even to a split of zero into nonzero components.

For a marked block from $C$ to $C'$ we have $t_{C'}-t_C\ge a$. Let $u_C$ be the input component. We claim that $f_C*f_A$ dominates $H_0$ on the open cell $C'$. In fact $f_A(Q)\ge U_0^{35}\|Q\|$ everywhere, using the wall off the letter sector and $s\ge\|Q\|/\sqrt{1+M^2}$ in it. Suppose a decomposition $P=P'+Q$ in the ordinary plane violated the claim at $P$ in that open cell, i.e.
\[
 f_C(P')+f_A(Q)<10\ell(P)_+ .
\]
Nonnegativity gives $P\ne0$ and $\|Q\|/\|P\|<10L U_0^{-35}\le20M^2 U_0^{-35}=\epsilon_0$. Then $\|P'\|\ge(1-\epsilon_0)\|P\|$ and $Z(1-\epsilon_0)>10L$, so $P'$ must be in the open cell $C$. The unit directions of $P,P'$ have chord distance at most $2\epsilon_0$ by adding and subtracting $P'/\|P\|$. Lipschitz continuity and the two sampling errors now give
\[
 |t_{C'}-t_C|\le 2U_0^{-20}+40M^9U_0^{-35}=o(a),
\]
a contradiction. Therefore the claimed dominance holds for every decomposition and hence for the infimum. Taking the biadditive product of the known values $u_C$ and $A$ supplies it for their product. Apply local recovery to the complete split of this product to obtain $H_0$ knowledge of each retained destination. Discarded destinations output zero. The sum over sources gives the required knowledge on every component of the marked operation.

For every ordinary letter, if all input components are known on $H_0$, their sum multiplied by the letter is known there since $H_0*H_0=H_0$ by subadditivity and the split $P=P+0$. The same local recovery gives that profile for each output. Integer linear combinations and masks preserve the common profile. Thus by induction through the graph every node with marked count one has all components known on $H_0$. At intermediate gates used to implement a marked operation this assertion is made only after destination masking. The incoming components remain confined at every gate by the minimum rule. The argument builds a finite list of knowledge certificates for each assertion and only uses finite vertex data and comparisons. It can be encoded by accumulating the list of derivations along the graph.

In an end cell $H_0\ge s_+$ by the seed ratio. Off its open cell the confinement profile dominates $s_+$. Taking the maximum yields $s_+$ for each final end component, therefore also for $R_e$. Multiply by the reductions of the *whole integral* constants $C_e c_\nu\beta_j/\gamma^D$ and add. Each permutation entry is known on $s_+$ by its holding bound, and $s_+*s_+=s_+$, so permuting and summing preserves this profile. This proves every entry of $z-\beta_j o\bmod\alpha^N$ is known on $s_+$ and hence on the required $F$. The finite rules preserve this conclusion in every extension retaining the used copies and pointwise identities. No inverse of $\gamma$ in $G_N$, incidence test on all possible extensions, or quotient by an arbitrary class of known functions occurs in the construction.

The local recovery and propagation agree with `Peel/Propagate.lean` 55–158. The calculation here uses only actual finite profiles. In particular it avoids treating the indicator of an open cell as a finite read profile. This distinction matters in applying E's version of the knowledge rules.


## Negative controls

An explicit three-cell example tests three algebraic steps at once. Take times $0,\tfrac12,\tfrac52$, window $[1,2)$, and matrix units numbered from zero. Put
\[
 S=E_{10}+E_{11},\qquad H=E_{20}+E_{21},\qquad M=S+H .
\]
Then $S^2=S$, $HS=H$ and $SH=H^2=0$. Thus $M^2=M$. The blocks of $S$ have displacement below one, those of $H$ lie in $[2,4)$, and $M$ has no single-letter middle component.

For two slots carrying $M,M$ the coefficient of $\lambda_1\lambda_2$ in $E$ is $M$. The middle degree-two factor, which selects total displacement in $[2,4)$, takes the projection of $M-2HS$, namely $-H$. There is no degree-one middle part, so the inverse window coefficient is $H$. If the rightmost slot only is masked to keep displacements at least one, its matrix is $H$ and the coefficient in $E$ is $MH=0$. Now there is just one high-times-low product $HS$. The inverse window coefficient remains $H$. Masking *both* slots gives $H,H$, for which the coefficient is zero. The same zero is obtained if only the first factor is masked, giving $H,M$, because the coefficient in $E$ is now $HM=H$. This shows that order after moving the slot matters and that separately legal one-slot projections cannot be applied simultaneously without a new proof.

In the masked pair $M,H$, the actual mixed coefficient of $E^{-1}$ is $HM=H$. Using the original order would give $MH=0$. Indeed at threshold one the single-slot fast factors are $H,H$, both products with these in the degree-two recursion vanish, and the mixed coefficient of the fast factor is $-H$ or $0$ respectively. At threshold two the mixed coefficient vanishes in both calculations. Hence the erroneous same-order inverse would compute zero for the desired window on this pair. All these examples survive in characteristic two, since $H\ne0$ there too.

Other unsafe substitutions have simple witnesses. A split of zero into $u,-u$ has no small-width guarantee without using the chosen box bounds. A copy of a pad value can only be reconstructed from its residue when distinct pad values have distinct residues, as $0,q$ show already over $\mathbb Q$. An equality merely modulo $\alpha^N$ cannot be transferred through the tag map, since $\alpha^N$ maps to a unit there. The only reductions modulo $\alpha^N$ in the high digit construction are in the proof of free reading of the integral correction.

## Interface checks

For the following working versions, the relevant mathematical interfaces match this derivation. Version prefixes are from SHA256.

* `admissible.tex` `6d7697fa` lines 112–264 supply the exact direction field, dense affine offsets, negative descriptions of spectra and a stronger closed-tree witness calculation. Its choice $b_i=\tau_i+1$ at a failed tag works because both points are in the last spectrum. The exceptional maximum condition can be imposed as a closed alternative at the pair of origins.
* `reflection.tex` `eacbf901` lines 33–83, 155–216 and 1910–1955 give the common seed data, signed permutations, contextual fan split and joint direction choices. Its fan already uses the maximum-norm convention. Taking $H_0=m^4$ for the bound in that fan lemma is allowed throughout the correction graph, while the split boxes propagate their actual width bounds. The profile $H_0(P)$ of the free-reading argument is unrelated to that numerical parameter.
* `pressure.tex` `b10ef83e` lines 27–105 and 439–471 give finite profiles and the knowledge rules used above. Every convolution in the free-read proof is nonnegative and finite by the decomposition $P=P+0$. It is a finite homogeneous PL profile.
* `upper.tex` `4f64d3f5` lines 747–846 and 1292–1308 supply a single arithmetic presentation of the term algebra and the homogeneous and dense-offset cuts after rescaling. The two new horizontal cuts used here lie in open intervals, so no equality search for a prescribed real offset is needed.


## Correction of source locations for the archived edition

The [original working file](../history/digit-audit-original.md.txt) is retained. The two shorthand references to the speed conditions and to bit expansion ran past the respective ends of the files. The corrected ranges include the final safe region condition at line 65 and the signed expansion with its width bound through line 116. Only the line ranges changed before this entry. See the [source index](../../../../verification/erh/clock-sources.md).
