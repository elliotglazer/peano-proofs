# Restrictions on the two centralizers

## 1. Groups and flags

Retain the hypotheses of [Theorem S](Split.md) with $\Omega_1 Z(T)\le V$. Set
$$
 Z=\Omega_1 Z(T)=\langle z\rangle,\qquad C=C_G(z),\qquad K=O_2(C).
$$
The equality $|Z|=2$ was implicit in the sign coordinates of Theorem S. Here are explicit coordinates on $V$. In each plane choose $u_i,v_i$ so the sign $s_i$ sends $v_i$ to $v_i+u_i$. Put
$$
 z=u_1+u_2,\quad a=v_1+v_2,\quad U=\langle u_1,u_2\rangle,\quad
 B=\langle U,a\rangle,\quad d=s_1s_2.
$$
Write $\rho:T\to\operatorname{Aut}(V)$ for the action, $P=\ker\rho$, and
$$
 \Delta=\rho(T)=\langle s_1,s_2,w\rangle,\quad
 \Sigma=\langle s_1,s_2\rangle,\quad
 \Pi=\langle d,w\rangle,
$$
where $w$ interchanges the two chosen bases. $\Delta$ is dihedral of order eight. This $B$ is a hyperplane of $V$, unrelated to the Baumann subgroup in T17. We use right conjugation for subgroup labels.

The only $\Delta$-invariant subspaces of $V$ are
$$
                  0 < Z < U < B < V .
$$
In fact a vector outside $U$ has a nonzero displacement under a sign, which supplies both $u_i$ by the swap. On $V/U$ the swap has just one proper nonzero invariant line. Inside $U$ the same assertion gives $Z$. In particular $C_V(T)=Z$. The pointwise stabilizer of $B$ in $\Delta$ is trivial, since fixing both $u_i$ requires a product of signs and such a product fixes $a$ only when trivial.

The following are reductions proved in this note.

* **K1.** $F=\Omega_1 Z(P)$ is either $V$ or the regular binary module of $\Delta$. In all cases $|P:V|\ge16$. If $F>V$ then
  $$
                     F\le K,\qquad \langle F^C\rangle\le P
  $$
  with the latter subgroup elementary abelian. Consequently if $C\nleq M$ and $N_G(F)\le M$, then $F>V$ forces $P$ nonabelian. In the T18 setting $N_G(F)\le M$ follows from the two maximal locals and also from the maximality of $M$ whenever $P\triangleleft M$.
* **K2.** If $V\nleq K$, then
  $$
  V\cap K=B,\qquad \rho(K)=\Pi,\qquad
  L=\langle B^C\rangle\le K,\quad [L,K]\le Z,\quad \rho(L)=\Pi .
  $$
  In particular $\rho(K)$ cannot be the full dihedral group. This is a restriction on a hypothetical group, not an existence assertion.

K1 and K2 do not use the faithful-local test. Except for the explicitly marked consequences, the arguments do not require the number of maximal locals over $T$.

## 2. Characteristic two and normal series

The group $C$ is a full local, and $Z\le K\le T$. If an element of $C$ acts trivially on all the factors of any $C$-normal series from $1$ to $K$, it belongs to $K$. To prove this take the common kernel of the actions. Any odd-order member centralizes the first term and then every subsequent term by induction. In fact the displacement on a term lies in the preceding term, where it is fixed, so iteration kills it. Thus it centralizes $K$ and is trivial by characteristic two. The common kernel is a normal $2$-group by Cauchy. We shall use this test also for a series with repeated terms.

On any binary module, a nonzero fixed space exists for a $2$-group by orbit counting. Another consequence is that a finite $2$-group $P_1$ has nontrivial elementary abelian quotient if nontrivial. Indeed a maximal subgroup is normal by the normalizer condition and has index two. The intersection $\Phi(P_1)$ of these maximal subgroups is also $P_1^2[P_1,P_1]$ by the linear functionals on the resulting elementary quotient. Any lifts of a basis generate, so the kernel of the automorphism action on the Frattini quotient acts freely on the set of lifts of a fixed basis, which has $2$-power order. Thus the kernel is a $2$-group.

## 3. The elementary center of $P$

