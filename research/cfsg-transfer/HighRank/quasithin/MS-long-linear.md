# Excluding the extra linear modules beyond distance two

Assume PUHyp, $D_0\simeq\mathrm{PSL}_3(q)$ and $d>2$. We prove
$$
                  X=Z\oplus U,\qquad U\text{ a single natural
                        column for }L .                             \tag{330}
$$
This is the linear assertion in S38. The action map may be composed with inverse transpose as in [MS-offenders-linear](MS-offenders-linear.md). PUMin enters later, to transfer the linear projection from $L$ to $M$.

## 1. The projected group at every critical pair

Take a critical pair $a,b$ and put $E_i=\pi_i X_j$ at either endpoint $i$ with opposite $j$. By (326) and (312) these satisfy
$$
                 d_{X_i}(E_i)=\log_2|E_j|.
$$
We check the three hypotheses of [MS-unique-offender](MS-unique-offender.md) for each alternative other than (330).

If $U$ is the sum of two columns, the argument for the groups $\pi_i U_j$ in (324) applies at these endpoints. Indeed it used only (312), the semilinear action and absence of graph components. Thus $\pi_i U_j$ is the entire group of additions fixing a plane, of order $q^2$. It is self-centralizing in the indicated 2-group. A linear map commuting with all $v\otimes\lambda$ for $v\in\ker\lambda$ acts on the plane $\ker\lambda$ and on its quotient by the same scalar, as follows by evaluating on one column outside the plane. A 2-element has scalar one. A field action centralizing the group is impossible since conjugation on the parameter maps would fix a full $F$-space pointwise while acting semilinearly with a nonidentity field part. Equivalently use the field action on scalar multiples of any fixed nonzero map. Hence $E_i=\pi_i U_j$ as the former is abelian. This argument is in the action on the columns, which is faithful on $T_i/Q_i$ by (310).

There is only one such elementary group in a given $T_i/Q_i$. Its inner part can be placed in a single upper unitriangular Sylow group, in which the two elementary groups of order $q^2$ have opposite types by (314). The displacement $[X_i,E_i]$ is the sum of the two copies of the plane since $Z_i$ is fixed by the inner action. In particular it is not normal in $M_i$.

In the remaining alternatives $q=2$ and a transvection costs two dimensions on $X$ by (319) and its proof. Both $E_i$ therefore have order four, using the displayed equality and the elementary rank bound of two. In the binary extension **onto** a natural column, (321) forces the entire elementary group with a common direction. The displacement on $U$ of every transvection is its fixed plane projecting onto that direction. These planes coincide because each is the full preimage of that direction in $U$. The displacement of the group is therefore this plane, which is not $L$-invariant.

In the binary extension **from** a natural submodule, $X$ has $U Z$ of index two and no vector outside $U Z$ is fixed by an involution of $E_i$. Thus its fixed codimension on $U$ is one, forcing the elementary group of order four fixing a plane. The displacement of any nonidentity element on $X$ is that plane in $U$ by the involution calculation in §1 of MS-two-linear, again not $L$-invariant. In both binary cases the specific group is unique in the given upper unitriangular Sylow group, and self-centralizing by the calculation for the plane group or its inverse transpose. This verifies all three hypotheses.

## 2. The cost of the alternating quotient

Let $B$ be the quotient obtained from (327). The $M$-action preserves the nonsingular pairing, so its simple factors, with multiplicities, are stable under taking duals. Take a composition series over a splitting field, on which $Q$ acts trivially on each factor. Restrict these factors further to $D=LQ/Q=\mathrm{SL}_3(q)$. The total multiset of the resulting factors remains self-dual and stable under the binary field automorphism by uniqueness of composition factors. It is not all trivial: otherwise the perfect $L$ would act trivially by triangularization, contrary to (329) and the construction of $B$.

In every case $E=E_{a\rho}$ is an inner elementary subgroup of order $q^2$ of one of the two maximal types. Applying (327) to any critical pair through $\rho$ and passing along the indicated series gives
$$
           \sum_{\text{absolute }D\text{-factors }J}
                          d_J(E)\ \le\ 2k,                         \tag{331}
$$
where dimensions are now over the splitting field. In detail $X_b$ acts through $E$ on each simple $M$-factor, so the subsequent $D$-series there is $X_b$-stable. Fixed codimensions add as lower bounds, and field extension preserves the rank computed by the joint fixed equations.

The same cost for one transvection already restricts the factors to the lists in MS-offenders-linear §1 by [MS-linear-factors §4](MS-linear-factors.md). The repeated word is not self-dual even up to field powers, since all its nonzero digits have the same orientation and dualizing reverses them. It would need a second orbit, already costing $4k$. The only remaining possibility is one natural and one dual orbit. But $E$ fixes a plane on one of the columns and a line on the other, giving the sum $3k$ in (331). This contradiction proves (330).

## 3. Application and audit

With PUMin, [MS-linear](MS-linear.md) gives IsSL3Full in the same column coordinates. The two remaining distances are handled by [MS-linear-finish](MS-linear-finish.md) and, for $d>4$, [MS-linear-eight](MS-linear-eight.md) followed by [MS-eight-fixed](MS-eight-fixed.md) or [MS-eight-scalars](MS-eight-scalars.md). These give respectively Case11 or Case13 for the selected triple. At $d=2$ the direct result is [MS-two-linear](MS-two-linear.md). This completes the linear row at a minimal triple. When the triple was obtained by shrinking $T$, the additional assertion about returning to the original triple is separate.

The comparison is with the [pinned MS93 source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93).

| File | Git blob |
| --- | --- |
| S38Main | 8ff441a92f0b57d0fc63eafa524f548bdba6dafe |
| S38OffDbl | f310e69060bfa9dc43aadd1520c6c7e9b99cee66 |
| S38OffV | ddd4a5e4013709aab8298451e4904d6723dd3eb1 |
| S38EMain | 7427e1bc22fb9872c802840643e2e0e4984e4932 |

* A graph automorphism is already excluded in (316) before the pair calculation. Semilinear centralization is checked separately. The projection of a single offender sufficed for (316), whereas (326) supplies the equality at **every** critical pair for (331).
* The self-dual quotient in §2 need not be simple. We have used only the multiplicity pairing of its simple factors. For $q=2$ the natural binary three-space is still distinct from its dual by the absence of an invariant bilinear form.
* The bounds in §2 are on dimensions, with $k$ the field exponent. Distinguishing a cost of $3k$ from $2k$ works without changing scales upon field extension. The finite module construction uses no character sums beyond the prior classification of absolute columns.

Local SHA-256 inputs follow.

```
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
MS-offenders-linear.md 336A429B446F11AEF555C10ADF7211F9475B8F28B524701846C0E1D22BE499DE
MS-two-linear.md 9C58D55D2627E183392A172CABE77DDB23A21E7E6BCC374D5B0A5FC575C083A9
MS-unique-offender.md B29B806084261967C97DB300FE6C2F26929215C1F272F759701D85FC935CB190
MS-linear-factors.md 35170DAAE6771481301B575B08387D14586F614B95386E55DE0EA9175E111066
```
