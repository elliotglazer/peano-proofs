# Two character images and one agreement

**Scope.** This sharpens the [three-character argument](../alternative-proof/three-characters.md), §§2–3. It uses that note's local construction, mixed-class calculation and Dade hypotheses. It imposes no condition on the hypothetical image of the conjugate of the low-degree character. The conclusion gives both the identity needed against a nonfree partner and the identities used in the [free-partner estimate](../alternative-proof/three-characters.md#4-evaluation-off-the-packets).

## Data before coherence

Use the notation of the three-character argument. Thus $K=M'$, $e=|W_1|\ge3$ is odd, $f=|W_2|\ge3$, $\rho=\operatorname{Ind}_K^M1$, and $\zeta$ is induced from a nonprincipal linear character of $K$. Fix a nonprincipal index $j$ on $W_2$. The signed character $\mu_j$ induced from the invariant restriction has signed degree $eD$ with $D=1+ek$, $k$ nonzero and even. In particular $|D|\ge2e-1$. The array $\eta_{il}$ consists of orthonormal signed irreducibles of the odd-order group $G$, $\eta_{00}=1$, and conjugation permutes the array by dual indices. Write $C_l=\sum_i\eta_{il}$. Brackets are integral inner products of virtual characters. A unit means a signed irreducible, equivalently an integral vector of squared norm one.

Set
\[
 H=\tau(\zeta-\rho),\qquad
 Y=\tau(\mu_j-D\rho),\qquad
 L=\tau(\mu_j-D\zeta)=Y-DH .
\]
All three inputs have degree zero and vanish outside $K^\#$. These are Dade values defined before any coherent map is postulated. They are virtual, supported on the packets $\Delta$ of $K^\#$, away from the mixed classes. The following are the precise contributions from the prior construction.

1. The three local characters $\rho,\zeta,\mu_j$ are pairwise orthogonal of squared norms $e,1,e$. Furthermore $\zeta$ and $\bar\zeta$ are distinct irreducibles. By Dade isometry, conjugation and preservation of means,
   \[
    \|H\|^2=e+1,\quad [H,1]=-1,\quad [Y,1]=-D,\quad
    [H,Y]=eD,\quad \|H-\bar H\|^2=2,\quad \|L\|^2=e+D^2 .
   \]
2. For $T=H$ or $\bar H$, put $t_{il}=[T,\eta_{il}]$. The mixed four-term identity pairs to zero against $T$, giving
   \[
      t_{il}=t_{i0}+t_{0l}-t_{00}.
   \]
