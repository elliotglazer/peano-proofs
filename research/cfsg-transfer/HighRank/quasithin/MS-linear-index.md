# The full plane radical at linear distance four

Take Hyp46 and the notation and results through [MS-linear-plane](MS-linear-plane.md). Put $s=|T:Q|$. In particular $T/Q$ acts faithfully on $U$ in the vector radical of order $q^2$ fixing $P=[U,T]$ pointwise. We prove I466a and I466b:
$$
                        s=q^2,\qquad W'\not\le Z .                   \tag{148}
$$
Throughout, $Z=C_X(L)$, $X=U\times Z$ and $C=Z(W)$. The second assertion also gives $U\le W'$ since $W'\le X$ and $[U,L]=U$. We prove first that the two negations in (148) cannot occur together, then that the first would imply the second.

## 1. A strict index bound

Call an ordered pair $(a,\gamma)$ of $M$-vertices at distance two active if $W_a\not\le Q_\gamma$, equivalently $[W_a,X_\gamma]\ne1$. This is symmetric by (128). The nonzero image $\pi_\gamma(W_a)$ has order at least $q$, since some individual $X_\ell$ generating $W_a$ is critical to $\gamma$, and every critical projection has order $q$ by exclusion of type I. At every active pair each vertex has a critical opposite through the other.

Assume $s<q^2$. In a binary $M$-module on which $X_b$ at a critical opposite acts with fixed index strictly less than $q$, $L$ acts trivially. Indeed $\pi(X_b)$ is elementary of order $q$, so (132) applies. Each nontrivial factor costs at least $q$ in the fixed index. If none occurs, perfection gives triviality.

We claim
$$
                           [Q,L]\le W .                              \tag{149}
$$
Take $a,b$ critical through $\gamma$. Inside $Q_a$ the subgroup
$$
                      D=W_a(Q_a\cap Q_\gamma)
$$
has index at most $s/q<q$ by activity. It is centralized modulo $W_a$ by $X_b$, since $[Q_\gamma,X_b]\le X_\gamma\le W_a$ by (145). Take the successive layers of $Q_a/W_a$ obtained by removing the central involutions at each step. Each layer is an $M_a$-module, and the index of the image of $D$ intersected into it is at most $|Q_a:D|$. Explicitly for a layer $P'/P$ use $(P'\cap D)P/P$. Thus each layer is $L_a$-trivial. The group acting trivially on this series is a 2-group in its action on $Q_a/W_a$. For example any element of odd prime order in that action fixes the first central layer, then each coset on the next layer has odd-cycle action by a translation in the first layer, necessarily trivial. Iterating gives the same conclusion when the preceding fixed subgroup is merely a 2-group, since the element fixes that subgroup pointwise. Perfection proves (149).

At an active pair let
$$
                   H_a=\langle X_\gamma^{M_a}\rangle .
$$
This group is between $X_a$ and $W_a$, using $K\le X_\gamma$ and $X_a=\langle K^{M_a}\rangle$. Also $H_a\not\le Q_\gamma$. Otherwise take a critical opposite $b$ of $a$ through $\gamma$. Then $H_a\le T_{\gamma b}$ and $|\pi_b(H_a)|\le s$, while $|\pi_b(X_a)|=q$. Hence
$$
             |H_a:(H_a\cap Q_b)X_a|\le s/q<q .
$$
On the binary module $H_a/X_a$ the subgroup $X_b$ therefore has fixed index less than $q$. Our strict index observation gives $H_a\le B_a$. But $X_\gamma$ centralizes $J$ at $a$ towards $\gamma$. If it lies in $B_a$, then its conjugates under $L_a$ lie in $X_\gamma X_a$, so $X_\gamma$ centralizes every $L_a$-conjugate of $J$. This contradicts activity.

Now suppose also $W'\le Z$. With $H_\gamma$ defined by reversal,
$$
                [H_a\cap Q_\gamma,H_\gamma]\le Z_\gamma\le X_a.
                                                                    \tag{150}
$$
In fact an element $h\in H_a\cap Q_\gamma$ centralizes $X_a$. Each $L_\gamma$-conjugate of $h$ differs from $h$ by an element of $W_\gamma$ by (149). Thus $h$ centralizes modulo $W_\gamma'$ each corresponding conjugate of $X_a\le W_\gamma$, and these generate $H_\gamma$.

