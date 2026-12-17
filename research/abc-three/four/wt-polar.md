# Polarizing Witt polynomials with a lower bound on the sum of capped degrees

17 December 2026 UTC. This is a separate mathematical argument for a quantitative revision of the rational abc proof. It keeps the signs, ordinary Koszul calculation, two specializations, channel masks and testing projection of [assembly 02](../../abc/drafts/assembled-02/abc.tex), SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. All theorem references to that text below are internal inputs proved there. The older paper and its estimates stand as written. Here the aim is to permit a fixed inverse polynomial fraction of unrestricted channels even if the initial ratio of jet order to test degree is much smaller. The proof uses finite algebra only.

## WT-P01. Statement and notation

Keep the integers $s,n,Q,f,q$ and sign matrix $\mathcal A$ of §§4–5 of the paper. In particular $s\ge2$, $Q$ is a power of two, $1\le f\le Q$, $Q^2\mid n$, and the two moment bounds in §5.1 hold. Write $c=10^{-4}$. Fix an integer $b'$ with $10s\le b'\le q/4$. These choices precede the prime $p$. Use the abbreviations
\[
 P=p^{s-1},\qquad B'=b'P,\qquad
 D_0=\lfloor cnqP/2\rfloor,\qquad
 \Psi=\frac{10^{-12} n b'P}{s^2}.
\]
Here $D_0$ is local to this note. Each variable is a Witt vector of length $s$, and the weight of slot $j$ is $p^j$, $0\le j<s$. A channel means one of the $n$ output Witt variables. For a scalar monomial $m$ let $d_i(m)$ be its weight in channel $i$. Define
\[
             \Phi(m)=\sum_{i=1}^n \min(B',d_i(m)).
\]

**Proposition.** For every sufficiently large prime $p$ there is an $\mathbf F_p$-linear map $\mathcal T$ on scalar polynomials of weight at most $D_0$ on $W_s^f$ to polynomials on $W_s^n$, preserving $1$ and the weight grading, with
\[
 (\mathcal T h)(X+\mathcal A Z)
       =\mathcal T\big(h(\,\cdot+Z)\big)(X).
 \tag{1}
\]
Here and throughout, the sum and signed linear maps in arguments are for the Witt additive group and the map on the right acts coefficientwise in $Z$. The output has weight at most $sqP$ in each channel. If $h$ is homogeneous of weight $d\le D_0$, then each monomial $m$ occurring in $\mathcal T h$ has
\[
                     \Phi(m)\ge\min(d,\Psi).
 \tag{2}
\]

The point of (2) is that concentrating a large weight in one channel can only contribute $B'$ there toward the required minimum.

## WT-P02. Masks are unnecessary for the algebra

We recall exactly which freeness statements we use. Write $R$ for the graded dual of $\mathbf F_p[W_s^f]$ with the product dual to Witt addition. By a graded dual we mean the direct sum of the ordinary duals of the finite weight spaces. Given a set $I$ of channels and an integer $q'\ge2$, write $B_I(q')$ for the graded dual on $I$ modulo the ideal of multidegrees in which some channel has weight greater than $sq'P$. Its graded dual thus consists of the polynomials under these separate caps. The transpose of substitution by $\mathcal A_I$, the rows in $I$, followed by this quotient makes $B_I(q')$ an $R$-module. The multiplicative assertion for the transpose uses additivity of the Witt signed sums.

For
\[
 |I^c|\le cn/2,\qquad
 q'\in\{q,q_1,q_2\},\qquad
 q_1=\lfloor b'/(2s)\rfloor,\quad q_2=\lfloor q-b'/s\rfloor,
\]
we will use freeness through weight $\lfloor cnq'P/2\rfloor$, with one generator $1$ in degree zero. In the main application with $I$ the whole set one could also use the full range in §5.2. More generally the same proof gives freeness through any integer $D'$ provided
\[
                |I^c|+D'/(q'P)\le cn .                    \tag{3}
