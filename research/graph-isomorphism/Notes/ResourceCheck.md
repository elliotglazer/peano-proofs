# The cost of the visible quotients and the size of a phase

With the notation of [the recursion bound](../Sections/G4.tex), the following estimates also suffice.

$$
\begin{aligned}
  \sigma(H,v)&\le 6u(m)-3 &&(H\le\operatorname{Sym}(m),\ m\ge2),\\
  \#\{\text{vertices in one phase forest}\}&\le E_{450017}(N),\\
  \#\{\text{original calls of the phase}\}&\le E_{474971}(N).
\end{aligned}
$$

The last bound also holds for the number of new $\text{Solve}$ calls issued by that phase. Here $u(m)=\lfloor\log_2m\rfloor$, $L(N)=\lceil\log_2(N+2)\rceil$ and $E_i(N)=2^{iL(N)^2}$. These are estimates for the *number* of calls. A total time bound also needs the cost of the local procedures and simulation.

## A valuation estimate

Use the [marked chains](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/MarkedChains.lean#L12-L34) with cutoff $64$. For $k\ge64$,

$$
v_3(k!/2)\ge\left\lfloor\frac k3\right\rfloor+
\left\lfloor\frac k9\right\rfloor\ge\frac{4k-14}9\ge\frac{2k}5,
\qquad
v_5(k!/2)\ge\frac{6k-44}{25}\ge\frac k5.
$$

The second estimate uses $5$ and $25$. Products of the marked indices divide the initial group order, by telescoping along *all* restrictions. Thus even without the two orbit hypotheses the total weight is at most $\tfrac52v_3(|H|)$, and also at most $5v_5(|H|)$. On $r$ letters the former bound is at most $5(r-1)/4$ since $2v_3(r!)$ equals $r$ minus the sum of its ternary digits.

For the hereditary estimate fix an ambient maximum $m_0$. Induct on $m(m_0!+1)+|H|$ for all $m\le m_0$, groups and points together. Erase stationary restrictions. There are at most $m!$ steps, with every mark of degree at most $m$. Hence a bounded list of subsets of $\operatorname{Sym}(m)$ and maps into alternating groups suffices. A chain on a nonfaithful action pushes down to its permutation image, because every marked kernel contains the kernel of that action. For $m<64$ the sum is zero. Degree one is treated separately.

Intransitive actions pass to a smaller degree. For a system of blocks of degree $a$ with block size $b$, the two charges from [the block argument](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/BlockChain.lean#L91-L172) sum to at most $6u(a)+6u(b)-6\le6u(ab)-3$. In a Cartesian action of degree $d^r$ the [component argument](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/CartesianStep.lean#L13-L112) gives

$$
  \tfrac54(r-1)+r(6u(d)-3)\le6u(d^r)-3.
$$

The component actions can vary at different marks. The estimate follows by keeping a chain for every coordinate, counting each mark once and retaining unmarked restrictions in the other chains.

In the affine primitive case $m=p^d$ with $p\ne3$, take $e=\operatorname{ord}_3(p)$ and $t=\lfloor d/e\rfloor$. The linear group contributes at most $t v_3(p^e-1)+v_3(t!)\le2u(m)$. For the first term use $2^{t v_3(p^e-1)}\le (p^e-1)^t\le m$ and for the second use $t\le d\le u(m)$. For $p=3$ use $\operatorname{ord}_5(3)=4$ and $v_5(3^4-1)=1$. The corresponding bound is $t+v_5(t!)\le2t\le d/2$ with $t=\lfloor d/4\rfloor$. Both identities for the contributing factors follow by the binomial expansion at $1$. The translations add nothing for the respective prime. Both resulting weights are at most $5u(m)$, which suffices since a positive chain requires $u(m)\ge6$.

Now suppose the primitive socle $S$ is a product of $r$ nonabelian simple factors and $|S|\le m^2$. Put $u=u(m)$ and $v=v_3(|S|)$. Then

$$
   4^r\le m^2,\qquad 2^{3v}\le 9^v\le m^4<2^{4(u+1)}.
$$

Intersect the chain with $S$ and project it modulo $S$. At a mark $U\to A_k$ the image of $U\cap S$ is either trivial or the entire target. In the latter case charge the intersection chain. In the former, the image of the lower group in $H/S$ is exactly the new kernel. The kernel of the factor action in $H/S$ is soluble by [the socle and outer automorphism arguments](../Sections/G1.tex), so this quotient mark survives on the $r$ positions. The weight is at most

$$
  \tfrac52v+\tfrac54(r-1)
  \le \frac{10}3(u+1)+\frac54(u-1)
  = \frac{55u+25}{12}\le 6u-3
$$

for $u\ge6$. Two minimal normal subgroups give precisely $|S|=m^2$ by regularity. With a unique minimal normal subgroup $S=T^r$, $r>1$, the subdirect case has $|S|\le m^2$ by the absence of singleton diagonals. Proper projections give the Cartesian action by maximality of a point stabilizer. Finally, if $S$ is simple and unique, the first step of a positive chain cannot be a mark. Its kernel would be transitive and nontrivial, contain $S$ and give a nonabelian simple quotient of a soluble group. The first restriction therefore lowers $|H|$. This is the only use of the second coordinate of the induction.

## Which index estimates enter the local charge?

For a terminal row calculation let $m$ be the row size and $q$ the number of rows. Put $B=m^{u(m)}$. For $U\trianglelefteq H\le\operatorname{Sym}(m)$ with $U$ transitive, the product of orders of the nonabelian composition factors of $H/U$ is at most $B$ by [the transitive quotient argument](../Sections/G3.tex).

The distinction between $B$ and $B^2$ can be checked before substituting either into a time bound. Write $X$ for the quotient of $H/U$ by its soluble radical, $E$ for its socle with $s$ simple factors and $P$ for the induced permutation group on the factors. For $s>0$, the product $a(P)$ of the orders of its abelian factors satisfies $a(P)\le 4^{s-1}\le |E|$. Thus $|P|=a(P)b(P)\le |E|b(P)=b(X)\le B$ by solubility of the kernel on factors modulo $E$. This gives the [needed comparison](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/RadicalFreeOrder.lean#L245-L301) directly. The sharper [bound $24^{(s-1)/3}$](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Cited/GMP.lean#L48-L50) is passed as an argument in [the assembly](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Assembly/RadReq.lean#L68-L70) and unused in the [receiving proof](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Assembly/RowReq.lean#L124-L164). For $s=0$ the group $X$ is trivial. Since $|E|\le B$, passing from the preimage of the second radical to its soluble supplement costs at most a second factor of $B$. This explains why the final coset list can require the bound $B^2$.

The [two intermediate indices](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermChainStep.lean#L1141-L1161) already use $m^{1+u(m)}=mB$. The [cost polynomial](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermChain.lean#L883-L912) accommodates both $mB$ and $\max(24!,mB)mB$. Replacing the real upper estimates at their counting arguments is legitimate even though $B$ can be smaller than $\lceil m^{\log_2m}\rceil$. These estimates are external to the instructions. In contrast the [tripling loop](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermCosetFirst.lean#L142-L157) actually computes the least $j$ such that $3^j\ge m^5$. One must keep this ceiling. The floor bound on derived length suffices for correctness, and $3^{5L(N)}\ge m^5$ suffices for the cost.

## Counting without a bound on uncompleted evaluations

There are two separate uses of $N_0=2^{128}$ in the instructions. The [selector](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/Size.lean#L167-L181) tests $s<N_0+1$ while the [direct enumeration](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LayoutAsm.lean#L90-L101) has fuel $N_0!$. The latter is sufficient on the restricted action, of degree $s$, even if the ambient permutation group is much larger. The [continuation test](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/Cases.lean#L45-L73) allows equality in $s^{10}\le N^9$. The row test requires $q^5>N^2$, so equality there is eligible for a fresh call on pairs. These conventions preserve $s/q<N^{3/5}$ in the row case and $q^2\le N^{4/5}$ in the pair case.

Use $N>2^{128}$, $l=L(N)$ and the integers $\rho,Q,h$ of the paper. For a transitive vertex or a threshold orbit of size $s$ set

$$
 P=l(u_{4/3}(s)+\rho+\sigma)+Q,\qquad W=s\,2^{25000P+8h}.
$$

Here $\sigma$ is the maximum on the active points. The upper bound just proved uses the ambient degree, which is at most $N$. The initial product of ratios is at most $N$. Thus the sum of their binary logarithms rounded down is at most $l$, giving $\rho\le2l$ and $Q\le7l^2$. With $u_{4/3}(s)\le3l$ and $\sigma\le6l$ this gives $P\le18l^2$. These estimates persist through initial orbit expansion.

For each class of children write $j$ for its certified decrease in $P$. The following inequalities use the lengths in [the script count](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Paper/ScriptCalls.lean#L172-L229) and [the actual dispatch test](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/GenCase.lean#L179-L228).

* In either class of inherited queries there are at most $2\binom q{64}s\,64!+4q^{128}s+3q^{65}\le9N^{129}\le N^{133}$ branches. Here $j=l$ or $64l$. The first estimate also covers the two possible branches of an intransitive normalization.
* In a product refinement, $j=(r-1)l$, and $2^rr!\le 2^{r(l+1)}\le 2^{4j}$. In enumeration, $j=u(d)l$ and $d^{24953u(d)}\le2^{24953j}$. The latter use of the integer test requires the exclusion of the fallback enumeration by [the primitive group estimate](../Sections/G2.tex).
* In a continuation, $j=u(q)$ and $2q^{65}\le2^{131j}$ since $q<2^{2j}$. The loss comes from the cap at the actual selected interval, with $q\le c\le d$ and $10c'\le9q$.

In all three cases $1\le j\le l^2$ and the multiplicity is at most $2^{24953j}$. By the subdivision rule in [the hierarchy argument](../Sections/G3.tex) no other term of $P$ increases. The exponent drops by at least $25000j-16\ge24953j+4$. For the column class, $j=0$ but $h$ falls by one. The new columns are proper, so a floor reset cannot intervene before the next vertex ([the column case](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Algorithm/PhaseTree.lean#L824-L879)). Even allowing two branches costs at most $2/2^8$ of the parent mass.

Within each branch the domains are disjoint and their total size is at most $s$. An inherited test may give both small and large orbits. Classify each resulting orbit separately. For a large one of size $>3s/4$, every point had an orbit larger than $3s/4$ in the original request, so the visible loss applies to each of its points after restriction. Thus the total child mass is at most half the parent mass for at most eight classes. Every vertex has positive integer mass, so its subtree has at most that many vertices, by addition from the leaves. The initial masses sum to at most $N2^{450000l^2+16}\le E_{450017}(N)$.

To recover the original calls put $Z=E_{450017}(N)$ and $D=E_{24953}(N)$. There are at most $8DZ+1$ branch expansions including the root. A residual orbit chain removes a nonempty orbit each time. This costs at most $N$ decisions, at most one floor reset for each transitive piece, and at most $N+1$ threshold calls including an empty residue. Thus $4(N+1)$ is enough per expansion. The retained vertex and the two possible merged giant calls cost at most three original calls per vertex. The number of original calls is therefore at most

$$
 3Z+4(N+1)(8DZ+1)\le 40(N+1)DZ\le E_{474971}(N).
$$

For fresh $\text{Solve}$ requests replace $3Z$ by $2DZ$, allowing $D$ fresh script requests at either giant step. The same bound holds. Empty requests omitted from the orbit forest are covered by the branch count.

If $E_e$ bounds a local charge, put $b=e+474971$ and $c=11(b+1)$. The phase charge and number of new requests are at most $E_b(N)$. For $M=\lceil N^{9/10}\rceil$ one has $20L(M)\le19l$. Since $400+361\cdot11=4371<4400$, this yields

$$
 E_b(N)\bigl(1+E_c(M)\bigr)\le E_c(N).
$$

This induction is over subtrees of a supplied finite run. For existence one can bound the number of mathematical call occurrences in advance. With initial size $p$ the nine entries of the rank are below $A=100(p+2)^3$. A path has length at most $A^9$. Even before merging calls there are at most $16E_{24953}(p)$ immediate children, by the same counts, including fresh queries. Thus $(1+16E_{24953}(p))^{A^9+1}$ suffices for the occurrence count. Exact answers to completed requests determine the next query. This bound uses no enumeration of counterfactual answers. The [evaluation argument](../Sections/G5.tex) separately constructs traces by $\Sigma_1$ induction over a prefix of the finite list of valid keys.
