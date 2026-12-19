# Critical roots with a larger shear group

Continue [MS-root](MS-root.md) in its sole remaining case. Thus every critical image is a full root group. At every incidence $(a,T)$ the group $P=T/Q$ consists of upper symmetric shears with fixed plane $D$ and contains two full root groups at independent points of $D$. In coordinates it consists of the matrices
$$
                  \begin{pmatrix}s&u\\u&t\end{pmatrix},
                   \qquad s,t\in F,\quad u\in F_0
$$
for a nonzero binary additive subgroup $F_0$ of $F$. We allow $F_0=F$. We use $K=\Omega_1 Z(T)$, whose image in $V_a$ via $Z_{0,a}=U_a C_{X_a}(L_a)$ is exactly $D$, by the lifting rule. All $T$-displacements on $Z_{0,a}$ lie in $K$.

Write $W_a$ for the group from [MS-cost](MS-cost.md), $J$ for the characteristic closure of $Z_{0,a}$ in $T$ and $Z_a=C_{X_a}(L_a)$. At any incidence we have
$$
              [J,T]\le K,\qquad [W_a,Q_a]\le Z_{0,a},                \tag{31}
$$
by transporting the first assertion on $Z_{0,a}$ by all automorphisms of $T$ and normal generation in $M_a$. Thus $A=W_a/Z_{0,a}$ is an elementary abelian group acted on by $S=M_a/Q_a=\mathrm{Sp}(V_a)$.

## 1. Centrality two steps into a critical path

**Proposition.** If the $M$-vertices $a,c$ have distance $d-2$, then
$$
                             [W_a,U_c]\le Z_a .                      \tag{32}
$$
In particular for every critical pair $\delta,c$ its commutator subgroup $R_{\delta c}$ is central in the middle vertex at distance two from $\delta$ on that path. When $d=4$ we have $W_a'\le Z_a$.

To prove it fix $x\in U_c\le Q_a$. The map
$$
              h:A\longrightarrow V_a,\qquad
                       w Z_{0,a}\longmapsto [w,x]\bmod Z_a
$$
is binary linear by (31) and $Z_{0,a}\le Z(Q_a)$. Its image $L_x$ has order at most $q^2$. Indeed $W_a$ lies in the directed edge group at $c$ as in (12) of MS-cost, so the map $w\mapsto [w,x]$ takes values above the fixed plane of that group on $V_c$. The displacements are fixed by the whole edge group, so form the image of a homomorphism. Projection to $V_c$ is injective on this image by the lifting rule. This proves the order bound without a factor $|C_c|$.

For each incidence at $a$ with plane $D$, equation (31) gives $h(J)\le D$ where we evaluate on the image of $J$ in $A$. More generally
$$
                           h(gJ)\le gD\qquad (g\in S).              \tag{33}
$$
The characteristic closure and the indicated plane are transported together. If $h$ is nonzero choose an incidence and $j$ from that $J$ with $y=h(j)\ne0$, since all the incident groups generate $W_a$.

### The quadratic relation

For $v\in V_a$ with $\langle y,v\rangle\ne0$ write $t_v(s)$ for the transvection $w\mapsto w+s\langle w,v\rangle v$. We claim that
$$
                 h(t_v(s)j)-y\quad\text{is additive in }s.           \tag{34}
$$
Choose a critical opposite $b$ at $a$ projecting to that transvection group. This is possible by transitivity of $S$ on nonzero vectors. Put $r$ two steps from $b$ towards $a$. The group $W_a$ acts at $r$ and hence normalizes $W_r$, which contains $U_b$. Consequently $[W_a,U_b,U_b]\le W_r'$. For $d>4$ the group $W_r$ is abelian by the distance bound of four between its generating vertices. This proves (34) in that case by expanding the two commuting displacement operators.