\]
Indeed each channel omitted by the kernel filtration of §5.2 costs at least $q'P$ in the shift. Hence (3) allows at most $cn$ total deletions counting both the original omissions and those in that filtration. In each remaining factor of weight below $P$ complete the independent columns as before. In weight $P$ the ordinary total degree is at most $\lfloor cnq'\rfloor$, where the lemma of §5.1 on the truncated polynomial algebra applies with the same $n$ and the smaller row set. Both specializations of §5.2 act channelwise or on the input generators, so omission of entire output channels leaves those arguments unchanged. The available primes are uniform for all the indicated subsets and caps. The exceptional column determinants and Koszul matrices form finite lists for the fixed choices before $p$, and the specialization arguments then take place over $\mathbf F_p(t)$ at that $p$. This explains the use of (3) even when the subset will be selected by operations on a polynomial over $\mathbf F_p$.

Here are two consequences, including the extension property that will be needed during the construction.

1. A weight-preserving equivariant map through a degree $d$ is dual to a degree-zero $R$-module map into $R$ through $d$. The module identity is required when the total degree on either side of a product is at most $d$. Indeed, pair (1) with coefficient extractions in $Z$ and $X$. The two values are the pairings with the two sides of the module identity, as in §5.2. If the module is free through $D'\ge d$, any such partial map extends to $D'$. Retain its values on the free generators through $d$, choose zero on the higher generators, and extend $R$-linearly through the cutoff. Freeness means that this prescription in each degree is unambiguous. In particular, projecting to the summand generated by $1$ supplies the original polarization on the indicated channels.
2. Suppose $P_0$ of weight $e$ on $I$ has each channel within the cap and is invariant under $X_I\mapsto X_I+\mathcal A_I Z$. It is a functional on $B_I(q')_e$ vanishing on $(R_{>0} B_I(q'))_e$. If $e\le D'$, there is an equivariant map $\mathcal T_{P_0}$ through input weight $D'-e$ raising weight by $e$, with output in the same separate caps and $\mathcal T_{P_0}(1)=P_0$. For its transpose send each free generator of degree $e$ to its value under $P_0$ in $R_0$ and all other generators to zero. Extend $R$-linearly with degree shift $-e$, with negative degrees zero. At degree $e$ this is precisely $P_0$ by its vanishing on the positive products. Pairing as above proves (1) with the shifted gradings, also for coefficients of $Z$ of weight higher than the input degree, since the corresponding shifted map is zero.

All the freeness needed below is in the finite ranges (3). For any disjoint sets $H,I$ an immediate useful formula is
\[
   U(X_H,X_I)
     =\mathcal T_{P_0,Z\to X_I}\big(m_H(X_H-\mathcal A_H Z)\big),
 \tag{4}
\]
for a monomial $m_H$ of weight at most $D'-e$ on $H$. The subtraction is in the Witt group. The output is invariant under simultaneous translation by $\mathcal A_{H\cup I}$, because (1) on $I$ adds $Z'$ to the argument $Z$ and this cancels the shift by $\mathcal A_H Z'$ on $H$. The term with unchanged monomial on $H$ is $m_H P_0$. Every other term has strictly smaller total weight on $H$, with no increase on any individual channel of $H$. This follows from homogeneity of each Witt addition slot in its own old channel and the translation variables, and the identity at zero translation. On taking $P_0=1$, all weight lost on $H$ is gained on $I$.


## WT-P03. Decomposing an invariant on the remaining channels

Let $S$ be a set of channels with $|S|B'<\Psi$. Call $S$ the head and $S^c$ the tail. Put
\[
    B_1=sq_1P,\qquad B_2=sq_2P .
\]
We have $2B'/5\le B_1\le B'/2$, $q_1\ge b'/(3s)$, $q_2\ge 3q/4$ and $2B_1+B_2\le sqP$. For instance $b'\ge10s$ gives $b'/2-s\ge2b'/5$, and $\lceil b'/s\rceil\le b'\le q/4$ gives the second-cap estimate.