In the present setting $P$ is Sylow in $D=C_G(V)\triangleleft M$. Thus $N_M(P)$ induces the full image on $V$ by Sylow conjugacy. The action on $P/V$ of its subgroup above the rotations has kernel inducing the identity on $V$ by Corollary S1. A Sylow $3$-subgroup there surjects onto the rotation group $C_3^2$. It follows by §2 that $9$ divides the order of $\operatorname{GL}(W)$, where
$$
                   W=(P/V)/\Phi(P/V)=P/(\Phi(P)V).
$$
The order of $\mathrm{GL}_3(2)$ is $7\cdot6\cdot4$, not divisible by $9$, and lower dimensions embed. Thus $\dim W\ge4$.

Likewise when $F>V$, the variant of S1 applied to $F$ gives $\dim F/V\ge4$. But $F$ embeds as a module into the binary functions on $\Delta$. Indeed take a linear functional on $F$ nonzero at $z$, and evaluate it on the translates of a vector. The kernel of this equivariant map has no nonzero $T$-fixed vector as $C_F(T)=Z$. Hence it is zero. Thus $F>V$ gives the regular module of dimension exactly eight.

Suppose now $F$ is regular. We prove $F\le K$. Otherwise put $A=F\cap K$, $m=\dim A$ and $H=\rho(K)\triangleleft\Delta$. Since $C_T(F)=P$ and $[F,K]\le A$, the subgroup $H$ is nontrivial by §2. Also $F$ does not centralize $\langle A^C\rangle$ by that same test through the term $\langle A^C\rangle$. Choose $g\in C$ such that $A'=A^g$ acts nontrivially on $F$. Put $F'=F^g$ and let $r,s$ be the ranks of the actions of $A'$ on $F$ and $A$ on $F'$, respectively. Both are at most two since $\Delta$ has elementary rank two. Here $A'$ is in $K\le T$, and $A\le K\le T^g$. As $A\cap C_G(F')$ centralizes $A'$,
$$
                   m-s\le 8/2^r,\qquad m-r\le 8/2^s.
$$
Indeed a group of order $2^r$ has $8/2^r$ orbits in the regular action. In the other direction $m\ge8-8/|H|$ by $[F,K]\le A$, since differences on each orbit span the even vectors there. If $|H|\ge4$ this requires $m\ge6$. The first displayed inequality with $r>0$ would force $r=1,\ s=2,\ m=6$, violating the second. Therefore $H=\langle d\rangle$, and $r=1,\ s\le1,\ 4\le m\le5$.

Set $X=C_F(K)=[F,K]$, of dimension four and contained in $Z(K)$. For $m=4$ the equality $A=X$ is impossible. There is $f\in F$ with $[f,d]=z$ since $z$ is the constant function one and $d$ acts in pairs. It has $[f,K]\le Z$ and thus $f\in K$ by §2, although $f\notin X$. For $m=5$, $A>X$ implies $Z(K)\le P$, since its elements must centralize $A$ and $d$ does not. Now $[A,K]\le X$ implies $[A^g,K]\le Z(K)$ for every $g\in C$. Moreover $[F,K]\le X\le Z(K)$ for our original $F$. Thus $F$ acts trivially on both $Z(K)$ and $K/Z(K)$, contrary to §2. This proves $F\le K$.

All $F^g$ for $g\in C$ now lie in $K$ and are normal there. In fact they centralize $F$. Otherwise $F^g$ acts nontrivially on $F$ with fixed dimension at most four. But $C_F(F^g)$ has codimension at most two in $F$ since $F$ acts on $F^g$ through a subgroup of $\Delta$. This contradiction proves pairwise commutation by conjugation. Thus $\langle F^C\rangle$ is elementary abelian in $C_T(F)=P$. If $P$ is abelian it must equal $F$, so $C\le N_G(F)$. Finally $N_M(P)\le N_G(F)$ and induces the whole image on $V$. When the only maximal locals through $T$ are $M,C$ with $C\nleq M$, the normalizer $N_G(F)$ must therefore lie in $M$, as it cannot lie in $C$. When $P\triangleleft M$ one can instead use $M\le N_G(F)$ and maximality. This proves K1.

## 4. Two signs and an odd rotation