For $d=4$ the vertex $r$ is two steps from $a$. Let $D_c$ be the plane at $a$ of its incidence towards $c$. We have $L_x\le D_c$, since $[W_a,x]$ lies over the fixed plane at $c$ and in $Z_{0,a}$ by (31), and thus is in the common $\Omega_1 Z(T_{ac})$ at this incidence. We may choose the critical pair so the plane $D_r$ at $a$ towards $r$ is disjoint from $D_c$. Indeed $v\notin D_c$ since $\langle y,v\rangle\ne0$, and there is a Lagrangian plane through $v$ disjoint from $D_c$. This follows by extending a basis of $D_c$ to dual partners, taking $v$ itself as one partner after a basis change. Transitivity on point-plane flags gives the choice.

Here $W_r'\le Z_{0,r}$ by (31). For displacements of $W_a$ by $U_b$ twice we therefore get elements of $W_a\cap Z_{0,r}$, whose commutators with $x$ project into $D_r\cap D_c=0$ at $a$ by (33), since $Z_{0,r}\le J$ at that incidence. Thus $h$ kills all the double displacements. This proves (34) also for $d=4$.

### An additive family of vectors on moving planes

Let $\ell$ denote the functional $z\mapsto\langle z,v\rangle$ on $D$ and put $b_0=\ell(y)\ne0$. Equation (33) gives unique expressions
$$
          h(t_v(s)j)=u(s)+\alpha(s)v,\qquad
                   u(s)\in D,\qquad \alpha(s)=s\ell(u(s)).
$$
By (34), $\alpha$ and $u(s)-y$ are additive. Hence $s\mapsto s(\ell(u(s))-b_0)$ is additive. Expanding at $s+t$ and putting $t=1$ gives
$$
                       \alpha(s)=b_0 s+b_1 s^2                      \tag{35}
$$
for a scalar $b_1$. Its image has size at least $q/2$. When $d=4$ this already contradicts $h(t_v(s)j)\in D_c$. Indeed $v\notin D+D_c$ because $y$ lies in both planes and pairs nontrivially with $v$.

For $d>4$ let $\overline L$ be the projection of $L_x$ to $V_a/D$. For each of the $q$ projective directions there on which pairing with $y$ is nonzero, (35) puts at least $q/2$ vectors on that line in $\overline L$. Thus
$$
                     |\overline L|\ge 1+q(q/2-1)>q .                 \tag{36}
$$
On the other hand $|\overline L|\le q^2/2$ since $y\ne0$ is killed by projection. We cannot have full intersection on each of the $q$ lines, since $1+q(q-1)>q^2/2$. Choose one line with proper intersection and a representative $v$ as above. Then $F'=\{s:s(v+D)\in\overline L\}$ is a binary hyperplane of $F$. The image of (35) is exactly $F'$.

Replace $v$ by $v+e$ for any $e\in D$. The functional $\ell$ and scalar $b_0$ are unchanged. Also $b_1$ in (35) is unchanged. Indeed the two polynomials have values in the same proper additive subgroup $F'$, so their difference cannot be a nonzero multiple of the surjective squaring map. For a fixed $s$ with $\alpha(s)\ne0$, subtract the two vector expressions. The difference lies in $L_x\cap D$, and its $\ell$-value is $\alpha(s)\ell(e)$, since both $D$-components have $\ell$-value $\alpha(s)/s$. As $e$ varies this fills $F$. Therefore $|L_x\cap D|\ge q$, contradicting (36) and $|L_x|\le q^2$.

This proves (32). For the final assertion at distance four, apply it to all generating vertices of $W_a$ at distance two, noting that $Z_{0,c}=U_c Z_c$ and $Z_c$ centralizes $W_a\le M_c$.

At distance four, the central group $Z_r$ at the middle vertex of the path used in (34) is contained in the common $K$ at the incidence towards $a$, hence in $Z_{0,a}$. Therefore (32) now gives the stronger conclusion at every distance
$$
                      [A,X_v,X_v]=1                                  \tag{37}
$$
for **all** transvection groups $X_v$, using $W_r'\le Z_r$ at distance four and $W_r'=1$ at larger distances.

