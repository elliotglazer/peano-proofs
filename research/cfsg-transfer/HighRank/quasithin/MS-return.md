# Returning to the original triple

The data for a triple $(M,T,L)$ are as in [MS-offenders](MS-offenders.md), with PUHyp. In particular $Q=O_2(M)$, $V=[Q,L]$, $X=\Omega_1 Z(Q)$, $Z_0=\langle(\Omega_1 Z(T))^M\rangle$, $U=[Z_0,L]$, $Z=C_X(L)$ and $D_0$ is the simple quotient of $L/O_2(L)$. We first give two general tests and then complete the projective linear row including nonminimal triples.

## 1. Why the original distance matters

For every such triple,
$$
                      d>2\quad\Longrightarrow\quad V\not\le X.    \tag{332}
$$
Indeed take a critical path $a,c,\ldots,b$ using steps of two edges. The end groups $X_a,X_b$ do not commute and $X_i\le Q_j$ for shorter distances by (326). The subgroup $X_a X_c$ lies in $Q_c$. If $V\le X$, then $L_c$ fixes $Q_c/X_c$, so $X_a X_c$ is normalized by $L_c$. It is also normalized by the incidence subgroup $T$ between $a$ and $c$, hence by $M_c=L_c T$. Move that incidence to the next one on the path by $M_c$. The transported $a$ is now at distance at most $d-2$ edges from $b$, so both its $X$ and $X_c$ belong to $Q_b$. Normalization would give $X_a\le Q_b$, impossible. This argument needs none of the three additional hypotheses in MS-unique-offender.

Suppose another triple with the same $L$ has the same $V$, elementary abelian, with
$$
                    V/C_V(L)\ \text{a nontrivial simple
                         binary }L\text{-module}.                 \tag{333}
$$
Then the original distance is two. In fact $1\ne U=[U,L]\le V$ by (310) and the preceding kernel argument there. Its image in (333) is nonzero, hence full. Now $V=U C_V(L)$ forces $V=[V,L]=U$ by perfection. This contradicts (332) at a longer distance. This test does not regard $X$ or $U$ as unchanged between triples.

## 2. Two further transfers

By [MS-endpoint §1](MS-endpoint.md) there exists a least triple $(M_1,T_1,L)$ with $T_1\le T$ satisfying PUHyp and PUMin. It has the same $V=[O_2(L),L]$. Its $D_0$ is unchanged. In fact $O_2(L)=L\cap Q=L\cap O_2(M_1)$ by normality.

If an assertion QjInfo for $T_1,L,W,q$ holds with a subgroup $W$ intrinsic to $V$, then the same assertion holds for $T,L,W,q$. For a Sylow 2-subgroup of $L$ normalized by $T$ is normalized by $T_1$. The same maximal parabolic and radical witnessing QjInfo work, since the subgroup required in $T_1$ also lies in $T$. In particular both Case11 and Case13 pass unchanged. Their displayed alternatives in MS93ConclAS have the separate condition $X\le ZU$, which must be checked in the **original** triple.

At distance two for the smaller triple, tests (332)–(333) suffice as soon as every branch there gives either (333) with $V$ elementary or the two-column conclusion MS93Case5. This is the form of S7Two needed in this argument. When the original distance is two itself, one should use the direct calculation at the original triple, avoiding any need to lift the additional conditions in Case3 or Case8 from a smaller $T_1$.

## 3. The complete projective linear row

Assume $D_0\simeq\mathrm{PSL}_3(2^k)$. At $d=2$ the answer is [MS-two-linear](MS-two-linear.md). At $d>2$ we know $X=Z\oplus U$ for the **original** group by (330). Choose the least triple as above.

* If its distance is two, MS-two-linear gives Case4, Case8 or Case5. Cases 4 and 8 have (333), using in Case8 the given quotient by its fixed group and the transitivity of the full linear group on nonzero columns. Both are impossible by §1. Thus Case5 holds for $V,L$, supplying the remaining conjunct in the original case.
* If its distance is greater than two, apply (330) to that triple too. [MS-linear](MS-linear.md) gives IsSL3Full at this triple, using its PUMin. When its distance is four use [MS-linear-finish](MS-linear-finish.md) for Case11. At larger distance use [MS-linear-eight](MS-linear-eight.md) for the exact distance eight, followed by [MS-eight-scalars](MS-eight-scalars.md) or [MS-eight-fixed](MS-eight-fixed.md) for Case13. Section 2 transfers both conclusions.

This proves the full disjunction MS93ConclAS for the linear simple quotient at arbitrary PUHyp, subject to the earlier paper arguments. It does not supply the other simple quotients by analogy. In particular the analogue of (333) in other rows must itself be proved as part of their distance-two calculations.

## 4. Audit

The definitions and auxiliary reductions were checked in the [pinned MS93 directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93).

| File | Git blob |
| --- | --- |
| RedMain | 4041f652c19c31fc4bc9303ec137262be536196d |
| SkAssembly | ff457e78fd3d813a031c5d62119b1e0ee76fe2db |
| SkItems | e2fdf22d5ffb1f9fb657e3a9d59d9db485063ae9 |
| SkConcl | e6693ca16d6f6ae6b06664de2b0bf87f637b2b0e |
| Burnside/C134BigProof | 60ee54708dfa0b41dee0dc33769ae9118788b206 |

* The distance argument uses $X_a\le Q_c$ for a shorter path. This is a statement about the full central elementary subgroup of the core, justified at (326) without a module list.
* The equality $[V,L]=V$ follows from the three-subgroups argument because $V=[Q,L]$, $L$ is perfect and $Q,L$ are normal. This is applied to the original action on $V$. A proposed change from $U$ to a smaller triple's $U_1$ without proving equality could invalidate the argument.
* Formula (333) deals with an irreducible quotient by fixed vectors, including a nonsplit extension. It need not force an invariant complement. Only the surjectivity of the original $U$ and the commutator calculation are used.
* The least-subgroup step is the bounded search of MS-endpoint. All remaining tests are finite subgroup operations at the two selected triples. The longer-distance proof at no point assumes that the map from $M$ to $\mathrm{SL}_3(q)$ exists already at the original triple.

Local inputs by SHA-256 follow.

```
MS-endpoint.md 967EB6B51BFCD1B603812625377B9EB063E2A5DC1EB380557F6E25090C458477
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
MS-unique-offender.md B29B806084261967C97DB300FE6C2F26929215C1F272F759701D85FC935CB190
MS-long-linear.md B404F322D94789D9D2EC01E433A20244889916E9E2623593234B703C3C45601C
MS-two-linear.md 9C58D55D2627E183392A172CABE77DDB23A21E7E6BCC374D5B0A5FC575C083A9
MS-linear.md 797A1C2EA102A46871EDCA4442623E1BA059E87E535D5338CB43E4BEBAA82A6A
MS-linear-finish.md 1501D8C23317A97E7A40A48AD49783E62B030EE4CE71144A64AD50149E8F15A0
MS-linear-eight.md 2BEBFAD185CBBE6F30FEDFA296926A033752B8A975074719029F7630B866491C
MS-eight-scalars.md 98A9C776B26EFC28A8BE4D3D989F681EEDB6F13780AC5422B4DF929BE0A416B2
MS-eight-fixed.md FD5CC0CE42836D4EE9E5EACD627378C1306A82C3F20CFCEEF6B7A0618BB02FBC
```