Let $P_{\rm tail}$ be homogeneous of weight $e'<\Psi$, invariant for the tail rows of $\mathcal A$, with each channel of weight at most $B'$. We claim that it is a sum of such invariants, each accompanied by a subset $I\subseteq S^c$ on which every channel has weight at most $B_1$ and
\[
           |I^c|\le |S|+e'/B_1\le 4\cdot10^{-12} n/s^2 .
 \tag{5}
\]
The subset is allowed to vary between summands.

For each monomial of the current polynomial let $H$ be the set of tail channels whose weight is greater than $B_1$. Choose a monomial with $|H|$ maximal and then with total weight on $H$ maximal. Keep this $H$ and its exact monomial $m_H$, and take the full coefficient $P_0$ of $m_H$ on $I=S^c\setminus H$. Its separate weights are at most $B_1$, by maximality of $|H|$. Its invariance for $\mathcal A_I$ follows by taking the coefficient of $m_H$ in the translation identity. A source term contributing to that coefficient must have weight on each channel of $H$ at least the specified weight. If it has any additional heavy channel then $|H|$ was not maximal. If translation takes any positive weight from a channel of $H$ then its original total on $H$ was larger, also impossible. With no weight taken, the monomial on those channels is unchanged.

The bound (5) follows from the weight of $H$ and the lower bound on $B_1$. In particular
\[
        |I^c|+\Psi/(q_1P)
          \le (4\cdot10^{-12}/s^2+3\cdot10^{-12}/s)n<cn .
\]
Thus (4) for $m_H$ and $P_0$ with the first cap, $D'=e'$, applies. Subtract this invariant from the current polynomial and keep it as one summand. Its weight on each channel of $H$ is at most the original one there, so every cap $B'$ remains valid. The selected coefficient is removed. Each additional term it introduces has heavy set contained in $H$, and if that set still equals $H$, the weight on it has decreased. Continue by descending $|H|$, then total weight on the heavy set, eliminating all the exact patterns of a tied size and weight one at a time. The argument includes $H=\varnothing$, when $P_0$ itself can be taken as the summand. All steps terminate on finite monomial lists.

## WT-P04. Lifting a head monomial by two polarizations

