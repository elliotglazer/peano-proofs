# Branching the reference tests

**Research draft.** The [matching-powers construction](hadwiger-nelson-powers.md) admits a bound with four exponentials over a polynomial in the dimension and reciprocal gap. There are two changes. First, the sample count for a walk of width $A$ can grow logarithmically in $A$. Second, a node of the reference construction can give each smoothing shift its own child. The independently sampled rotations use the whole finite tree. The argument by decreasing band probabilities uses a weighted average over its branches.

## 1. Statement

Use $E_0(x)=x$, $E_{j+1}(x)=2^{E_j(x)}$, $n\ge2$ and an integer $u\ge1$. Put

$$
 X=65536+16n+u,\qquad Z=X^{2^{22}},\qquad I=E_3(Z-1).
 \tag{BB1}
$$

Use $p,T,N,D$ of [(Y2)](hadwiger-nelson-slices.md) and the constructible sets $\mathcal C_I$ of [(A2)](hadwiger-nelson-powers.md).

**Theorem.** The induced unit-distance graph on

$$
 \mathcal C_I^2\times D^{\,n-2}
 \tag{BB2}
$$

has chromatic number greater than every $k\ge2$ with $\mu_{n,k}\ge1/u$. For a [labelled certificate](hadwiger-nelson-quantitative.md) of strict gap $g$ and unit coefficient $a$ one can take $u=\lceil ka/((k-1)g)\rceil$. There are at most $E_4(Z)$ vertices. Each coordinate has degree at most $E_4(Z)$ and admits an integer polynomial and dyadic isolating interval with coefficient heights, absolute endpoint numerators and denominators at most $E_5(Z)$. The simultaneous weighted conclusion (Y5) holds on a subset. The argument is uniform in $\mathsf{ACA}_0$.

We retain the planar arithmetic, margins, list of scales and cap (A3)–(A13), the dyadic tags (K7)–(K9), and the horizontal and vertical tests (Y6)–(Y14). Only the construction of the simultaneous planar average [(P1)](hadwiger-nelson-planar.md) changes. Throughout §§2–3 the symbols $a,\delta,\rho,v$ refer to its local parameters. Let $R$ be the number of energy scales of [(D6)](hadwiger-nelson-sparse.md), distinct from the stencil parameter of (A6).

## 2. Sample counts

In (D2) write

$$
 D_g=\lceil64(B+1)/\beta\rceil,\qquad
 C_{\log}(d,B,\beta)
   =\left\lceil 1024(1+d\lceil\log_2 D_g\rceil)/\beta^2\right\rceil .
 \tag{BB3}
$$

This many samples suffice by the same proof, since

$$
 4 D_g^d\exp\big(-8(1+d\lceil\log_2 D_g\rceil)\big)<1 .
$$

For $d\ge1$ we use the estimate

$$
 C_{\log}(d,B,\beta)
 \le 2^{16}d\beta^{-2}\big(1+\log_2(B+2)+\log_2(1/\beta)\big).
 \tag{BB4}
$$

Apply (BB3) to the two ordinary walk samples $\ell$ and $c_i$ in (D7). Keep the exact tags specified in §3 of the [compass proof](hadwiger-nelson-compass.md). For the empirical line targets keep (D3) unchanged, including its larger sample count, with the enlarged reference list of §5 of the matching-powers proof. These choices preserve all the operator and target errors in (D3) and (D5)–(D10).

## 3. Replacing the chain of reference lists

Write $\mathcal D$ for the prescribed list of $d\ge1$ plane tests of lengths at least $c>0$. Set

$$
 r=\left\lceil\frac{2^{20}dR}{a\rho}\right\rceil .
 \tag{BB5}
$$

The root has references $B_{\varnothing}=\mathcal D$. At each vertex $s$ at depth less than $r$ build an independent box for each query $z_*\in\mathcal D$, with normalised references $B_s/z_*$. Use (D6)–(D10) with (BB3) and the parameters of (A11)–(A13). The choices at a vertex, including every comparison and every word in every sampled smoothing list, are made before passing to its children.