## 2. Extending a critical path

**Proposition.** Let $a,b$ be critical and $c$ the vertex two steps before $b$ from $a$. Write $T_{cb}$ for the common edge group between $c,b$. Then
$$
                         W_a\not\le T_{cb}.                           \tag{38}
$$
In particular $W_a\not\le Q_c$. Some $M$-vertex $\delta$ two steps from $a$ is critical to $c$, with $X_{p_c}=\pi_c(U_\delta)$ **not contained in** $\pi_c(T_{cb})$. Here $\pi_c:M_c\to S_c$ is the quotient.

Suppose instead $W_a\le T_{cb}$. Put $E=U_b$ and $R=[U_a,E]$. The group $E$ acts on $W_a$ since $E\le M_a$. At $b$ the displacements $[W_a,E]$ are in the full preimage of the fixed plane on $V_b$, so their order is at most $q^2|C_b|=q|R|$. The group $R$ is contained in $Z_{0,a}$. Thus
$$
                               |[A,E]|\le q .
$$
The action on $A$ is nontrivial. If $M_a$ centralizes $A$, then $W_a=J$ by normal generation and $Z_{0,a}\le J$. This would give a nontrivial characteristic subgroup of $T$ normal in $M_a$.

The arguments of [MS-root](MS-root.md) §2 and [MS-no-plane](MS-no-plane.md) §1 give a surjective equivariant map $\lambda:W_a\to V_a$ killing $Z_{0,a}$. Indeed the displacement bound forces a single natural noncentral factor. For the extension argument, $J/Z_{0,a}$ is fixed by $\pi_a(T)$ by (31). This group contains a full root group, hence preserves no quadratic form polarizing to the given pairing. The cocycle argument of (21) applies.

Now $\lambda([W_a,E])=p_a$ is a full line. By order we get $[W_a,E]\cap\ker\lambda=R$ and $[W_a,E\cap Q_a]\le R$. Thus the computation (27) of MS-root applies with $W_a$ in place of $H_a$. It only needs the shear action at $b$, the displayed kernel equality and the full root supplied by $U_a$. Commutativity of $W_a$ is unnecessary. For $x\in W_a$ with $\lambda(x)$ nonorthogonal to $p_a$ the commutators with $E\cap Q_a$ fill the same subgroup $R_b^0$ of order $q$ projecting bijectively to $p_b$.

Take $x$ with $\lambda(x)\ne0$ in an automorphic copy $\widetilde U$ of $U_a$ inside $T$. Such a generator exists since $J$ normally generates $W_a$ and the central part $Z_a$ and its copies are in $K$. Then $|[x,Q_a]|\le |[x,T]|\le q^2$ by the same displacement homomorphism and lifting rule as in §1. Applying (28) of MS-root, $R_b^0\le C_a$. To spell out the orbit argument, conjugating the whole critical pair by members of $M_a$ preserves the supposed containment in (38) with the target edge transported. If any member of $R_b^0$ projects nontrivially at $a$, its possible images under those conjugations for which $\lambda(x)$ is nonorthogonal to the transported line fill the complement of a hyperplane. Their lifts all lie in $[x,Q_a]$, impossible by order.

Consequently $|C_a|=q$ and $R_b^0=C_a$. For every $x\in\widetilde U$ with $\lambda(x)\ne0$ we now have $C_a\le[x,Q_a]$, by the same conjugations. Choose one $1\ne z\in C_a$. The last two paragraphs of MS-root §5 give a contradiction. Indeed $z$ is an individual commutator with $x$ for every such input since the displacements are central in $T$. Its nonzero projection to the transported natural space would have the same pairing with every such input by the trace calculation there. This is impossible as at least half the inputs are allowed and a specified pairing allows only $1/q$ of them. This proves (38).