We shall use the following obstruction, with $W=P/(\Phi(P)V)$ as in §3. Inner automorphisms by $P$ act trivially on $W$. The action of $T/P=\Delta$ on $W$ satisfies
$$
                         [W,d]\not\le C_W(\Delta).                 \tag{1}
$$

To prove this, take $H\le N_M(P)$ minimal through $T$ inducing the full image on $V$. As in Corollary S1, $H/P$ has a normal Sylow $3$-subgroup mapping onto both rotations. In this $3$-group, choose a lift $y$ of a nonzero first coordinate rotation fixed by $s_2$, using odd fiber size. Then $r=y^{-1}y^{s_1}$ is still nontrivial on $V$, is fixed by $s_2$ and inverted by $s_1$. It acts nontrivially on $W$ by §2 and S1, since its order is odd. More precisely, take a lift of $r$ of $3$-power order in $H$. If trivial on $W$ it centralizes $P/V$ by the Frattini kernel test, contradicting S1.

Suppose $[W,d]$ fixed pointwise by $\Delta$. Then $[W,s_2]$ is centralized by $s_1$, since $s_1=d s_2$ and $(d-1)(s_2-1)=0$. This latter space is invariant under $r$. Inversion gives that $r$ centralizes it. Put $X=[W,r]\ne0$, which is invariant under $s_2,d$ and disjoint from $C_W(r)$ by odd averaging. We have
$$
                       X=[X,d]+[X,d]^r .
$$
Indeed the sum is invariant under $d$ since $d$ acts as the identity modulo $[X,d]$. It contains the images of $d-1$ and $d^r-1$, and is invariant under both involutions by the same displacement observation. Their product generates $\langle r\rangle$, so the sum contains $[X,r]=X$. As $s_2$ commutes with $r$ and fixes $[X,d]$ pointwise, it fixes $X$. Now $[X,d]=[X,s_1]$ and the swap $w$ fixes this space pointwise while taking $s_1$ to $s_2$. Therefore $[X,d]\le[W,s_2]\cap X=0$. This contradicts the displayed sum, proving (1).

## 5. Start of the core calculation

Assume $V\nleq K$ and put $A=V\cap K$, $H=\rho(K)\triangleleft\Delta$, $L=\langle A^C\rangle$. We have
$$
                   1\ne H,\qquad [V,H]\le A,\qquad [V,L]\ne1
$$
by the full local hypothesis and the test in §2. In particular $A=U$ or $B$, as $d$ belongs to every nontrivial normal subgroup of $\Delta$ and $[V,d]=U$.

First take $A=B$, and set $L_0=\langle U^C\rangle$. We have $[L_0,K]\le Z$ because $[U,T]\le Z$. Hence $\rho(L_0)\le Z(H)$. We claim $\rho(L)\not\le\Sigma$. Otherwise $[U,L]=1$ and by conjugation $[L_0,L]=1$. It follows that $L_0$ centralizes $A=B$, so $\rho(L_0)=1$ by the pointwise stabilizer calculation. Now $[V,K]\le A$, $[V,L]\le U$ and $[V,L_0]=1$. Apply the test to $K\ge L\ge L_0\ge1$ to obtain $V\le K$, a contradiction.

Thus $[U,L]\ne1$, so $[L_0,A]\ne1$ by conjugation. In particular $\rho(L_0)\ne1$. If $H=\Delta$, we have $\rho(L_0)=\langle d\rangle$. Choose $h\in L_0$ above $d$. Then
$$
                 [P,h]\le P\cap L_0,\qquad [[P,h],K]\le Z.
$$
Here $P\le T\le C$, $L_0\triangleleft C$ and $P\triangleleft T$. On $W$ this fixes $[W,d]$ pointwise by $\rho(K)=\Delta$, contradicting (1). The normal subgroups of $\Delta$ not contained in $\Sigma$ are $\Pi$, the cyclic four, and $\Delta$ itself. The cyclic four cannot contain $\rho(L)$, since that image is generated by involutions and is not contained in $\Sigma$. Thus $H=\Pi$. Normality of $\rho(L)$ in $\Delta$ also gives $\rho(L)=\Pi$, and direct application of $d,w$ to $B$ gives $[B,K]\le Z$ and hence $[L,K]\le Z$. This is precisely the K2 conclusion.

