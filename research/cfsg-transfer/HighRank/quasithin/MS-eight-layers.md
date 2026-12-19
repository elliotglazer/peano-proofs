# Adjacent subgroups, commuting orbits and two layers

Use the hypotheses and notation of [MS-eight-binary](MS-eight-binary.md). Write
$$
       A_a=R_aX_a,\qquad I_a=C_{Q_a}(A_a),\qquad
       J_a(b)=\langle A_b^{M_a}\rangle
$$
for an active step $a,b$. Thus $R_a=[W_a,L_a]$ and $A_a/X_a=E_a=U_a^\vee$. Here $J_a(b)$ is the source whv, distinct from the characteristic subgroup at one incidence. The parameter $b$ is retained throughout. The group $I_a$ is also $C_{Q_a}(R_a)$. We prove
$$
 \begin{gathered}
      Q_a/I_a\simeq U_a^{\oplus2},\qquad
                       V_a I_a=Q_a,\quad V_a=[Q_a,L_a],            \tag{275}\\
      A_a\le J_a(b)\le I_a,\qquad [J_a(b),Q_a]\le X_a,\qquad
                J_a(b)/A_a\simeq (U_a^\vee)^{\oplus2}.             \tag{276}
 \end{gathered}
$$
These are assertions about the indicated subgroups and quotients. Relating the middle quotient to the whole Frattini series of $V_a$ requires more, in particular control of the fixed part of $Q_a$.

## 1. The outer quotient from commutators

For $y\in Q_a$, its commutator with $A_a$ gives a binary linear map
$$
                     f_y:E_a\longrightarrow H_a .
$$
Indeed $[A_a,Q_a]=H_a\le Z(M_a)$ by (259) and (261), and $X_a$ centralizes $Q_a$. The association $y\mapsto f_y$ is a homomorphism with kernel $I_a$ and its image is stable under precomposition by $\mathrm{SL}(E_a)$. The target $H_a$ is fixed pointwise.

Take the first coordinate line of $E_a$ to be the image of $X_b$, the annihilator of $P_a^{ab}$ by (264). The space of restrictions of $f_y$ to this line has order $q^2$. Indeed these restrictions are exactly the displacements on $X_b$ by $Q_a$, and their kernel in $Q_a$ is $Q_a\cap Q_b$ by the action on $X_b$. Now apply (261) and (258). The binary algebra spanned by the determinant-one matrices contains all scalar multiples of the matrix units, by subtracting identity from elementary matrices and multiplying. Thus the restriction space $S$ is closed under precomposition by scalars in $F$, and the possible maps on the three coordinate lines are independently arbitrary members of $S$. Explicitly precomposition by a matrix unit extracts a chosen coordinate and places it in another one. It follows that $\dim_F S=2$ and the image consists of triples of its elements with the action dual to $E_a$. Choosing a basis of $S$ proves the first part of (275). The action of $L_a$ on the quotient has full displacement, proving the second.

## 2. Two neighboring and three consecutive vertices

For adjacent active $a,b$, write $T_{ab}$ for the common incidence group. We have
$$
       [A_a,A_b]=1,\qquad A_a\cap A_b=X_aX_b,\qquad
                  |A_b:X_aX_b|=q^2 .                              \tag{277}
$$
The commutation follows from $[W_a,W_b]=1$ by distance. The intersection contains $X_a X_b$ by (268). In the other direction, for $y\in A_a\cap A_b$ we have $[y,Q_a]\le H_a\le X_b$. On $A_b/X_b$ the group $Q_a$ induces the action of $T_{ab}$ by (261). Its fixed line is the image of $X_a$ by (264). This proves the intersection assertion and the index. Consequently $A_a\le J_a(b)\le I_a$, using (274) and $A_b\le Q_a$.

Let $0,1,2,3,4$ be a straight critical path. Keeping the notation $J$ of this note, we have
$$
                  T_{12}=Q_2 J_0(1) .                              \tag{278}