Finally $W_a$ lies in the directed edge group at $c$ towards $a$ by (12) of MS-cost. Its image is generated by the indicated critical roots, and $T_{cb}$ contains $Q_c$. Hence some such root is not contained in $\pi_c(T_{cb})$, proving the last assertion. A root outside this subgroup need not have direction outside the fixed plane when $F_0\ne F$. We do not infer that stronger assertion.

Iterating the extension $d/2-1$ times along the shifted critical pairs gives an $M$-vertex $\xi$ critical to $\gamma$, the vertex two steps from $a$ towards $b$, with $\operatorname{dist}(\xi,a)=d-2$. At each shift the new first vertex lies on the continuation of the old path since the new endpoints have distance exactly $d$. At the final shift the root at $\gamma$ is not contained in the projection of its edge group towards $b$.

## 3. A common hyperplane in the equality case

Write $B_a^*$ for the preimage in $W_a$ of $C_A(S_a)$. For every $\xi$ at distance $d-2$ from $a$ and every $\gamma$ at distance two from $a$,
$$
                        U_\gamma\cap B_a^*\le Q_\xi .                \tag{39}
$$
Indeed take a member of $M_a$ transporting the first incidence towards $\gamma$ onto the incidence towards $\xi$. The transported $\gamma$ has distance at most $d-2$ from $\xi$ because the paths now have an initial edge in common. The transported group $U_\gamma$ is therefore in $Q_\xi$, and the transported elements in $B_a^*$ differ from their originals by elements of $Z_{0,a}\le Q_\xi$.

In the configuration at the end of §2 we conclude
$$
            |U_\gamma:U_\gamma\cap B_a^*|\ge q .                     \tag{40}
$$
Suppose equality holds and let $p$ be the root direction of $\xi$ at $\gamma$. Then $B=U_\gamma\cap B_a^*=U_\gamma\cap Q_\xi$ is the full preimage of $p^\perp$. By (32) the full preimage $R=[U_\gamma,U_\xi]$ of $p$ in $U_\gamma$ is contained in $Z_a$.

We claim the stronger statements
$$
                [U_\gamma,T]\le Z_a,\qquad
                  \pi_\gamma([Q_a,L_a])= X_p ,                       \tag{41}
$$
where $T$ is the common edge group at $a,\gamma$. Take $w\in B$. By (31), $[w,Q_a]\le K$. It is invariant under $M_a$ since $[w,M_a]\le Z_{0,a}$ centralizes $Q_a$. An invariant subgroup of $K$ lies in $Z_a$, since its image in $V_a$ is invariant and contained in a plane. Thus $[w,Q_a]\le Z_a$ and $w$ centralizes $[Q_a,M_a]$.

The group $U_b$ centralizes $w$ since $U_b\le Q_\gamma$. Consequently the displacement cocycle of $w$ on $M_a$ modulo $Z_a$ factors through $S_a$ and vanishes on a full root group. By (2) of MS-symplectic it is a coboundary. Hence for some $v\in V_a$ and a lift $u\in U_a$ the element $wu^{-1}$ centralizes $L_a$ by perfection. In particular the projection to $V_a$ of $[w,T]$ is precisely the displacement space of $v$ under $P$.

If $v$ is outside the fixed plane, this projection has order at least $q|F_0|$. Indeed the two diagonal entries act independently when both dual coordinates are nonzero, and otherwise one diagonal entry and the off-diagonal entry give the bound. At the other endpoint $\gamma$, the full root group $X_p$ centralizes $w$, so $|[w,T]|\le |P|/q=q|F_0|$ by the displacement homomorphism. Thus projection at $a$ must be injective on this group. But the displacement space at $\gamma$ now has order greater than $q$ inside the fixed plane of order $q^2$, hence meets $p$ nontrivially. The lifts of this intersection lie in $R\le Z_a$, a contradiction. It follows that $v$ lies in the fixed plane, so $[w,T]\le Z_a$. This does not require $w$ to centralize $L_a$.

