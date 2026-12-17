# Two stops as a defect estimate

17 December 2026. Working argument for the [companion](../maxwell-pa.tex), including the alternative and failure cases. The underlying pad, grades, order and orientation are PS §§9.1–9.3. This note uses $M,J$ for the **unnormalized** lower and higher outputs.

## Why a second inequality is needed

Rotating the label difference row $\big(e^t,-e^v\big)$ against two Maxwell copies gives the lower grade with scalar $\sigma=(e^{2t}+e^{2v})^{1/2}$. For a localized point,
$$
 D(g_t x,g_v x)=\ell(g_t x)-\ell(g_{\log \sigma}x)
              =mT(\log\sigma-t).
$$
The first equality requires a limit of length differences. The length on a register of radius $n$ has reading speed of order $\sqrt{mn}$. For a metric error tending to zero with no rate there is no reason for the implied length error to vanish. One cannot start the proof on an arbitrary completed point using this subtraction. Even convergence of the finite tests at each fixed radius does not permit interchanging the supremum over radii and the outer limit. For a scalar example the supremum over positive integers $n$ of $\min(1,n|s|)$ drops from one to zero at $s=0$.

The shorter argument in the [earlier optional patch](../../../isigma1-review/schanuel/amend/maxwell.tex) and [odd-zeta Appendix A](../../proof/clarifications.tex) localized while retaining mixing invariance. It gives the upper bound on the whole fixed locus. It suffices for the orbit estimates. To restore the unqualified identity, the key is to retain and test the other two outputs instead of discarding them. The technical ingredient is metric convergence to **both** members of each comparison before moving the stops back.

## A displacement estimate with a small error alphabet

On a finite capped group $V$, let $\pi$ be a permutation and $\Delta(v)=\pi(v)-v$. Put the register at an arbitrary capped state and add a copy $Z$ first cold. The controlled gates
$$
 U(v,z)=(v,z+\Delta(v)),\qquad
 C(w,z')=(w,w-\pi(w-z'))