It remains to exclude $A=U$. Now $H\le\Sigma$ and $U\le Z(K)$, so $L=\langle U^C\rangle$ is elementary abelian in $Z(K)$. If $\rho(L)\le\langle d\rangle$, an element $a=v_1+v_2$ has $[a,L]\le Z$ and $[a,K]\le U$. The test through $K\ge L\ge Z$ gives $a\in K$, impossible. As $\rho(L)$ is normal in $\Delta$, it is the entire $\Sigma$. Thus $V$ acts on $L$ by independent transvections with centers $u_1,u_2$.

## 6. Excluding two centers over one point

Continue with $A=U$. Let $Y=\langle V^C\rangle$ and $D_L$ be its action on $L$. As $[Y,K]\le L$, the map
$$
             D_L\longrightarrow\operatorname{GL}(L/Z)
$$
is injective. Indeed a kernel lift in $Y$ acts trivially on $K/L$, $L/Z$, $Z$, hence lies in $K$ by §2 and centralizes $L$. Consequently ranks of displacement on $L$ are preserved by conjugacy of the projected elements in the displayed image.

Write $u=u_1$, $u_2=u+z$. On $L$ we have two transvections
$$
           t_1=1+u\lambda_1,\qquad t_2=1+(u+z)\lambda_2
$$
from $v_1,v_2$, where $\lambda_i$ are the independent sign coordinates of $\rho|_L$. They vanish on $U$. On $L/Z$, $t_1,t_2,t_1t_2$ all act as transvections with the same center $\bar u$. The last one has displacement rank two on $L$.

For $x=u$ or $u+z$, or any $C$-translate, define the binary space
$$
 \Lambda_x=\{\beta\in L^\vee:\ \beta(x)=\beta(z)=0,\quad 1+x\beta\in D_L\}.
$$
Closure under addition follows by multiplication. The two spaces at $u$ and $u+z$ have zero intersection, since a shared nonzero $\beta$ gives a nonidentity product $1+z\beta$ acting trivially modulo $Z$. They are both nonzero and their dimensions are preserved by $C$ since $Y,L$ are normal there.

Choose $x=u^g$ such that $(\lambda_1(x),\lambda_2(x))$ equals $(1,0)$ or $(0,1)$, relabeling to put the nonzero coordinate first. This is possible since these vectors and $z$ span $L$ and the two forms are independent. For any $\beta$ in either $\Lambda_x$ or $\Lambda_{x+z}$ we must have $\beta(u)=0$. Otherwise in the quotient by $Z$ the transvection of form $\beta$ has both cross evaluations one with each of $t_1$ and $t_1t_2$ individually. Two transvections with both evaluations one generate the symmetric group of degree three on their two-dimensional span, fixing the common form kernel pointwise. In particular they are conjugate in the generated group. This would make $t_1$ and $t_1t_2$ conjugate on $L$ itself by injectivity, contradicting the ranks.

It follows that $1+x\beta$ or $1+(x+z)\beta$, as appropriate, fixes $u$. Conjugating $t_1$ by it changes $\lambda_1$ to $\lambda_1+\beta$ since $\lambda_1(x)=1$. Multiplication by $t_1$ gives $1+u\beta$. Hence
$$
                     \Lambda_x+\Lambda_{x+z}\le\Lambda_u.
$$
The dimension on the left is $\dim\Lambda_u+\dim\Lambda_{u+z}$ by transport, strictly too large. This excludes $A=U$ and finishes K2.

## 7. Scope and arithmetic

The centralizer hypotheses consumed in §§2–6 are exactly the full characteristic-two assumptions of [Split](Split.md), together with the central-line condition and full action. No assumption $D=P$ or bound on $D/P$ is used. All conjugate groups and their actions can be assembled by enumeration in the original table. In addition to the bounds in [Split, §6](Split.md), the Frattini quotient may be formed from all maximal masks, and the functions on $\Delta$ use eight bits. Linear forms on $L$ are among $2^{|G|}$ binary assignments. Transvection actions and tests on the quotient use at most $|G|^{|G|}$ maps. The inductions in the series test have length at most the subgroup order after repetitions are removed. The group generation and field identities used here are therefore finite primitive recursive arguments over the table. The two conclusions are restrictions and do not yet give the indexed answer in the residual configurations.