At $\gamma$, $[B,T]$ projects onto the fixed plane modulo $p$, by a full root group independent of $X_p$. Together with $R\le Z_a$ this gives the first statement in (41). Since $[Q_a,M_a]$ centralizes $B$, its image at $\gamma$ is contained in $X_p$. For the reverse inclusion use $U_\xi\le Q_a$. A member of $L_a$ can move its first incidence onto the one towards $\gamma$ since $M_a=Q_a L_a$ and $Q_a$ fixes every incidence. The transported $U_\xi$ is then in $Q_\gamma$ by the distance bound. The resulting commutators project onto $X_p$, proving (41).

## 4. A strict enlargement at larger distance

Assume $d>4$. Take $a,\gamma$ as in §2 with $a,b$ critical and $\xi,\gamma$ critical, $\operatorname{dist}(a,\xi)=d-2$. Then
$$
              X_p<\pi_\gamma([Q_a,M_a]),\qquad
                  |U_\gamma:U_\gamma\cap B_a^*|>q .                 \tag{42}
$$
Here $p$ is the root direction of $\xi$ at $\gamma$. We do not assume equality in (40). The proof of the lower containment in (41) still applies, and the second conclusion of (42) follows from the first by (41).

Suppose for a contradiction the projection is precisely $X_p$. Put
$$
   N=\langle Z_{0,\gamma}^{M_a}\rangle,\qquad
   T_0=(Q_a\cap Q_\gamma)[Q_a,M_a],\qquad
   R=[U_\gamma,U_\xi]\le Z_a .
$$
The subgroup $T_0$ is $M_a$-normal, being the preimage of a subgroup of a trivial action on $Q_a/[Q_a,M_a]$, and $\pi_\gamma(T_0)=X_p$. Thus
$$
         [N,T_0]=R,\qquad Z_{0,a}\le N\le Q_a\cap Q_\gamma .
$$
Indeed $[Z_{0,\gamma},T_0]=R$ by the projection and $Z_\gamma$ is central at $\gamma$. Conjugation by $M_a$ fixes $R$ by (32), proving the commutator equality. The common $K$ in $Z_{0,\gamma}$ generates $Z_{0,a}$ under $M_a$. Finally all vertices generating $N$ are at distance at most four from $\gamma$ and $4<d$.

Consider any critical pair $\gamma,\rho$ with $E=U_\rho$ not centralizing $R$. This means its direction at $\gamma$ is nonorthogonal to $p$. The first edge at $\gamma$ is different from that towards $a$ since the edge group towards $a$ centralizes $R\le Z_a$. The path from $a$ to $\rho$ therefore goes through $\gamma$. We will use the following test for $I\le T_0$.
$$
                       [[N,I],E]=1 \quad\Longrightarrow\quad
                                      [N,I]=1 .                     \tag{43}
$$
Indeed $[N,I]\le R$, and $C_R(E)=C_\gamma$ by the direction condition and lifting. For each generating vertex $\nu=g\gamma$ with $g\in M_a$, the group $I\le Q_a$ lies in the edge group at $\nu$ towards $a$. Here $C_\gamma=C_\nu$ as subgroups, since $C_\gamma\le R\le Z_a$. Thus $[U_\nu,I]\le C_\nu$ forces $[U_\nu,I]=1$ by the lifting rule. Also $Z_\nu$ centralizes $I$, proving (43).

Let $\sigma$ and $\tau$ be the vertices respectively two and four steps before $\rho$ along the path. Their distances from $a$ are $d$ and $d-2$ respectively.