By (134) both $\pi_\gamma(H_a),\pi_a(H_\gamma)$ are elementary. Arrange $1<|\pi_\gamma(H_a)|\le|\pi_a(H_\gamma)|$ by reversal. By (150), (132) applies to $H_a/X_a$ with acting group $H_\gamma$. The commutator pairing on this module has values in $W_a'\le Z_a$. By [MS-linear-four §2](MS-linear-four.md) it vanishes on $[H_a,L_a]$. Since $H_a=X_\gamma[H_a,L_a]$, this would make $H_a$ abelian, contradicting $X_\gamma\le H_a$ and $H_a\not\le Q_\gamma$. Thus
$$
                          s<q^2\quad\Longrightarrow\quad W'\not\le Z .
                                                                    \tag{151}
$$

## 2. A compulsory subspace in every critical commutator

Keep $s<q^2$. For $q=2$ even a single nontrivial element of the plane radical has only a one-dimensional displacement, so the size of $P$ already rules out $s<4$. We may assume $q\ge4$.

For every incidence at $d$ with group $T$ let $A_d$ be the displacement line in a type II pair from $d$ starting through that incidence if one occurs, and put $A_d=P_d$ if none occurs. This is well defined. Two distinct type II displacement lines with the same fixed plane $P_d$ would give two full line groups in $T/Q_d$, whose product has order $q^2$. Thus $A_d$ is equivariant and is contained in every critical commutator along that incidence.

If $d,\ell$ are type III through $a$, we have
$$
                             A_d\le Z_a .                            \tag{152}