3. The [integral correction in §2](../alternative-proof/three-characters.md#2-the-local-signed-character-and-one-congruence) gives
   \[
         Z=(Y-C_j+C_0)/e\in\mathbb Z\operatorname{Irr}G,
          \qquad Z=\bar Z,\qquad Y-\bar Y=C_j-C_{\bar j}.
   \]
   In particular $[Z,1]=-k$. The reality assertion uses only the Dade image of the conjugate local function, the congruence and the squared norm $2e$ of its difference from $Y$. There is no use of coherence in it.

## Proposition

Suppose integral virtual characters $u,v$ satisfy
\[
       \|u\|^2=1,\qquad \|v\|^2=e,\qquad v-Du=L. \tag{1}
\]
Then
\[
             H=u-C_0,\qquad v=C_j,\qquad Y=C_j-D C_0. \tag{2}
\]
In particular $u$ is a unit outside the array. Full coherence gives (1) by setting $u=\nu\zeta$, $v=\nu\mu_j$. The signed input $\mu_j$ lies in the integral span, and $\mu_j-D\zeta$ has degree zero. The principal induction $\rho$ is never supplied to $\nu$.

**Proof.** The norm of $L$ forces $[u,v]=0$. The integral anti-invariant vector $H-\bar H$ has squared norm two, so its two nonzero coordinates are an opposite pair $w,-\bar w$ for a signed unit $w$. Neither lies in the array. Indeed its array of coefficients has zero at $(0,0)$ and satisfies the four-term relation above. A nonconstant first row forces a nonzero entry in each row, and a nonconstant first column forces a nonzero entry in each column. Either would cost at least three.

Take the coefficient at $w$ in (1) minus its conjugate. Since $Y-\bar Y$ lies in the array,
\[
             D\big([u-\bar u,w]-1\big)=[v-\bar v,w].
\]
The right side has absolute value at most $2\sqrt e<|D|$. The comparison is the integer inequality $4e<(2e-1)^2$, valid for $e\ge3$. Hence $[u-\bar u,w]=1$, so $u=w$ or $u=-\bar w$. In either case $u-\bar u=H-\bar H$. **This is the step replacing the third image.**

Put $X=u-H$. Then $X$ is real, $[X,1]=1$ and $v=Y+DX$. For $t=[X,u]$ we have
\[
       1+2t^2\le\|X\|^2=e+2t,\qquad e[Z,u]=-Dt.
\]
The first inequality counts the principal and the two distinct dual coordinates of $u$. The equality for the norm expands $H=u-X$. The last identity pairs $v$ with $u$ and uses the absence of $u$ in the array. Thus $e\mid t$, forcing $t=0$ since $2e(e-1)>e-1$. In particular $[Z,u]=0$ and $\|X\|^2=e$.

Let $a=[H,\eta_{0j}]$. The four-term relation gives $[H,C_j-C_0]=e(a+1)$, so
\[
               [X,Z]=-[H,Z]=a-ek.
\]
For two real virtual characters only the principal coordinate contributes to the parity of their inner product. Indeed the other coordinates pair under conjugation, since an odd-order group has no other self-dual irreducible. Hence $a-ek\equiv-k\bmod 2$ and $a$ is even. In particular $a+1\ne0$.

For each row the two coefficients of $X$ at columns $0,j$ differ by $a+1$ up to sign. They therefore cost at least one in squared norm. The $e$ rows exhaust the budget. All entries outside these two columns vanish. In the first row the coefficient at column zero is $1$. The four-term relation for $X$ on the array holds because $u$ is absent there. Thus every row has shape $(b,b-1,\ldots,b-1)$. With $f\ge3$, cost one forces $b=1$. This proves $X=C_0$. Now $v=Y+DC_0\equiv C_j\bmod e$, and $\|v\|^2=e$. The $e$ prescribed signed coordinates already cost at least $e$, with unique minimizing representatives because $e>2$. This proves (2).

## The opposite support

Suppose a function $B$ supported away from $\Delta$ satisfies $[C_j,B]=[C_0,B]=s\ne0$. Then $0=[Y,B]=(1-D)s$, impossible. For example the [type II crossed-column output](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean) supplies $B=\varepsilon\sum_l\eta_{i_0l}-\lambda$, with $\varepsilon=\pm1$ and $\lambda$ orthogonal to the array, giving $s=\varepsilon$. The same array must be used on the two sides, after transposing indices. The [support disjointness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeThreeFiveTypeIISupportDisjoint.lean) remains necessary. This conclusion needs no hypothesis on the degree, reality, irreducibility or integrality of $B$.

**Independent short check using the Axiom row.** If only the [source row](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIVCoherentCrossedRowData.lean) is available, take its supported function $F=\delta C_j-d r$ with $d>1$, $\delta=\pm1$ and $r$ virtual. The type II output above is virtual and $[C_j,B]=\varepsilon$. Then $0=[F,B]=\delta\varepsilon-d[r,B]$ contradicts divisibility by $d$. That proof needs no control of $[r,\lambda]$, no comparison of anti-invariant supports and no conclusion about $C_0$.

**Arithmetic scope.** After the three listed inputs the proof uses integer coordinates, at most $|G|$ positions, and sums over rows and columns of finite arrays. The positions of the two units are obtained by bounded search. All norm estimates are comparisons of integers, including the comparison eliminating the third image. This step contains no induction over maps or over a lattice. The existence of the local characters, integral Dade correction, array, separated packets and type II test function are distinct mathematical obligations.