* $U_\tau\le Q_a\cap Q_\gamma\le T_0$, and $[N,U_\tau]\le U_\tau$ because $N\le W_a$ acts at $\tau$ by (12). This commutator centralizes $E$ since $\operatorname{dist}(\tau,\rho)=4<d$. Thus (43) gives $N\le Q_\tau$, by faithfulness on $V_\tau$ modulo $Q_\tau$. In particular $N$ lies in the edge group at $\sigma$ towards $\tau$.
* $U_\sigma\cap Q_a\le Q_\gamma\cap Q_a$ since $\operatorname{dist}(\gamma,\sigma)=d-2$. Its commutator with $N$ lies in $U_\sigma\le Q_\rho$. Thus (43) forces $N$ to centralize $U_\sigma\cap Q_a$. If $a,\sigma$ were critical, this latter group would be the preimage of a root hyperplane. Its pointwise stabilizer in the symplectic action consists of the single root group. Hence $[N,U_\sigma]\le [U_a,U_\sigma]\le Z_{0,a}$. But $N$ is normal in $M_a$ and $N/Z_{0,a}$ has nontrivial action by (40). The nonidentity root group $\pi_a(U_\sigma)$ cannot be in the kernel, by simplicity. Therefore the pair is noncritical and $N$ centralizes $U_\sigma$, so $N\le Q_\sigma$.

We obtain $N\le T_{\sigma\rho}$. Put $R'=[U_\gamma,E]$ and $B_\rho=E\cap Q_\gamma$. We claim
$$
                         [N,E]\le Z_{0,\gamma}[N,Q_\gamma].          \tag{44}
$$
Indeed $N$ acts by shears at $\rho$. If $[N,B_\rho]\not\le R'$, its projection on the displacement plane at $\rho$ contains a full line outside the critical line, since $B_\rho$ projects onto a full $F$-hyperplane and each action is linear. As $R'$ contains $C_\rho$, it follows that $[N,E]\le R'[N,B_\rho]$, giving (44).

In the other case $[N,B_\rho]\le R'$. We have $B_\rho\le Q_\gamma\le M_a$. Since $U_a\le N$,
$$
         [U_a,B_\rho]\le U_a\cap R'\le C_\gamma\le Z_a .
$$
For the middle inclusion, $U_a$ centralizes $U_\xi\le Q_a$, while the projection at $\gamma$ of $R'$ is a line nonorthogonal to $p$. It follows that $B_\rho\le Q_a$ by the action on $V_a$. Now $B_\rho\le T_0$ and $[N,B_\rho]\le R'\le E$, so (43) yields $[N,B_\rho]=1$. Once again centralization of a full root hyperplane leaves only the critical root group on $V_\rho$. Thus $[N,E]\le R'\le Z_{0,\gamma}$, proving (44).

To finish put $Y=\langle N^{M_\gamma}\rangle\le Q_\gamma$. Its quotient by $Z_{0,\gamma}[Y,Q_\gamma]$ is an $S_\gamma$-module since $N$ is generated by involutions. Equation (44) shows that each critical $E$ with direction nonorthogonal to $p$ fixes the image of $N$ there. Such directions all occur by transitivity. Their root groups generate $S_\gamma$. In detail, given $0\ne v\in p^\perp$ choose $w$ outside $p^\perp\cup v^\perp$ and then use the two nonorthogonal directions $w,w+v$ to obtain $v$ by a transvection. Thus all directions occur in the generated group. Consequently $Y=N[Y,Q_\gamma]$. Since $N$ is normalized by $Q_\gamma\le M_a$ and $Q_\gamma$ is nilpotent, iteration gives $Y=N$.

Now $N$ is $M_\gamma$-normal and $[N,T_0]\le R\le Z_{0,\gamma}$. The nontrivial projection of $T_0$ therefore forces $M_\gamma$ to act trivially on $N/Z_{0,\gamma}$. In particular $U_a\le B_\gamma^*$ since $U_a\le N\cap W_\gamma$. But $b$ lies at distance $d-2$ from $\gamma$, so (39) would imply $U_a\le Q_b$, impossible. This proves (42).

## 5. Transporting whole planes

The following observation permits using a **single** orbit at $a$ in place of all the generators of $W_a$. It works already at $d=4$.

Let $a,b$ be critical with $\gamma,c$ the $M$-vertices two steps after $a$, respectively two steps before $b$. For $d=4$ these two are the same vertex. If $B\le U_\gamma$ satisfies
$$
                     \langle B^{M_a}\rangle\le Q_c ,
