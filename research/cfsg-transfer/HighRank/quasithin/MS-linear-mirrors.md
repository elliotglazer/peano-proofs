# Rotations of a straight path and the remaining simple factor

Continue [MS-linear-straight](MS-linear-straight.md) with $n=d/2\ge3$. Label a path of $M$-vertices by consecutive integers and let superscripts $-$ and $+$ refer to the incidences towards the previous and next vertex. We suppress the vertex symbol in subscripts. Thus $P_i^\pm=[X_i,T_i^\pm]$, and $D_i=C_{Q_i}(L_i)$. A mirror at an interior vertex $i$ of a straight path is an element of $L_i$ taking $i+1$ to $i-1$. We can always choose it in $L_i$ since $M_i=L_iQ_i$ and $Q_i$ fixes all neighbors. Its inverse gives the reverse transport. In particular
$$
                    S\le P_{i+1}^-\cap D_i
                         \quad\Longrightarrow\quad S\le P_{i-1}^+ .
                                                                    \tag{243}
$$
Indeed the mirror fixes $S$ pointwise and transports the incidence as well as the vertex. If $S=P_{i+1}^-$ the conclusion is equality.

## 1. The length and a second use of (235)

For each critical path $0,\ldots,n$ its nonzero group $R=[X_0,X_n]$ lies in $D_1\cap D_{n-1}$ by applying (235) from each end. At $n=3$ choose a straight critical path by (232). The mirror at $1$ takes $D_2$ to $D_0$ and fixes $R$, contradicting $R\le U_0$ and $U_0\cap D_0=1$. This proves
$$
                              n\ge4 .                              \tag{244}
$$

For vertices $u,x$ at distance $n-1$ steps with $v$ next after $u$ towards $x$, we have the refinement
$$
                   [X_u,W_x]\le D_v\cap D_x .                       \tag{245}
$$
Only the first containment is new. In a generator $X_t$ of $W_x$ a nontrivial commutator with $X_u$ implies that $u,t$ are critical through $v$. Each such commutator lies in $D_v$ by the preceding observation. The group $W_x\le Q_v$ normalizes $D_v$, giving the inclusion for all products. We can also calculate $[X_u,W_x]$ as an $F$-subspace of $U_u$ since $W_x$ is in the incidence group at $u$ towards $x$.

## 2. Rotation with prescribed displacement

For any straight critical path $0,\ldots,n$ and any image $B$ of $P_0^+$ under $M_0$ which $X_n$ does not normalize, there exists $g\in M_0$ such that
$$
                   gP_0^+g^{-1}=B,\qquad X_{g1}\not\le Q_{n-1}.   \tag{246}
$$
Here $g1$ denotes the image vertex. This is the statement Concl444. At this point $P_0^+$ could still be a line. It is nonzero since $R\le P_0^+$, and proper by triangularity.

Suppose (246) fails. Put
$$
             B_0=\langle X_0,\ X_{g1}:gP_0^+g^{-1}=B\rangle .
$$
Then $B_0\le W_0\cap Q_{n-1}$. The preimage of the stabilizer of $B$ normalizes $B_0$. If $[B_0,X_n]\le X_0$, then $X_n$ also normalizes $B_0$. Together they generate $M_0$ by double transitivity on the subspaces of the given dimension. As $X_n$ would centralize $B_0/X_0$, normal closure would imply $[B_0,L_0]\le X_0$. This contradicts (233) since $B_0$ would contain every $M_0$-conjugate of $X_1$. Thus
$$
         R<[B_0,X_n]=P_n^-,\quad |P_n^-|=q^2,\quad
                          P_n^-\le W_0\cap D_{n-1}.                 \tag{247}
$$
The equality follows from $B_0\le Q_{n-1}\le T_n^-$ and the dimensions over $F$ at $n$. The last inclusion follows from normality of $W_0$ under $X_n$ and (236) with $u=n,a=n-1,c=0$.

Write $P=P_n^-$. Along the path one has $P_j^-\le D_{j-1}$ for $2\le j\le n$ of the same parity as $n$. In fact the inclusion at $j+2$ transports to $P_j^+\le D_{j+1}$ by the mirror at $j+1$, then to $P_j^-\le D_{j-1}$ by the mirror at $j$. Consequently $P_j^-=P_{j-2}^+$ by (243) at $j-1$.