$$
Indeed $J_0(1)\le Q_1$ by distance. The two extensions used for (253) give $X_{-2}\le A_{-1}$ by (268), and $-1$ is a transport of $1$ about $0$. Hence $J_0(1)$ projects onto $T_{12}/Q_2$, as in §1 of MS-eight-pairs. Also $P_1^-\ne P_1^+$. Otherwise the corresponding preimages of the two additive radicals at $1$ are identical. The mirror there normalizes this incidence group, so by (263) it preserves $X_0$. This would imply $X_0=X_2$, impossible since $X_2$ centralizes $X_4$ and $X_0$ does not.

For **every** active pair $a,b$ there exists $c$ with $c,a,b$ consecutive as $0,1,2$ in such a path. In fact straighten the type $(b,a)$ as in the proof of (256). Its first three vertices can be taken as $b,a,c'$ and the mirror at $a$ transports $c'$ to $b$, giving the claim. In particular
$$
                T_{ab}=Q_b J_c(a),\qquad
                          P_a^{ab}\ne P_a^{ac}.                   \tag{279}
$$

We next prove $[A_b,Q_a]\le X_a$. For $v$ an image of $a$ about $c$, we have $A_v\le Q_a\le T_{ab}$ and $A_b\le Q_c\le T_{cv}$ by distance. On $A_b/X_b$ every displacement by $T_{ab}$ belongs to the fixed line $X_a X_b/X_b$, using the dual action of a full plane radical. The same reasoning at $v$ gives
$$
                 [A_b,A_v]\le X_a X_b\cap X_c X_v
                                           \le X_a X_b\cap W_c .
$$
Here $X_b\cap W_c\le X_a$. Indeed if $z\in X_b\cap W_c$, then $[z,Q_c]\le Z_c\le X_a$ by (259) and (262). On $A_a/X_a$ the image of $z$ lies on the line annihilating $P_a^{ab}$ and is fixed by $Q_c$, whose fixed line annihilates $P_a^{ac}$. These lines are distinct by (279). So $z\in X_a$ as required. Since $X_a\le W_c$, we now have $[A_b,A_v]\le X_a$ for each $v$. Also $[A_b,Q_b]=H_b\le X_a$, so (279) and the normality of $X_a$ under $T_{ab}$ yield
$$
                    [A_b,Q_a]\le X_a,\qquad [J_a(b),Q_a]\le X_a .
                                                                    \tag{280}
$$
The second inclusion follows by conjugating in $M_a$. Thus $J_a(b)/A_a$ is elementary abelian, since the generators $A_b$ and their conjugates are elementary and all commutators are in $X_a$.

## 3. A commuting orbit

Suppose $a,b,c$ form a straight two-step segment with both steps active and the two incident planes at $b$ distinct. Then
$$
               \langle X_c^{M_a}\rangle\le Q_c .                    \tag{281}