$$
then $B\le B_a^*$. Indeed put $Y=Z_{0,a}\langle B^{M_a}\rangle$. It is contained in $W_a\cap Q_c$ and hence in $T_{cb}$. Assume $Y/Z_{0,a}$ has nontrivial action. Repeat §2 with $Y$ in place of $W_a$. The bound on $[Y,U_b]$ is unchanged because $Y$ contains $U_a$ and acts by shears at $b$. In the cocycle argument for the single natural factor, the image of $B$ is fixed by $\pi_a(T_{a\gamma})$ by (31) and normally generates $Y/Z_{0,a}$. Thus we again obtain a natural quotient map $\lambda$ killing $Z_{0,a}$ and can take $x\in B$ with $\lambda(x)\ne0$. The orbit argument of §2 gives
$$
                            q=|C_a|,\qquad C_a\le[x,Q_a].
$$
Here there is an immediate contradiction. We have $C_a\le [U_a,U_b]\le Z_\gamma$ by (32), whereas $[x,Q_a]\le[x,T_{a\gamma}]$ projects injectively onto its image in $V_\gamma$ by the lifting rule applied to $x\in U_\gamma$. This proves the observation.

Put $N=\langle Z_{0,\gamma}^{M_a}\rangle$. We claim that for $d>4$
$$
             \pi_c(N)\text{ contains two distinct full root groups}. \tag{45}
$$
It is nontrivial by the observation and (40). Its generators come from $M_a$-conjugates $\mu=g\gamma$ critical to $c$, all giving full root groups as in (12). Suppose there is only one such root group. Then
$$
                    R'=[U_\mu,U_c]
$$
is **the same subgroup** for every such $\mu$, being the full preimage of its displacement line at $c$. By (32) it lies in $Z_a$. Thus transport by $g^{-1}$ leaves it unchanged. In $U_\gamma$ it is therefore the full preimage of a line independent of the active choice of $g$. Let $B\le U_\gamma$ be the full preimage of the perpendicular hyperplane at $\gamma$. For every active $g$ its transport $gB$ is $U_\mu\cap Q_c$ by the lifting rule. For every other $g$ we have $gU_\gamma\le Q_c$. The observation now yields $B\le B_a^*$, contradicting (42) since $|U_\gamma:B|=q$. This proves (45).

Write $D_x(y)$ for the fixed plane at $x$ of the first edge group on the path towards $y$. The two root groups in (45) give distinct subgroups $[U_\mu,U_c]$ by projection at $c$. Transporting back as before gives full preimages in $U_\gamma$ of two distinct lines in $D_\gamma(a)$, since the corresponding root groups came through the incidence towards $a$ before transport. Hence these subgroups together generate the full preimage of $D_\gamma(a)$ in $U_\gamma$. In particular
$$
                       U_\gamma\cap K_{a\gamma}\le U_c ,             \tag{46}
$$
where $K_{a\gamma}=\Omega_1 Z(T_{a\gamma})$.

Reverse the original critical path. Equation (45) applied at $b$ now gives two distinct root groups in the action on $V_\gamma$ of $\langle Z_{0,c}^{M_b}\rangle$. Each centralizes $U_c$ because its vertices are at distance at most four from $c$ and $4<d$. Their directions span $D_\gamma(b)$, so their common fixed space is $D_\gamma(b)$ itself. Applying this to (46) gives
$$
                              D_\gamma(a)=D_\gamma(b).               \tag{47}
$$
This equality holds at the first interior $M$-vertex on **every** critical path.

## 6. Exclusion at distances greater than four

**Theorem.** Under PUHyp, PUMin and IsSp4Full with $q\ge4$ and $d>2$, one has $d=4$.