For each query, scale $1\le i\le R$ and shift $w$ in that box's $H_i^\sharp$, including its tag, take a separate child $s'$. Let $\sigma_w$ be the physical rotation of the indicated shift. Set

$$
 B_{s'}= B_s\ \cup\ \sigma_w B_s .
 \tag{BB6}
$$

The transition law on children chooses a uniform query, a uniform scale, then $w$ with its $H_i^\sharp$ probability. Repetitions may be retained as separate children. A node at depth $j$ has at most $2^j d$ references, however many siblings it has.

Use as the actual sampler the uniform product of **all** the boxes at nonterminal vertices, with the physical rotations composed. The tree probabilities are only for finding a suitable vertex in the proof. All events in what follows are on this one product source. For a fixed additive character $\chi$ and a sample with total rotation $U$, let $\mathcal A_s$ be the event that $z\mapsto\chi(Uz)$ fits a single ordinary linear form on $B_s$ within $<\delta$ turns and with norm at most $H_*/c$. By (BB6) every child event implies its parent event.

Along any branch the sum of the drops $\Pr(\mathcal A_s)-\Pr(\mathcal A_{s'})$ is at most one. Take the average over the transition law. There is a nonterminal vertex $s$ at which the average drop to its children is at most $1/r$. All drops are nonnegative. Thus, simultaneously for every query and scale at this vertex, we have

$$
 \mathbb E_{w\sim H_i^\sharp}
 \big(\Pr(\mathcal A_s)-\Pr(\mathcal A_{s'(w)})\big)
 \le dR/r\le a\rho/2^{20}.
 \tag{BB7}
$$

This choice of vertex can precede the choice of discarded query or energy scale.

Set $f=1_{\mathcal A_s}$ and act in a single indicated box, keeping the other boxes as auxiliary variables. Off the wrap set of (D8), a shift by $w$ takes an element of $\mathcal A_{s'(w)}$ into $\mathcal A_s$. Indeed all planar rotations commute, and precomposing the child's fitting form with $\sigma_w$ preserves its norm. Its values on $B_s$ give the required fit after shifting by $w$. Thus the measure exiting $\mathcal A_s$ is at most $\Pr(\mathcal A_s)-\Pr(\mathcal A_{s'(w)})+v$. Incoming and outgoing masses agree under this permutation. Hence

$$
 \begin{aligned}
 \mathbb E_{w\sim H_i^\sharp}\|U_w f-f\|_2^2
  &\le 2(dR/r+v),\\
 \|H_i f-f\|_2
  &\le\sqrt{2(dR/r+v)}+\beta .
 \end{aligned}
 \tag{BB8}
$$

The second inequality uses Jensen and the operator norm error of (BB3). The first inequality replaces the individual shift bounds of (D12). The second inequality is exactly the bound needed there. The binning uses the full $H_i f$, so the pointwise variation of this binned coordinate under **every** short shift still follows from full walk smoothing.

To see the remaining argument, suppose the unnormalised mean on $\mathcal A_s^c$ has modulus at least $a$ for any query $z_*$. Take its box and use the scale of (D10). With the extra binned coordinate $H_i f$, (BB8) gives

$$
 \|(1-\Pi)f\|_2^2
 \le\big(\sqrt{2(dR/r+v)}+\beta+v\big)^2\le a\rho/1024
$$

as in §4 of the sparse proof. The selection using (D13) gives a cell of band probability at most $\rho/64$ with at least $7/8$ good targets. Membership in the normalised band implies $\mathcal A_s$ by dividing by $z_*$. Thus (A14) and its upper bound contradict one another. This proves the simultaneous discarded-mean bound. Keeping the fitting forms on $\mathcal A_s$ with their original masses gives (P1), including the common cap. The choice of the tree vertex may depend on the character. All physical words were fixed before seeing it.

## 4. Counting the boxes

Apply the changed planar construction exactly once, to the list of (Y6). All logarithms in the count are to base two. Write

$$
 V=X^{2^{21}+100},\qquad W=2^{10V},\qquad Y=2^{\,2^{W^{10}}}=E_3(100V).
 \tag{BB9}
$$

### 4.1. Entry bounds

Use §6.1 of the matching-powers proof up to the choice of $M_f$. In particular, $d,R$, the old depth $r_*=\lceil 2^{20}/(a\rho)\rceil$, the preliminary circle size, $S,N_*,G_*,P_*,1/v,1/\beta$, the planar arithmetic parameters and the enlarged ratio $X_0/b$ for $b$ references are bounded by $2^V$. The $p,T,N$ of (Y2) and $pH_*$ fit the same bound. Thus $r\le dRr_*\le W$ and $M_f=2^{R+1}M\le 2^{2W}$.

Along every branch $b\le 2^r d\le 2^{2W}$. In (D3) one has $X_0\le 2^{3W}$ and $t_0\le2^{W^2}$ by $C(d,B,\beta)\le 2^{20}(d+1)(B+1)\beta^{-3}$ for the original sample rule. These bounds are fixed at entry to every box. In particular future values of $m'$ and $T_i$ cannot change them.

### 4.2. One box

At the beginning of energy scale $1\le i\le R+1$ write $m$ for the generator count and $A$ for the walk length. We claim

$$
 \log m\le iW^4,\qquad \log(A+1)\le 2^{iW^2}.
 \tag{BB10}
$$

The initial values are $m=1,A=128$. Suppose (BB10) holds at $i\le R$. The main sample $\ell=C_{\log}(m,mA,\beta)$ satisfies

$$
 \ell\le m\,2^{(i+1)W^2}
$$

by (BB4), since $\log(mA+2)\le 1+iW^4+2^{iW^2}$ and $\beta^{-1}\le W$. Consequently

$$
 \begin{aligned}
 U&=M_f(1+2\ell^2), &\log U&\le 2(i+1)W^4,\\
 m'&=m+t_0(2P_*^2+G_*M_f\ell),&
 m'&\le m\,2^{(i+4)W^2}\le 2^{(i+1)W^4}.
 \end{aligned}
 \tag{BB11}
$$

Here $(i+4)W^2\le W^4$ since $i\le W$. Padding with identity generators is allowed. For the binning and width in (D7), use

$$
 \begin{aligned}
 L_*&=1+t_0 N_* U^S,\qquad \xi=v^2/(32 L_*),\\
 L_{\rm word}&=100(m'+1)(S+2)(A+1),\qquad
 T_i=\lceil(8 L_{\rm word}/\xi)^2\rceil .
 \end{aligned}
$$

The preceding bounds give $\log(1/\xi)\le W^8$ and $\log L_{\rm word}\le\log(A+1)+W^7$. In particular

$$
 \log(T_i+4A+1)
 \le 2\log(A+1)+W^{10}\le 2^{(i+1)W^2}.
 \tag{BB12}
$$

This proves (BB10) at the next scale. Applying (BB4) once more with $m',T_i$ gives

$$
 c_i=C_{\log}(m',m'T_i,\beta)
 \le m'\,2^{(i+2)W^2}\le 2^{(i+2)W^4}.
 \tag{BB13}
$$

In particular the large walk length enters the smoothing **sample count** only by its logarithm. The full smoothing law is still used for the cell partition.

### 4.3. The tree and product

The number of children per node is at most $d R M_f\max c_i\le 2^{W^6}$. There are at most $(1+2^{W^6})^r\le 2^{W^8}$ nodes, including leaves. At most $d$ boxes occur per node. For each box the last generator count is $m_f\le2^{2W^5}$. By (D8),

$$
 L_{\max}=2^{R+1}\max_i(L_{\rm word}(i)+m'_iT_i),\qquad
 P_0=2\lceil8(m_f+1)(L_{\max}+1)/v\rceil+1.
$$

Equations (BB10)–(BB12) give $\log P_0\le 2^{W^5}$, since the logarithm of every $T_i+1$ is at most $2^{(W+1)W^2}$. The full product, including the independent preliminary circle in (Y6), has word count $b_{\rm out}$ satisfying

$$
 \log b_{\rm out}
 \le \log W+2^{W^8}d\,\big(2W+2^{2W^5}2^{W^5}\big)
 \le 2^{W^9}.
 \tag{BB14}
$$

This uses every tag and all $P_0^{m_f}$ ordinary words for each box. No sampling of the final product is assumed.

## 5. Registers and a smaller common field

In fact a smaller set in (BB2) gives degree at most $E_3(Z)$ and polynomial heights and isolating data at most $E_4(Z)$. We give an explicit version since the large word count in (BB14) comes from **products** of a much shorter list of generators.

Put

$$
 h_0=E_2(Z-2),\qquad Y_0=2^{W^{10}}=E_2(100V).
 \tag{BB15}
$$

Let $\mathcal S_{h_0}$ be the set of sums of up to $2^{h_0}$ real values obtained as follows. Use one common program of at most $h_0$ field operations and nonnegative square roots starting from $0,1$. Each summand can continue that program separately with at most $h_0$ field operations **without additional roots**, and select an output register. This defines a finite set with

$$
 \mathcal S_{h_0}\subseteq \mathcal C_I
$$

because $h_0+(h_0+1)2^{h_0}\le 2^{2h_0}\le I$. Each coordinate may choose its own common program.

### 5.1. The program

All final generators in all boxes, their tags and the preliminary circle can be formed in one program of length at most $Y_0^{100}<h_0$. Here are details of the budget.

* By (BB9)–(BB14) the numbers of boxes, references per box, energy scales, sampled main and smoothing words including their tags, line targets, stencil directions, recipes and gates per target, and final generators per box are each at most $Y_0$. Every ordinary word exponent used in their construction has at most $Y_0$ bits by (BB10)–(BB12). The same holds for exponents in the final boxes by the bound for $P_0$. Raising a unit complex number to such an exponent takes at most $100(Y_0+1)$ real operations by repeated squaring, multiplication and conjugation.
* The real entries of (P3) before scale division have modulus at most $4pM^{S+3}$ as in §5.3 of the compass proof, since $c=1/p$. After division by any $\gamma$ in (A10) this is bounded by $4p H_*$ by (A13). Thus all floors used for the line targets have modulus at most $2+4pH_*(QX_0+1)\le Y_0^{10}$. The other literals for constructing the physical data, including the integer choices in (A7)–(A10), fit $Y_0^{10}$ as well, apart from the already counted ordinary exponents. Binary addition and doubling produce any needed literal in at most $100Y_0$ instructions.
* Work through the tree in order of increasing depth. A child uses the parent's references and a single smoothing word from the completed parent box. At the start of each box the list of at most $X_0\le Y_0$ real entries requires chords, at most $S$ factors per descendant and the scale divisions of (A10). Computing the $t_0$ targets uses at most $X_0+1$ input integers per target and the specified floors. Each target then has at most $P_*$ directions and $G_*$ gate occurrences with the work bound (A11). These operations, including the basis calculations and all literals, cost at most $Y_0^{12}$ per box. All signs, recipe selections and empirical indices are fixed during the finite search before the program is written.
* At each energy scale each sampled word uses at most $Y_0$ powers, each with the operation bound above. Every tagged comparison is computed from the main words, directions and gate data as in (P17). Each tag has a construction of length at most $100(M_f+1)^2$ using half angles. The next generator list needs one square root of a complex unit per entry, obtainable with real square roots. These operations together with the reference rotations in (BB6) cost at most $Y_0^{12}$ per scale and box, allowing separate loops over all targets, gates, sampled words and generators. Multiplication by the number of scales and boxes and inclusion of the (Y6) circle fit $Y_0^{100}$. This counts the data for the chosen samples. The time for finding them by exhaustive search is separate.

Each final rotation is a product of one word per box times one preliminary circle element. With the common program available, producing its contribution to either planar coordinate of (Y13), including the grid integers and division by $p$, takes at most $Y_0^{12}<h_0$ field operations by the same powering bound. There are at most $b_{\rm out}\le 2^{Y_0}\le 2^{h_0}$ contributions. Consequently the support in (Y13) lies in

$$
 \mathcal S_{h_0}^2\times D^{\,n-2}\ \subseteq\ \mathcal C_I^2\times D^{\,n-2}.
 \tag{BB16}
$$

Every dyadic coordinate in $D$ also fits a single program of length less than $h_0$. Equations (Y7)–(Y14) now give the chromatic and weighted conclusions.

### 5.2. Degree, height and size

For (BB2) itself, (K12) and §6 of the compass proof give the claimed bounds since $I^6\le E_3(Z)$. For the smaller graph (BB16), write $h=h_0$. All summands of a given coordinate lie in a single field of degree $D'\le 2^h$. For each summand run the height calculation of that same section on its at most $2h$ instructions. There is an integer denominator $b\le B$ making the numerator an algebraic integer with all conjugates bounded by $B$, where $\log_2(2B)\le 2^{8h^3}$.

For the sum of $l\le 2^h$ terms use the product of these denominators. Each summand's adjusted numerator has all conjugates of modulus at most $B^l$, so the denominator and all conjugates of the integral numerator of the sum are bounded by $B'=(l+1)B^l$. Thus $\log_2(2B')\le 2^{10h^3}$. Taking the product over field embeddings gives a polynomial of degree at most $2^h$ and height at most

$$
 (2B')^{D'}\le 2^{\,2^{11h^3}} .
$$

The isolating estimate of §6 of the compass proof with this degree and height gives both endpoint numerators in absolute value and denominators at most $2^{2^{12h^3}}$. This is at most $E_4(Z)$ since $12h^3\le E_2(Z)$. The degree is at most $E_3(Z)$.

All additional constructions are finite tree recursions, finite probability averages and integer counts. The tree depth and every word length are bounded before any character is evaluated. This preserves the arithmetic interpretation of the preceding proofs.

## 6. Replaying the two bounds

The [radial compiler](../scripts/hn_compass.py) and the [near-unit compiler](../scripts/hn_near.py) both accept `--branches` for (BB2) and `--shared` for (BB16). The second option gives the better degree and height bounds. Neither option uses the time required to enumerate all the vertices as an input. In shared mode the optional point checker treats the entire short program as the common prefix and chooses just one summand for each coordinate. It checks the sufficient bound of $h_0$ instructions by two ceiling logarithms and comparison with $Z-2$.

```console
cd research/hn-compass
python3 ../../scripts/hn_compass.py ../hn-radial/sphere3.json --branches --replay sphere3-branches.json
python3 ../../scripts/hn_compass.py ../hn-radial/sphere3.json --shared --replay sphere3-shared.json
python3 ../../scripts/hn_compass.py ../hn-radial/spatial4.json --branches --program three-levels.json --test-nodes 1000 --replay spatial4-branches.json
python3 ../../scripts/test_hn_branches.py -v
```

The [first](hn-compass/sphere3-branches.json) and [second](hn-compass/sphere3-shared.json) specifications use the same two marked tetrahedra to rule out six colours. They have $X=68728$ and $p=2^{41}$. The [third](hn-compass/spatial4-branches.json) includes an expanded nine-vertex example with 19 edges and a four-colour search. The [tests](../scripts/test_hn_branches.py) verify all three records and the elementary counting inequalities on finite samples. They check the exact drop and variance comparisons of (BB7)–(BB8) on a cyclic action with four different transition laws. The uniform character estimates and size bounds are paper arguments.