We claim $P_j^-=P$ for all the indicated $j$. Use downward induction with the initial equality at $n$. At a new index $j$ we have $P_j^+=P_{j+2}^-=P$. Shift the original path backwards $n-j$ times by (197) to obtain a critical pair $z,j$ with $z$ lying $n-j$ steps behind $0$. Then $X_z$ fixes both planes at $j$ pointwise. Indeed $P_j^-=P_{j-2}^+\le X_{j-2}$ and the distance to $j-2$ is $n-2$. Also $P_j^+=P\le W_0\le Q_z$ since $j\ge2$. The image of $X_z$ on $U_j$ is nonidentity, so these planes coincide, proving the induction.

At even $n$ this gives $P=P_0^+\le X_0$, contrary to (247). At odd $n$ it gives $P=P_1^+$. By (197) the group $W_n$ projects nontrivially at $1$ and lies in $T_1^+$. Hence
$$
             1\ne [X_1,W_n]\le P_1^+\cap D_n=P\cap D_n=1 ,
$$
where we used (235) and $P\le U_n$. This proves (246).

## 3. Five more steps

Take a straight critical path from (232). Extend it to a path with indices $0,\ldots,n+5$, straight throughout, such that for $0\le i\le5$ the pairs $i,n+i$ are critical, and for $0\le i<5$
$$
                       X_i\text{ moves }P_{n+i}^+ .                \tag{248}
$$
For the extension at $n+i$ choose a subspace $B$ of the dimension of $P_{n+i}^-$ which is moved by $X_i$. It exists since the image of $X_i$ is a nontrivial 2-group, and the kernel on the lines or planes is scalar of odd order. Apply (246) to the reversed last critical window. The conjugate of the preceding neighbor given by that assertion is the new vertex. The shifted window is critical and therefore geodesic. This gives each extension and preserves straightness.

We will use $R_i=[X_i,X_{n+i}]$. For $i=2,3$ put
$$
             C_i=[X_{n+i},W_{i+1}]\le P_{n+i}^-\cap D_{n+i-1}
                                         \cap D_{i+1}
$$
by (245). We claim
$$
              R_i=C_i,\qquad |C_i|=q,\qquad |P_{n+i}^-|=q^2 .
                                                                    \tag{249}
$$
Indeed $R_i\le C_i$ is nonzero. If $C_i=P_{n+i}^-$, (243) gives $C_i=P_{n+i-2}^+$. This group would centralize $X_{i-2}$, contradicting (248). For $n\ge5$ use $C_i\le W_{i+1}$, since $X_{n+i}\le M_{i+1}$ and the generators of $W_{i+1}$ are within four steps of $i-2$. For $n=4$, the group $C_i=P_{i+2}^+$ is in $X_{i+2}$ and in $D_{i+1}$. The mirror at $i+1$ then puts it in $X_i$, which centralizes $X_{i-2}$. Thus $C_i$ is proper in $P_{n+i}^-$. Counting dimensions at $n+i$ proves (249). In particular **every** incidence displacement is a plane by transport.

For $i=2,3$ we next show
$$
                         |\pi_{n+i}W_{i+1}|=q .                     \tag{250}
$$
The lower bound comes from $X_i\le W_{i+1}$ at the critical pair. Suppose the inequality is strict. The elementary abelian group $\pi_{n+i}W_{i+1}$ has order greater than $q$ and displacement the line $R_i$ on $U_{n+i}$. Its fixed space must then be exactly $R_i$, by the row and column calculation of (241).

But $R_{i+2}\le P_{n+i+2}^-\cap D_{n+i+1}$ by (235), so $R_{i+2}\le P_{n+i}^+$ by (243). This subgroup centralizes $W_{i+1}$ since $R_{i+2}\le X_{i+2}\le W_{i+1}$. Its order is at least $q$, hence $R_{i+2}=R_i$. This puts $[X_{n+i},X_i]$ inside $P_{n+i}^+$, contrary to (248). The proof of (250) is complete.

By (249) and (250), $X_i$ induces a full root at $n+i$ for $i=2,3$, and $X_{n+i}$ induces a full root at $i$. For both assertions use the two equal codimensions when $|R_i|=q$ in [MS-linear §2](MS-linear.md). In particular the order-$q$ group here cannot be a collection of transformations with common displacement line but different fixed planes.

## 4. The top quotient

We have
$$
             [X_{n+3},W_3\cap Q_{n+2}]=R_3 .                       \tag{251}