Suppose $d>4$ and take a critical pair $a,b$ as above. The projection $f=\pi_c|_{W_a}$ has elementary abelian image by (12) and kills $Z_{0,a}$ by distance. Regard it as a binary linear map on $A$. By (45) there are $\mu=g\gamma$ and $x\in U_\mu$ such that $f(x)\ne0$. Whenever $f(U_\mu)\ne0$, the path from $\mu$ to $c$ is critical of length $d$ and passes through $a$. Applying (47) to this path gives
$$
                             D_a(\mu)=D_a(c).
$$
Choose $v\notin D_a(c)$. Every nonidentity transvection $t_v(s)$ moves this plane, since it is its own perpendicular and $v$ is outside it. Transporting $\mu$ and $x$ by any corresponding lift in $M_a$, we must therefore have
$$
                           f(t_v(s)x)=0 \qquad(s\ne0).
$$
But $s\mapsto f(t_v(s)x)-f(x)$ is additive by (37), and a nonzero constant on $F^\times$ cannot be additive when $q>2$. This contradicts $f(x)\ne0$ and proves the theorem.

## 7. Source and audit record

This note supplies the $q\ge4$ part of the statement **S511** in [S5BStmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S5BStmt.lean) (blob 69ae18b89597a6ca301f199cc1a17480b501fd75). It uses [MS-root](MS-root.md), SHA-256 9E7E4C4B6FD97213433576C798E0C30025C337C7A1D620F980FEBBF4D435BF96. The stages serve the arithmetic theorem, which only needs the conclusion. In particular (38) and (40) cover the noncontainment and index assertions of S58. We do not assert the prescribed membership in the source's auxiliary set of choices.

Comparisons at the [pinned MS93 directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93) include the following.

| File | Git blob | Mathematical comparison |
| --- | --- | --- |
| S5Stmt.lean | 22d24ce025c79ee2e9ccd3b720e8f1ec143e02b2 | The defining set for bSub is the preimage of the fixed group on $W_a/Z_{0,a}$ by (31) and $M_a=Q_aL_a$. Thus it is already closed. |
| S59C2.lean | bd4b840738a7ae8d073cc14bcd95c063d288350b | The two preceding vertices, test (43) and normal closure at the second vertex adapt the central case there. The stronger (32) supplies centrality unconditionally and the actions are explicit shears. |
| S511SStep2.lean | 31bbeab193ff571668e42ed33978426a2763d500 | The source uses a longer chain of selected pairs at $d>6$. Equations (45)–(47) use single-orbit transport at one adjoining pair. This proof covers $d=6$ at the same time. |

Checks and scope follow.

* For $q=4$ the lower bound in (36) is five, already greater than four. The equality of the two quadratic coefficients uses the **same** proper additive subgroup after changing representatives modulo $D$.
* At $d=6$, the intermediate $\tau$ is indeed a vertex at distance four from $\rho$. This is enough for (43). At $d=4$ the asserted commutation there or in the reversal proving (47) need not hold. We retain only §§1–3 and the first observation of §5 at that distance.
* In (39)–(40) we do not assume every pair of labels admits critical extensions. We take the particular $\gamma$ on the critical path. Equation (38) produces an opposite through the required back incidence.
* The strict containment proof uses $N$ normalized by $M_a$ before it is known to be normal in $M_\gamma$. It uses only $Q_\gamma$-normalization to remove $[Y,Q_\gamma]$. At the end $N$ need not lie in $W_\gamma$, and the conclusion about $B_\gamma^*$ uses just $N\cap W_\gamma$.
* In (45) two full preimages cannot become the same after transporting back. Every transport fixes both of the subgroups concerned pointwise because each is in $Z_a$. This point is essential since the transports can differ.
* We only use paths of bounded length at most $d+2$ for the individual extensions, arranged as at most $d/2$ successive shifts. The initial bound $d\le 2\log_2|Q|$ and the finite table and automorphism bounds of MS-symplectic suffice. The module, vector and commutator arguments use operations on subgroups of the finite vertex groups. No computer certificate is needed.