$$
This is the orbit assertion HQ4. Suppose it fails, and let $b'=gb,c'=gc$ with $g\in M_a$ and $X_{c'}\not\le Q_c$. Then $c,b,a,b',c'$ is straight and critical. Use (246) at each end separately, obtaining vertices $v$ beyond $c'$ and $v'$ beyond $c$ such that $b,v$ and $b',v'$ are critical, respectively. For example the first shifted path is $b,a,b',c',v$. We require no common larger geodesic hypothesis.

The groups $X_b$ and $X_{b'}$ are distinct as $X_{b'}$ centralizes $X_v$ by distance but $X_b$ does not. Thus $H_b=P_a^{ab}$ and $H_{b'}=P_a^{ab'}$ are distinct by (263), since equality would make $g$ normalize the common preimage of the additive radical at $a$. By (266),
$$
              [W_b,X_{c'}]\le H_b\cap H_{b'},\qquad
                            |W_b:W_b\cap Q_{c'}|\le q .            \tag{282}
$$
For the second assertion, $W_b\le T_{b'c'}$ by distance, and on $U_{c'}$ every element adds a vector of its fixed plane from a one-dimensional quotient. Its displacements here lie in a subgroup of order at most $q$, so evaluation on any vector outside the plane bounds the image size by $q$.

Put $Y=W_b\cap Q_{c'}$. Then
$$
                          [Y,X_v]\le X_b .
$$
Indeed $X_b\le Y$ and $[Y,X_v]$ is an $F$-subspace of $P_v^{vc'}=H_{c'}$ containing the critical line $[X_b,X_v]$. It is in $W_b$ since $X_v\le M_b$. But $H_{c'}=P_{b'}^{b'c'}$ cannot lie in $W_b$. The latter centralizes $X_{v'}$ by distance while $X_{v'}$ has fixed plane $P_{b'}^{b'a}$ on $U_{b'}$, distinct from $P_{b'}^{b'c'}$. Thus the subspace is just the critical line. By (252), $X_v$ has fixed index $q$ on $W_b/X_b$ as it acts by a full root. So by (282), $Y$ is the full preimage of this fixed space.

Finally $[X_b,X_v]\le[W_a,W_{c'}]$, and this last group equals $[W_a,W_c]$ as $g$ centralizes $H_a$ and (266) applies. Hence
$$
                         [X_b,X_v]\le H_c=P_b^{bc}.
$$
On $U_b$ the image of $X_v$ stabilizes $P_b^{bc}$. Thus $X_v$ normalizes $T_{bc}$ and hence $X_c$ by (263). Since $X_v\le Q_{c'}$ and $X_c$ normalizes $Q_{c'}$, it follows that
$$
                       [X_c,X_v]\le X_c\cap Q_{c'}=K_{bc}\le X_b .
$$
Here the equality uses criticality at $c,c'$ and the full-root fixed plane at $c$. This puts $X_c\le Y\le Q_{c'}$, a contradiction. This proves (281).

## 4. One branch gives one dual column

Use a path of length nine as in MS-eight-binary with $a=3,b=4,c=5$. This can be done for any prescribed active pair $a,b$, up to transport. Start with a straight critical path with ordered first step of type $(b,a)$ by (256)'s construction. Extend five steps as in (248). The ordered steps on this path alternate in type, by the mirrors, so the step $4,3$ has the prescribed type. Put
$$
          J=J_a(b),\qquad Y=A_a\langle X_c^{M_a}\rangle,\qquad
                      S=X_c A_a/A_a\le Y/A_a .
$$
By (268), $Y\le J$. In $A_b/X_b$ the images of $X_a,X_c$ are distinct lines by (264) and (248) at $b$. Since $A_b\cap A_a=X_aX_b$ by (277), we obtain $|S|=q$.

The path $c,b,a,2,1$ is straight and critical. Hence (278) gives $T_{ab}=Q_a J_c(b)$. By (281) and distance we have $Y\le Q_c$. Consequently (280) in both directions gives
$$
                         [Y/A_a,T_{ab}]\le S .                     \tag{283}
$$
Indeed $[Y,Q_a]\le X_a$ and $[Y,J_c(b)]\le X_c$, and the action on $Y/A_a$ factors through $M_a/Q_a$. Each element of $T_{ab}$ thus acts there as an element of $J_c(b)$.

This module is nontrivial in action. Otherwise $Y=X_c A_a$, since the copies of $X_c$ would have the same image. Then
$$
                          [Y,J]=[X_c,J]\le P_c^{cb}=H_b,
$$
using $J\le I_a$ and $J\le Q_b\le T_{bc}$ by distance. But $H_b=P_a^{ab}$ is a proper subspace of $U_a$ and $[Y,J]$ is normal in $M_a$. This would imply $[Y,J]=1$. The group $X_1$ belongs to $J$ since $2$ is a transport of $b$ about $a$ and $X_1\le A_2$ by (268). The pair $1,c$ is critical, contradicting this commutation.

By (283) each full root in the image of $T_{ab}$ has displacement order at most $q$ on $Y/A_a$. Apply [MS-linear-root (115)](MS-linear-root.md). The answer is a fixed summand and one natural or dual column. A natural column would have displacement order $q^2$ under the entire plane radical, impossible by (283). On the dual the displacement of the radical has order $q$, so is exactly $S$. This space generates the whole module under $M_a$ by construction, leaving no fixed summand. We have proved
$$
                             Y/A_a\simeq U_a^\vee .                \tag{284}
$$

## 5. Two branches exhaust the quotient

Use the two continuations at $b$ with distinct intersection lines (269), and write $c,c'$ for the two next vertices. In $A_b/X_b=U_b^\vee$ the images of $X_a,X_c,X_{c'}$ are the annihilators of $P_b^-,P_b^+$ and the alternative forward plane. These three covector lines span the three-space. Indeed a nontrivial common kernel would be in the intersection of the two distinct lines in (269). Hence
$$
                         A_b=X_b X_a X_c X_{c'} .
$$
The two submodules from (284) generate $J/A_a$ as $X_a X_b\le A_a$. They are distinct. To see this, their generating lines $X_c A_a/A_a$ and $X_{c'} A_a/A_a$ are distinct by (277) and the independence just shown, and each line is the full displacement by $T_{ab}$ on its submodule by (283)–(284). Thus the two simple submodules intersect trivially, giving (276). This proof works with the fixed original $U_a$ coordinates throughout.

## 6. Comparison and tests

The corresponding inputs in [MS93](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93) include the following.

| File | Git blob |
| --- | --- |
| S45IV | 4728dff41dc2409ad9f53c32e8c9df6c5fc45d27 |
| S45W | 258979358de713fdafabadd8fbb7f8fb5a767968 |
| S45Q4 | ca2ed10e2498471e3a101381124a722d0560fcad |
| S45Q4PC | 4bfc888149bc1b7f61c373e2bdfdade6aa27e03b |
| S45Q4PD | 84848b19b85ad239659d22f5a0734dc145aec6ba |
| S45M1 | 13807e2e576436d2405df06044b28bb5d1a5eb20 |
| S45M2 | 4f6b70dbcc467ce66dd9f97c5fefbe421c2e0a11 |
| S45M3 | 866492d4c62ac1fcdbe3628169399576128557b3 |

* The source orbit assertion in S45Q4 is given by (281) even for a two-step segment with just the indicated straightness, activity and two different planes. The projection bound (282) uses disjoint incidence types only after distinguishing $X_b$ and $X_{b'}$ using a critical shift.
* For (283) the endpoints of the window are $c=5$ and $1$, with $a=3$ at the center. Reversal gives (278) in the exact direction needed. The normal subgroup $[Y,J]$ in §4 is used only in the argument excluding trivial action.
* The usual external small-module input for the middle layer is replaced here by (115) on a single full root, followed by a bound on the whole additive radical. No splitting is inferred from the multiplicities of simple factors alone.
* The result applies to every ordered active pair by transporting the initial step and extending as in §4. We have not assumed that the ambient subgroups $J_a(b)$ are independent of $b$. For (275) the field on $H_a$ is immaterial. The two-dimensional multiplicity space is obtained by restriction of the binary maps and precomposition, so no identification of field structures at adjacent vertices is required.
* The longest new path search is the bounded construction in (256) followed by five continuations. The two shifts in §3 are individual instances of (246). All remaining subgroup and matrix identities use bounded searches on the corresponding finite balls.

Local inputs by SHA-256 follow.

```
MS-eight-pairs.md CC0AA9C3E46FD7ABBD96DF9CEC8C9491F5CF6AEAAE86A8953AD550AE927F778F
MS-eight-binary.md F28A864664296B9C265F516754CD2A808E689E35606BB64761BBDC294026760D
MS-linear-mirrors.md 23F8E5B4DFF5676C257E71CDB29C0851861385834C5C72BE59E3546D46DB4210
MS-linear-eight.md 2BEBFAD185CBBE6F30FEDFA296926A033752B8A975074719029F7630B866491C
MS-linear-root.md DF3E73E1EC0C7C45613C5AE501883BCCC084D2E72EB2772053303A091AB02054
```