$$
The left side contains $R_3$, since $X_3\le Q_{n+2}$. It is an $F$-space in $P_{n+3}^-$, lies in $W_3$ since $X_{n+3}\le M_3$, and lies in $D_{n+2}$ by (236) for the critical pair $n+3,3$. If larger than $R_3$, it would fill $P_{n+3}^-$ and be $P_{n+1}^+$ by (243). Since $W_3$ centralizes $X_1$ for $n\ge4$, this would contradict (248) at $i=1$.

By (250) at $i=2$, $W_3\cap Q_{n+2}$ has index $q$ in $W_3$. By (251), $X_{n+3}$ therefore fixes a subspace of index at most $q$ in $W_3/N_3$. Its image at $3$ is a full root. We can apply [MS-linear-root (115)](MS-linear-root.md) in the fixed-space formulation. The action is nontrivial by (233) and (219a), or by [MS-linear-shift §1](MS-linear-shift.md). Transport gives for every $a$
$$
 \begin{split}
          [W_a,Q_a,L_a]&\le X_a,\\
  W_a/N_a&=C_{W_a/N_a}(M_a)\oplus E_a,\qquad
      E_a=[W_a/N_a,M_a]\simeq U_a\text{ or }U_a^\vee .              \tag{252}
 \end{split}
$$
The first inclusion is (210). This is IsC1 in S4Stmt, taking the preimage of the fixed summand for its subgroup $C$ and composing the projection with inverse transpose in the dual case. In these notes the notation $U_a$ keeps the original coordinates on $X_a$, so the two orientations on the top have not been conflated.

## 5. Source comparison and tests

The targets are [S443, S444 and S445](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S4A44Stmt.lean). The path in §3 has the source IsGoodPathB properties. Extending by **five** steps rather than four makes the small projection available at two successive pairs. This allows the source S4CFFc input at S445 to be replaced here by (115) for one full root. The following source files in the pinned MS93 directory were compared.

| File | Git blob |
| --- | --- |
| S4Stmt | d66a80ca1050a052e5ce060754ba069729f45a95 |
| S4A44Stmt | 4fee8f3b73e2cff5da15e9f44aec293ebab72737 |
| S4A443 | d1185551e354c5ec7c9b145fb5a749640d44f985 |
| S4A444 | abf748ce01a06643830ef40310e9d8c12da9b8eb |
| S4A44Good | 52dcfaa3ca46ee35a69fe68de7d1b50e23589c31 |
| S4A445 | a598b9b40aeb006653711c432af9e13467e3c7c4 |

* The mirrors in (243) fix the relevant subgroup elementwise by their membership in $L_i$. At (247) the property of lying in $D_{j-1}$ is transported as a relation on two adjacent vertices. Equality of the planes at vertex $j$ uses a shifted critical pair in addition to the transport.
* At $n=4$, membership in $W_{i+1}$ alone does not show centralization of $X_{i-2}$. This is why §3 uses the second mirror at that boundary. At $i=3$, the critical pair for $R_{i+2}$ requires the final extra step. The movement tests in (248) stop at $i=4$.
* In (250) equality of the common *displacement* with a line is insufficient by itself to identify the full root. The order bound uses both mirrors and the movement condition. The second direction of the root action then follows from the critical-pair calculation, not from a common coordinate system.
* All path choices use at most $n$ successive shifts for each rotation test and five extra pairs of tree edges. Incidence transport, spans and equivalence of the chosen module actions are finite group calculations on the same bounded path data as for (232). There is no infinite extension or unbounded color choice.
* Local SHA-256 inputs follow.

```
MS-linear-straight.md B265EFF1A0348E38641E73E29F2F1A3C71586F67CDBB4D34AC38A108D886158B
MS-linear-root.md DF3E73E1EC0C7C45613C5AE501883BCCC084D2E72EB2772053303A091AB02054
MS-linear-top.md 237882554BEDAFAE3D081D89D3E399494394050BDF3ECDCC7BBB24B508462509
MS-linear-path.md 2E916E352F23ED27F88E384DCCAD3A4D5A706C64048B617CFB2C1145CE230AC5
MS-linear.md 797A1C2EA102A46871EDCA4442623E1BA059E87E535D5338CB43E4BEBAA82A6A
MS-linear-shift.md 7585B57F2D94DDB453AD1336ECAE3328B73AE8030CCD6DE9547A92D1F334BC5C
```