$$
fix this product. The second is a permutation at each $w$. When $Z$ is made hot, each gate costs at most $2T\sqrt{H(\Delta)}$ by (X.1) on the pair of heating rays from the same product. The two label values of $Z$ determine one another given the change. For $C$ the change is $-\Delta(w-z')$, with $w-z'$ uniform. Now $L(v,z)=(v+z,z)$ fixes the hot product. In $LU$ the coordinates are $(v+z',z')$ and their difference is $v$. Therefore $CLU=L(\pi\times1)$. The triangle inequality and isometry give
$$
                    d(\pi a,a)\le4T\sqrt{H(\Delta)} .
$$
This proof uses the entropy of the additive error, avoiding any price per bit of the original word. In $C$ it matters that the argument is $w-z'$. If one instead subtracts $\Delta(w)$, take $\pi(v)=-v$ on $\mathbb Z/4$ and $v=z=1$. The final second coordinate is $3$ when it should be $1$.

## Ordered gates and cap bookkeeping

On $[-n,n)$ with $n>4i$ use the group $\mathbb Z/2^{2n}$ after rescaling each coordinate. To compare the ordered inputs $g_h y,x$ with $h=3i\log2$, write their labels $Y,X$ and put $A=2^{n+i}$ and $B=2^{n+2i}$. Write $X=AP+R$, $0\le R<A$. The exact shear $S$ sends $Y$ to $Y-X$. For a less expensive implementation $U$ first subtract $R$ on $Y\bmod B$ with no borrow across the cut. Then subtract $AP$ on the full register. The gates overlap. For $n=5,i=1,X=65,Y=0$ the indicated order gives $63$ while the opposite gives $959$. The full subtraction gives $959$. Thus it would be incorrect to commute them.

The triangle inequality for the displacement of a composite uses the two individual displacements **at the original product**, without any assertion of commutation. Estimate them using two different approximants.

1. For the low gate keep the genuine capped $X$ and replace $g_hy$ by the ambient shift of its core on $[-i,i)$ with product tails. It now has cold low digits through the cut at $2i$. The gate is a permutation of the cold factor controlled by the genuinely capped input.
2. For the high gate keep the genuinely capped $Y$ and replace $x$ by its core with tails. Then the digits from $i$ up controlling the full translation are hot.

In each line the displacement is at most twice the replacement error. The shifted core has its finite support inside the chosen band. The cost follows by the ambient shift isometry and contraction of the outer restriction. This argument does not need the two extended cores to remain capped, or successive restrictions to agree in general.

Apply the displacement estimate to the **actual capped product** and $S^{-1}U$. Its change in each $Y$ is $B\,\mathbf1_{Y\bmod B<R}$. Conditional on $R$ the exceptional probability is $R/B$, so averaging gives $(A-1)/(2B)\le2^{-i}$ and the vector entropy is at most $mH_2(2^{-i})$. The [exact controls](../checks/control.txt) include all $2^{20}$ pairs at $n=5,i=1$, with probability $63/256$. The finite computations illustrate the identities. The uniform bound for every radius follows from the two divisions above.

The product in $(Y-X,X)$ coordinates is graded by the coordinate split, which is contractive and fixes a split product. First let $n$ tend to infinity at fixed $i$. The distance of the comparator outputs to the ordered inputs is bounded by
$$
     E_i=2d(y,\rho_i y)+2d(x,\rho_i x)+4T\sqrt{mH_2(2^{-i})}.
$$
The expression tends to zero. The error is symmetric in $x,y$. Interchanging them and undoing the common shift gives the same estimate for $(x,g_{-h}y)$.

## Recovering the exact value

Take $x$ arbitrary Maxwell and $b$ a localized Maxwell marker product, matching the real or complex format. Define
$$
 (d_i^+,a_i)=(M,J)(g_h b,x),\qquad
 (c_i,d_i^-)=(M,J)(a_i,g_{-h}b).
$$
The first pair gives $d(a_i,x)\le E_i$ and $d(g_{-h}d_i^+,b)\le E_i$. For the second pair compare first at $(x,g_{-h}b)$ and use contraction, giving
$$
        d(c_i,x),\ d(g_h d_i^-,b)\le2E_i.
$$
The higher output inherits a high tail from the first stop. The lower output then inherits a low tail from the second and high tails from both inputs. Thus $c_i$ is localized. The common mixing of copies intertwines the full linear grades. The output $c_i$ is therefore Maxwell. Neither $d_i^+$ nor $d_i^-$ needs to have a length.

Write $\Phi(z)=D(g_t z,g_v z)$ and $C=mT(\log\sigma-t)$. Lower semicontinuity gives $\Phi(x)\le C$ from $c_i$. Apply the summed defect inequality twice. Each $g_t$ and $g_v$ commutes with the common linear grades, and the common dyadic shifts merely relabel the tests. Thus
$$
 C+\Phi(g_{-h}d_i^+)+\Phi(g_h d_i^-)\le\Phi(x)+2C .
$$
A **single fixed** finite test at $b$ has value above $C-\epsilon$. On the two shifted discards its value is above $C-2\epsilon$ for sufficiently large $i$. Hence $\Phi(x)\ge C-4\epsilon$. There is no subtraction of two infinite suprema and no appeal to continuity of $\Phi$.

## Internal finite size

The finite gate formulas are on arrays of the indicated internal dimensions. Conditional entropy identities are finite sums, including the bound for a vector by the sum over coordinates. At each model integer $m$, however large, $m H_2(2^{-i})$ tends to zero in the model. One may use $H_2(q)\le3\sqrt q$ for $0\le q\le1/2$, then choose $i$ by an integer inequality depending on $m$ and the request. For $x$ in the completion the convergence of $\rho_i x$ follows by a single localized approximation and contraction. Given an error, first approximate $x$ within one quarter that error, then take $i$ for the chosen approximant by its exponential majorant. This supplies the other two terms in $E_i$ with no uniform rate on the entire fixed set.

For an arbitrary integer shift one may reindex the digit bands directly. To derive the identity for the matrix action from the one-position realization, induct on the equality tested on every element of the countable dense list to every rational tolerance. The one-step identity extends by continuity before this induction. The successor step uses an already defined action table. The finite products of the marker at varying rank are computed by the same table rule, with any padding copies canceled. Reading the fixed test at $b$ in the reverse inequality is an existential number choice at each tolerance. No varying sequence of oracle definitions is required. No accuracy at one of these limits is used as a lower bound on the large grid scale.