Suppose $m_S$ is a monomial with weight in $(B',sqP]$ on each channel of $S$, and $P_{\rm tail}$ is one of the summands just obtained, with subset $I$ as in (5). Write
\[
        d=\deg m_S+e'\le D_0,\qquad
        \phi=|S|B'+e'<\Psi ,
\]
where $\deg$ denotes total weight. We construct an invariant under $\mathcal A$ of weight $d$ with all channel weights at most $sqP$, whose part at $\Phi=\phi$ is exactly $m_SP_{\rm tail}$ and whose other terms all have $\Phi>\phi$.

In each head channel split the monomial by taking successive slot factors until their weight first exceeds $B'$. A slot weighs at most $P$, so the product $m_1$ of the first parts has respective weights $t_i\in(B',B'+P]$. Let $m_2$ be the product of all factors remaining. Use (4) with $H=S$, $P_0=1$, and bank $I$ for each of $m_1,m_2$, giving invariants $U_1,U_2$ with respective bank caps $B_1,B_2$. They are independent of the remaining channels. Both applications satisfy (3). Indeed
\[
 \begin{aligned}
    \deg m_1&\le |S|(B'+P)<2\Psi,\\
    \deg m_2&\le D_0\le cnqP/2,\\
    |I^c|+2\Psi/(q_1P)&<cn,\qquad
    |I^c|+D_0/(q_2P)\le (4\cdot10^{-12}/s^2+2c/3)n<cn.
 \end{aligned}
\]
Now take
\[
                    P_{\rm tail}\, U_1 U_2 .               \tag{6}
\]
This is invariant. In a channel of $S$ weight has not increased from $m_S$. In $I$ the total is at most $2B_1+B_2\le sqP$. Elsewhere it is at most $B'$.

For the assertion about $\Phi$, first multiply $P_{\rm tail}$ by $U_1$. In a term of $U_1$ let $h_i$ be the weight removed from the original first-part monomial in channel $i\in S$. All $\sum h_i$ units appear on $I$, where no channel yet exceeds $2B_1\le B'$. The increase of $\Phi$ over $\phi$ is
\[
       \sum_{i\in S}\left(h_i-\max(0,B'-t_i+h_i)\right)
            =\sum_{i\in S}\min(h_i,t_i-B') .
\]
It is strictly positive on every nonprincipal term. Multiplication by any monomial of $U_2$ cannot decrease $\Phi$. If the first term is principal, all heads already exceed $B'$ and each channel on $I$ still has weight at most $B_1<B'$. Every nonprincipal term of $U_2$ contributes positive weight to at least one channel of $I$ and thus strictly increases $\Phi$. Using both principal terms gives precisely $m_SP_{\rm tail}$ at $\Phi=\phi$. This proves the assertion for (6) and by addition for a general $P_{\rm tail}$ as in WT-P03.

## WT-P05. The degree induction

Start in degree zero by preserving $1$. Given the map through degree $d-1$, extend through degree $d\le D_0$ by part 1 of WT-P02 on all channels, cap $sqP$. We correct the image of each degree-$d$ basis monomial separately by adding invariants. Such changes preserve (1) through $d$. Indeed in a homogeneous polynomial of weight $d$ translated in the input, the only degree-$d$ term in the old input is the original polynomial, independent of the translation. Corrections on the left are invariant, and those of lower degree on the right have already been fixed. The corrected map will still extend by the same module argument at the next degree.

In a current image $F$ remove all monomials with $\Phi<\min(d,\Psi)$ in increasing order of $\Phi$. Suppose we are at $\phi$ in this range. Consider a head pattern consisting of the set $S$ of channels with weight greater than $B'$ in a term at $\phi$, together with its exact monomial $m_S$ there. The set is nonempty since $\phi<d$. Take the whole coefficient $P_{\rm tail}$ of $m_S$. Its total weight is $e'=\phi-|S|B'<\Psi$. Any term of the coefficient exceeding $B'$ on another channel would have smaller $\Phi$, already absent. Thus all its channel weights are at most $B'$.

We show that $P_{\rm tail}$ is invariant for $\mathcal A_{S^c}$. Fix any positive weight $r\le e'$ in the translation variable $Z$ in (1). Look at any output monomial with the prescribed $m_S$ and tail weight $e'-r$ under the separate cap $B'$. Its $\Phi$ is $\phi-r$. On the right the terms of this weight in $Z$ come from images of input weight $d-r$. By induction they have $\Phi\ge\min(d-r,\Psi)>\phi-r$, so the coefficient is zero. On the left every contributing monomial of $F$ must have lost total channel weight $r$, with no channel gaining weight. Hence its original $\Phi$ is at most $\phi$. If any weight was taken from the head, or if a tail channel originally exceeded $B'$, the decrease of the capped sum is strictly less than $r$. This would force original $\Phi<\phi$, already absent. In every remaining term the head monomial is unchanged and only the tail was translated. Thus the entire translated coefficient at positive $Z$-weight $r$ is zero. Translation of the tail cannot increase its channel weights, so this tested all output monomials. This argument uses every positive coefficient weight, including those invisible to ordinary first derivatives in characteristic $p$.

Apply WT-P03 and WT-P04 to subtract an invariant with part $m_S P_{\rm tail}$ at $\phi$, with all remaining terms of larger $\Phi$. This kills that exact pattern without changing another at $\phi$ or any earlier term. After the finite list at each $\phi$ and the finite list of $\phi$ have been exhausted, (2) holds. The induction on degree proves WT-P01.


## WT-P06. The decoder with more unrestricted channels

Take positive $\gamma,\rho$ with $\rho\gamma\le1/4$. Assume
\[
   b'=\lfloor\rho\gamma q\rfloor\ge 10s,\qquad
   \gamma nq\le T,\qquad C_* T\le cnq/2 .
\]
These conditions hold in the application as soon as $q$ is sufficiently large, $\gamma=c/(4C_*)$, and $\gamma nq\le T\le2\gamma nq$. Keep the notation of §§4–5 except that we use
\[
                \beta=10^{-13}/s^2,\qquad
                a=\beta\rho\gamma/4 .
\]
The packet dimension estimate of §5.4 uses this new $a$. The number $\beta$ only enters when counting unrestricted positions. Other occurrences of both parameters in subsequent cost estimates must use their respective new values.

At the prime $p$ of the polynomial certificate apply WT-P01 entrywise to $G$. The input has weight at most $C_*TP\le D_0$ since weights are integral. Put $y_i=\mathcal A z_i$ at every label. On the left side of the desired decoding identity pair with $S_1$ at the target and $D_i$ at a helper. By (1) the resulting polynomial matrix in the increments at $y_i$ is the image under $\mathcal T$ of $G(\,\cdot+z_i)S_1$ or $G(\,\cdot+z_i)D_i$ respectively. These input polynomials consist of the required constant matrix and terms of weight $d>\rho TP$. Since $\Psi\le\rho TP$, the errors after applying $\mathcal T$ all have $\Phi\ge\Psi$.

Use the same masks, projection $\pi$, output tuple $\delta$, and normal-form substitution as in §5.5. More explicitly put $(\mathcal T G)$ on the $n$ central entries of $N(\delta_j^{-1}L_j)$ for independent normal forms $L_j$. At $L_j=N(\iota(y_{ij})\delta_j\Delta_j)$ this gives $y_{ij}$ plus the central Witt increment of $\Delta_j$ by the normal-form action and centrality. Thus the asserted lower bound on $\Phi$ holds for the errors as polynomials in $\Delta_j$, taking $d_j$ to be the sum of increment weights in that mask. Multiplication by any testing monomial for $\pi^{\otimes n}$ evaluated on these translated normal forms cannot lower any channel weight of an error monomial.

The testing products remain in the separate step-degree caps $L_0qP$, $L_0=4s^2$, because the output weight bound $sqP$ is unchanged. A functional in an ordinary good position uses only increment extractions through $aqP$. In each of at most $\beta n$ unrestricted positions it is a combination of all the extractions at that center through increment weight $L_0qP$ by §5.5. The corresponding product extractions satisfy
\[
 \begin{aligned}
       \Phi&\le n a qP+\beta n B'\\
           &\le \tfrac32\beta n b'P
            <\Psi ,
 \end{aligned}
\]
since $\rho\gamma q<b'+1\le2b'$. They kill every error term. At the target the remaining term is the testing monomial times $I_d$, and at each helper it is zero. Thus the same map defined by the testing products satisfies both identities of the decoder lemma, with this larger permitted fraction $\beta$.

All constructions use the same $p$ for every polynomial and every label. The lifts of free generators, finite invariant decompositions, ordered monomial eliminations and the choices on input monomial bases involve finite lists over $\mathbf F_p$. The integer weight bounds supply the loop indices, with comparisons to $\Psi$ performed by clearing denominators. In WT-P03 the number of exact patterns at a fixed pair of indices is bounded by the list of monomials of degree at most $e'$ in the tail, and the analogous bound in WT-P05 uses degree $d$. These are number inductions, uniform in $s,n,q,b'$ and then in $p$. No fixed upper bound on the number of algebraic corrections or an assertion of independence of those corrections from $p$ is required.

This proves the improved polarization and its decoder application. The implications for a specific height bound require the separate transport and arithmetic cost checks.