$$
Here $A_d$ uses $T_{da}$ and $[X_d,X_\ell]=P_d=P_\ell$. Suppose $A_d$ is not normal in $M_a$. Transport $a$ to $d$ fixing the intervening holomorph vertex, and let $d'$ be the image of $d$. Thus $A_{d'}$ is not normal in $M_d$. Also $X_{d'}X_d$ is not normal in $M_d$, by rotating the incidence towards $d'$ to that of the transported $\ell$ as in MS-linear-four §5. Both subgroups are normalized by the common edge group at $d$ towards $d'$. By the two-overgroup argument rotate $d'$ by $M_d$ so $X_\ell$ normalizes neither of these subgroups. The notation $A_{d'}$ now uses the rotated incidence towards $d$.

If $X_{d'}\le Q_a$, then $[X_{d'},X_\ell]\le P_\ell=[X_d,X_\ell]\le X_d$, contrary to the rotation. Therefore $d',a$ are critical through $d$. By definition $A_{d'}\le[X_{d'},X_a]\le X_a$, which centralizes $X_\ell$, again a contradiction. Thus $A_d$ is normal in $M_a$. It lies in $P_d\le K_{da}\le X_a$ and is too small to project onto $U_a$, proving (152).

## 3. Counting moved summands

At a fixed middle vertex $a$ use the alternating commutator pairing on $W_a/X_a$ modulo $Z_a$, with values in $U_a$. Remove its radical to obtain a binary module $D$ with pairing of zero radical. By (151) it is nonzero. For each generator $X_d$ having nonzero image in $D$, use the label
$$
                 Y_d=[X_d,W_a]Z_a/Z_a\ \le U_a .
$$
The labels are nonzero binary subspaces with proper $F$-span since $[X_d,W_a]\le P_d\le K_{da}$.

Generators with nonzero mutual pairing have equal labels. For a type III pair $d,\ell$ through $a$ both commutator subgroups $[X_d,W_a]$ and $[X_\ell,W_a]$ equal $P_d=P_\ell$. For a type II pair the single line $A_d=A_\ell$ is its commutator. If its projection is nonzero, neither endpoint participates in a type III pair through this $a$ by (152). Thus all of $[X_d,W_a]$ and $[X_\ell,W_a]$ are exactly this line. This proves the claim.

Consequently $D$ is the direct sum of the subspaces grouped by label, each of binary dimension at least two, by the zero-radical argument of [MS-linear-plane §2](MS-linear-plane.md). A transvection at $a$ moves at least $q^2$ labels by transpositions by passing to their spans over $F$. Therefore it has difference rank at least $q^2$ on $D$.

Choose a critical opposite $b$ at $a$, through $\gamma$. Any element of $X_b$ projecting nontrivially at $a$ induces such a transvection. But
$$
       |W_a:C_{W_a}(X_b)|\le |W_a:W_a\cap Q_\gamma|\,
                 |W_a\cap Q_\gamma:W_a\cap Q_\gamma\cap Q_b|
                        \le s^2<q^4 ,
$$
because $W_a\le T_{a\gamma}$ and $Q_\gamma\le T_{\gamma b}$. This bounds the rank of that element on $D$ strictly below $4k$. Since $q^2\ge4k$ for $q=2^k\ge4$, we have a contradiction. We have proved $s=q^2$.

## 4. Rotations in a common edge group

The full action has been proved. Fix the group $T$ at one holomorph vertex. Each incident $M$-vertex $a$ supplies
$$
                    K=P_a\oplus Z_a,\qquad |P_a|=q^2.
$$
We use additive notation on $K$. Any automorphism of $T$ transports the pair $(P_a,Z_a)$ to another such pair, using the holomorph. More precisely it transports $X_a,Q_a$ as well. It is only the data in $T$ that need such transport.

The stabilizer in $M_a$ of the subgroup $T$ induces on $P_a$ the full determinant-one two-dimensional group, fixing $Z_a$ pointwise. Indeed take block transformations with last entry one on $U_a/P_a$ and determinant one on $P_a$. These normalize the full plane radical. The preimage in $M_a/Q_a$ of that radical is the product of its central odd kernel with $T/Q_a$. This follows by orders and proves uniqueness of its Sylow 2-subgroup. Thus all lifts normalize $T$. In particular we may use

* a rotation carrying a specified line of $P_a$ to a distinct line, induced by an element of odd order acting trivially on $X_a/K$,
* a transvection having binary difference rank $k$ on $K$, chosen to move a prescribed binary subspace of $P_a$ that is nonzero and proper.

For the first operation use the order-three matrix cycling two basis vectors and their sum, with the first on the specified line. Kill the 2-part of a lift by a power that is one modulo three. For the second use that the elementary additions generate $\mathrm{SL}_2(F)$, transitive on the nonzero vectors. The lift need not be an involution. A normalizer element in $M_a$ need not fix the chosen holomorph vertex, so to transport other incident data while retaining this vertex we use the automorphism it induces on $T$.

Assume now $W'\le Z$ at every vertex. If $P_a,P_d$ at two of these incidences are distinct and have a common line $R$ over the field of $P_a$, then
$$
                   P_d=R\oplus D,\qquad D=P_d\cap Z_a,\quad |D|=q,
                  \quad D\text{ a line over the field of }P_d .      \tag{153}
$$
To prove this, first suppose $X_d\le C_a$. The rotation $g$ above takes each $x\in X_d$ to $x$ times an element of $X_a$, since $C_a\le B_a$ and $[W_a,Q_a]\le X_a$. The difference belongs to $K$. Indeed it is fixed modulo $K$ by $g$ and the sum of its successive translates over the odd order of $g$ is zero in $X_a$. Therefore $g$ preserves $P_d=[X_d,T]$ since $K$ centralizes $T$. This forces $P_d$ to contain two different lines of $P_a$, contrary to distinctness.

Thus $[X_d,W_a]\ne1$. This is a nonzero subspace in $P_d$, since $W_a\le T$ acts linearly at $d$. It lies in $W_a'\le Z_a$. As $R\le P_a$ is disjoint from $Z_a$, the orders now give (153).

## 5. Forcing every active displacement into the fixed factor

We claim that $P_d\le Z_a$ at every active pair $(a,d)$, taking the corresponding common edge group. Otherwise its projection onto $P_a$ along $Z_a$ is nonzero and proper, since $[X_d,W_a]\le Z_a$ contains a whole line $R$ of $P_d$. Take an automorphism $h$ induced by a transvection at $a$ moving this projection, as in §4. It fixes $R$ pointwise. Transport $d$ by $h$ to $c$. We have $P_c\ne P_d$ and $R\le P_c\cap P_d$. By (153) with $d$ in place of $a$,
$$
                   P_c=R\oplus D,\qquad D=P_c\cap Z_d,
$$
where $D$ is a line in the coordinates of $P_c$.

For any block transformation $g$ at $d$ moving $R$ to a different line, its induced automorphism carries $P_c$ to $gR\oplus D$ since $D\le Z_d$. This plane is different from $P_c$ by intersection with $P_d$. Applying (153) again with $c$ as first incidence and common line $D$ gives
$$
                          gR\le D+Z_c\le Z_d+Z_c .
$$
Use two such transformations giving distinct lines $gR$, possible even at $q=2$. Then $P_d\le Z_d+Z_c$. But $Z_c=h Z_d$ and $|[K,h]|=q$, so $|(Z_c+Z_d)/Z_d|\le q$, whereas $P_d$ maps to a subgroup of order $q^2$ in that quotient. This proves the claim.

For a nonactive pair $X_d\le C_a$. Thus $[X_d,Q_a]$ is normal in $M_a$. Indeed the conjugates of $X_d$ lie in $X_d X_a$ since $C_a\le B_a$ and $[W_a,Q_a]\le X_a$. Also $X_a$ centralizes $Q_a$. The commutator lies in $P_d\le K$, so cannot project onto $U_a$, and must be in $Z_a$. At active pairs the same inclusion follows from the preceding claim. Altogether
$$
                              [W_a,Q_a]\le Z_a .
$$

Finally take any active pair $(a,\gamma)$, ordering it so that $|\pi_\gamma(W_a)|\le|\pi_a(W_\gamma)|$. Then $[W_a\cap Q_\gamma,W_\gamma]\le Z_\gamma\le X_a$. The action of $W_\gamma$ on $W_a/B_a$ satisfies the middle hypothesis in (133), since the image at $a$ is nontrivial elementary by (134). This gives $W_a'=U_a$, contradicting $W_a'\le Z_a$. This finishes (148).

## 6. Audit record

The target [S46Stmt, I466a and I466b](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S46Stmt.lean) has blob 7d7da96458dd092d866fa5ef0a3895baa09c6045 at the pinned revision. The following are the more specific files used in reconstructing the arguments. In particular §§2–3 use the label method with an alternating pairing after passing modulo $Z$ and removing its radical. The simultaneous rotation in §2 proves the exact instance of the line normalizer assertion that is needed here. The two applications of (153) package the rotation calculation in I466b.

| File under CFSG/Quasithin/MS93 | Blob |
| --- | --- |
| S46I466a.lean | a9b09f6003419db88f0ffb096bd708fa9661d656 |
| S46R466.lean | cf3c0d6a829521b658425ba4a274847258340453 |
| S46I466aQIII.lean | 75d1bae124831e8a7fad7059d5535ded0c6ba1ac |
| S46I466aQTyp.lean | bf5f683e0468ff976d8fbff5fc5fb16747283aab |
| S46I466aQC2.lean | 7ee650a8027e90d5a973bc96fa5f16854af029da |
| S46I466aQC1.lean | f8fe44c48ea45e45a2949b98925c69dcdaf5db92 |
| S46I466aQMu.lean | c82ea74ba5116aaf83b9322af5176cf0c30a80c3 |
| S46I466aQPt.lean | 781c7614138bd5402859a102dca1a174b1b956c9 |
| S46I466b.lean | 412e4451b4af8d6f6a1b38301ba6d32161b75c7c |
| S46I466bP1.lean | 7678fdb57a68e9649619ea1f7f7357757d5764ae |

The principal input is MS-linear-plane.md SHA-256 3DD796800586D680286078B1FDEE7117B840999B0EDA0BEC05007555F26A6BDE with its recorded chain. Specific checks:

* The one-dimensional case at (152) and the case with no type II do not require separate existence assumptions. The whole $P_d$ works for $A_d$ when there is no type II. The strict assumption $s<q^2$ is needed to prevent two different type II lines at the same incidence.
* The equalities of labels use actual subgroups in $X_a/Z_a$. They require no scalar compatibility between two different vertex coordinates. At (153) the field of the shared line is specified each time. In particular the second application is justified by the field statement about $D$ in the first one.
* The order-three rotation only has to lift to odd order. The rank-$k$ assertion for the transvection is on $K$ and is independent of the order of its lift. Thus central odd kernels have been retained.
* The central series has at most $\log_2|Q|$ strict steps. Transport of incidences and all projections are finite subgroup, field or automorphism-table operations with the bounds in [MS-endpoint](MS-endpoint.md). The rank tests require no numerical program. The equality $B=C$ and the structure of $[Q,L]$ have yet to be proved.
