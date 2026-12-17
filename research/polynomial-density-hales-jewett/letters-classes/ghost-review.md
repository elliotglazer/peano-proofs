# Ghost activation with unavailable contacts

17 December 2026. Independent checks LG-01 through LG-10 cover the transfer used with [relations](../letters-root/relations.tex), [coherence](../letters-ray/coherent.tex) and [selection](../letters-orbit/selection.tex). They supplement [LR-01](../letters-root/notes/ghost.md). These checks refer to the proof obligations at those interfaces, including any uses of the original response after introducing a new auxiliary letter. Versioned inputs are in [the source ledger](sources.md).

## LG-01. Negative checks and a discarded alternative

Take $H=\mathbf F_2^2$, $C=\langle(1,0)\rangle$, with
$B((x,y),(u,v))=xv+yu$ over $\mathbf F_2$. On an ordinary graph with prescribed color indicators $J_{ij}$ put
\[
 F_J(h)=(-1)^{a+\sum_i\ell_i(h_i)+\sum_{i<j}J_{ij}B(h_i,h_j)}
\]
with independent uniform linear forms and uniform constant $a$. A fixed exterior gives another such law because it translates the uniform forms and the constant. Permutations and shifts preserve the law. Any two settings have common joint law independent of $J$, by considering their difference. The four corners obtained by changing $h_i$ by $(1,0)$ and $h_j$ by $(0,1)$ recover $(-1)^{J_{ij}}$ by multiplying the four values. Thus a two-reading argument alone cannot change the common color of a link between a shifted site and a block whose letters also vary. This control only concerns deletion and shifts. No assertion that it meets the full frequency constraints is needed.

A possible strategy was to replicate a tested list with the same arbitrary contacts to a fixed set of marks, keeping all replica pairs available. Energy loss on appending one replica decreases on average. But the saturated score can depend on which contact patterns are present. Deleting species that have unavailable links to the next tested list may change it. I did not rely on this strategy. The argument below uses the stronger spectral comparison on fixed masks and takes a separate limit before using any scores.

## LG-02. Exact marginal for one family of coefficients

Write $R$ in this note for a long fresh list of $n$ positions, $P$ for a finite list of marks and $I\subseteq P$ for its active sites at one reading. Reserve the letter $X$ for the old response and $g$ for its scalar. The subgroup $C=C^\perp$ is nonzero and $E=\widehat C$. At prescribed auxiliary letters use a common chart for the extra shifts $v\in C^R$ and $u\in C^I$. Its finite Fourier coefficients are
\[
 c_{r,s}=\mathbb E_{v,u}g(h_R+v,h_I+u)\overline{\chi_r(v)\chi_s(u)}
 \qquad(r\in E^R,\ s\in E^I).
\]
The frozen cells are suppressed. This definition does not use a wave on $R\cup I$. In particular arbitrary unavailable colors within $I$ cause no problem. Define
\[
 W=\sum_{r,s}|c_{r,s}|^2\chi_r(t_R)\chi_s(t_I).
\]
This is the fully averaged product of the conjugate first and translated second $g$ values. Its absolute value is at most the conditional second moment of $g$ over the shifts. Every fixed moment is uniformly bounded by the corresponding doubled moment of $g$.

When the tested positions form a clique of the two available colors, expand $g$ in its $H$ labels there, with all other settings held fixed. Averaging the indicated $C$ shifts pairs labels whose differences lie in $C^\perp=C$. For a label $a$ and difference $u\in C$ at each site, the linear phases are $\pi_C h(u)+\pi_C a(t)$. On an edge the surviving polar is
$\pi_C a_i(u_j)+\pi_C a_j(u_i)$ because $B(C,C)=0$. The resulting wave has the hyperbolic pairing on $E\oplus C$. External shifts can then be averaged without changing these identities. Every old $R$ switch preserves the full shifted table, including a switch within $R_\beta$. Thus $b(\beta)$ can represent this whole set. The old letter in the edge coding remains fixed during each such computation.

## LG-03. The grouped spectral estimate

I checked [the fixed-mask proof](../letters-root/relations.tex) against the one-site formulas in [the atom argument](../letters-poisson/atom.tex), especially the mass normalization and orthogonality when the mask generates a proper subgroup.

For a fixed mask set $J$ and remaining sites $V$, the test $F_a$ averages over the argument on $J$. The corresponding upper bound costs $|E|^{|J|}$ since the summands are nonnegative. For every other reading the hidden bits contribute zero to each remaining argument on $V$. The candidate lists are therefore known even if the other readings share coefficient data with the distinguished one. Their expected lengths have a uniform Markov bound from the total mass $\mathbb E T=\kappa$, with the forcing cost at the prescribed slots. No conditional independence of the coefficient arrays is needed.

The upper bound at the distinguished reading averages over each unrevealed bit, which is uniform on the two possible constant strings in the mask. Hiding has probability $2^{1-|B_u|}$. The masks are disjoint, and the rows $l$ of the list to be predicted lie outside $J$, so no unordered pair is exposed twice. The Fourier multiplier at a coordinate frequency $\theta_l$ is $(1+\chi_{\theta_l}(b_u))/2$. If $\theta_l$ is nontrivial on $F=\langle b_u\rangle$, at least one such multiplier has modulus strictly below one. The finite mask and group give a common strict bound after the hiding probabilities are incorporated. The argument on $V$ still has an independent uniform translation before computing the expected squared prediction. This follows from the sampled $h_V$ independently of the coefficients, flags and extra shifts. The lists on the other readings need only be measurable before the hidden bits are drawn.

For $Q$ among the predicted coordinates, Parseval identifies the low spectrum with $\mathbb E\sum_a(\mathbb E_{v\in F^Q}F_a(z+v))^2$. Replace $z$ by $z+X_{VJ}r_J$ with $r_J$ the fixed label. Average the missing argument on $J$ over the full set of letters there. Now enlarge the sum over all $J$ labels with their own translations. The fixed term agrees with the previous integral, and all added terms are nonnegative before squaring. Grouping by the retained $Q$ labels modulo $F$ increases the sum of squares. For proper nonzero $F$ this is exactly the $C'=F^\perp\subset C$ label. The $C$ average annihilates the cross terms of different $C$ labels and the extra $F$ average gives all $(C')^\perp$ shifts on $Q$. Dropping the remaining averages by Jensen and applying one-reading deletion gives the bound $I_{C'}(|Q|)$. If $F=E$, the prediction keeps the full label on $Q$ because $K=0$. The bound then is $\mathbb E\sum_b (p_b^C)^2$. It tends to zero by the coarse lemma and the uniform moments of total mass. Collapsing the entire $Q$ label in this case would give a nonvanishing mass and spoil the proof.

For a uniformly chosen $q$-subset of a predicted list of size $p$, a frequency nontrivial in at most $p/(2q)$ coordinates is counted with probability at least $1/2$ by the union bound. All others are discounted by $\rho^{p/(2q)}$ with $0<\rho<1$. The total spectral mass is bounded by a constant times the second moment of total mass. First take $q$ large, then $p$ large. The resulting vanishing bound is uniform in the full list size.

## LG-04. Detecting an obstruction with finitely many masks

Select uniformly among violating tuples on the failure event. The subprobability law is exchangeable on the ordinary positions. In any limit of its finite marginals of positive total mass, the group generated by the ordinary columns does not contain the special column at $i$. Indeed every finite prefix already excludes it. For each occurring ordinary column the probability of its appearing at a specified site and at most $t$ times on a length $N$ list containing that site is at most $t/N$. Thus every occurring type repeats infinitely often almost surely. This uses only the numerical finite-marginal table.

On a smallest projected list of readings witnessing failure, omission of row $j$ makes the special column lift to an element of the ordinary subgroup $L$. The subgroup $K$ of attainable changes at $j$ alone is proper. If $K$ is nonzero, realize its generators by disjoint ordinary masks with $F=K$ using repetition and reduction of coefficients modulo $|E|$. If $K=0$, take the special column once and subtract the displayed lift by an ordinary mask. The nonzero coordinate at $j$ generates $F$ and gives the second case of LG-03. The fixed finite data and the columns there can be prescribed on a set of positive mass by countable additivity. For each $p$ the first $p$ other ordinary columns satisfying the resulting prediction is a finite cylinder of at least this mass. This contradicts LG-03 independently of $p$. Finally the heavy lists have bounded expected size at fixed threshold. Truncate their cardinalities before applying the fixed-tuple conclusion. This last step provides every relation needed on the simultaneous heavy lists, including relations involving different settings of the finite marks.

## LG-05. Full deletion for the averaged product

Here the order of limits matters. Keep a finite list $Q$ of positions of the visible chart, including any eventual ordinary positions used for a score, together with $U$ to be discarded. In LG-02 take $P=Q\cup U$. Fix all the cells touching $U$, even links of colors unavailable for the wave. Use the full table of the finitely many settings on $Q$. Vary $n=|R|$ first.

For any fixed threshold $\tau>0$, omit from $W$ the terms of mass $m(r,s)=|c_{r,s}|^2<\tau$. Averaging the squared error over the independent $t_R$ leaves at most $|E|^{|P|}\tau\sum m(r,s)$ by Parseval in $r$ and Cauchy over $s$. Simultaneously at all readings, [the extension lemma](../letters-geometry/relations.tex) says that each retained label gives a label at $R\cup\{i\}$ of mass at least $\tau/4$ for every active $i\in U$ outside an exceptional event of probability tending to zero. Indeed all the other coefficients with this prefix have modulus at most $\sqrt\epsilon$ with $|E|^{|P|}\sqrt\epsilon<\sqrt\tau/2$. By LG-04, any integral relation among the selected $r$, even across different $Q$ settings, holds on every such $i$. Hence
\[
     r\longmapsto\sum_{i\in U\cap I}s_i(t_i)
\]
defines one character on the subgroup generated in $E^R$. Extend to the whole group by adjoining one generator at a time. By duality its value is $r(u_R)$ for a single $u_R\in C^R$. The data determining this choice exclude $t_R$, so the common translation $t_R\mapsto t_R+u_R$ compares the whole truncated table with the one at $t_U=0$. This is equality in law for the truncations on the good event. The error bound applies at both settings and we may let $\tau$ tend to zero. A separate character for each setting would give only individual marginals and would be insufficient here.

## LG-06. The coupling used for the conditional score

Use the translation $v_R$ uniform on $C^R$ in the first response and $v_R+t_R$ in the second, with the same common sampled data. On the finite positions leave the first response unchanged, translating only the active coordinates of the second by $t_I$. Write
$T=\overline{g(X^1)}g(X^2)$. Conditional on the entire data except $v_R$, expanding the partial average gives
\[
 \mathbb E_{v_R}T-W=
 \sum_r\chi_r(t_R)\sum_{s\ne s'}
           \overline{c_{r,s}}\,c_{r,s'}\,\chi_{s'}(t_I).
\]
The squared mean over $t_R$ is at most
\[
 |E|^{2|I|}\sum_r\sum_{s\ne s'} m(r,s)m(r,s').
\]
When at most one suffix per prefix has mass at least $\epsilon$ the double sum is at most $2|E|^{|I|}\epsilon\sum m$. On the exceptional event it is at most $(\sum m)^2$ and this has bounded second moment. The extension lemma therefore gives convergence in squared mean and, by the uniform higher moments, in each fixed finite moment. This argument includes $t_I\ne0$.

At $t_U=0$, every cell touching $U$ agrees across the entire old table used for $T$, including all $v_R$. Thus deletion there is exact. The cross-term estimate on both sides gives joint deletion for the limiting $(X^1,X^2,W)$ tables at $t_U=0$. LG-05 now gives full deletion for $W$ alone.

The cross-term estimate also gives $\mathbb E(T_w\mid W_{\rm table})=W_w$ at the limit for every word $w$. Test first against a bounded continuous function of the full $W$ table computed before sampling $v_R$. Use the uniform higher moments in the limit and uniqueness of the measures on the compact coordinates. Independent choices may then be adjoined. This order avoids letting auxiliary shifts used in the first response leak through the selection data. If $v_i$ were also added on finite marks, at some words $i$ could be inactive and its offset visible to the diagram. Averaging over it after conditioning on the diagram would then require an additional argument. The long-tail-only choice avoids that issue.

## LG-07. A second list for the score

Take the preceding limit simultaneously for all finite visible sizes using one table of compact tests. A visible test $O$ of size $k$ and any marked list $M$ now use $Q=O\cup M$ data from this limit. At every available clique $B$ in $M$ the law on $O\cup B$ is the fresh law even if the fixed exterior includes unavailable contacts between $B$ and other active sites. This follows by LG-05 applied to the complement of $O\cup B$ in the visible set. It applies to the entire table of varying $H\times C$ entries and varying coded edges before evaluating uniform visible inputs. Only after this first limit may $k$ increase. This distinction avoids requiring any relation estimate uniform over all inputs on a growing list.

The lower bound on the expected optimal projected energy of a fresh visible test follows from the lower bound on complete finite tests of sufficient size. Before taking the first limit, take a maximizing projection $V$ on the unmarked clique of size $n+k$. After freezing the long list, the restriction of $V$ is zero or a product with pure first factor. Consequently the optimal energy on each slice dominates the gain $2\Re\langle W,V\rangle-\|V\|^2$ on that slice. Its average over the frozen letters equals the original maximum by orthogonal projection. The gain identity uses the available contacts on this unmarked clique and no uniform label masses on a graph with missing edges. The score is continuous on the fixed finite table because the ray list is finite. Its tails are bounded by those of the total energy through the higher moment bounds. The lower bound therefore passes to each fresh visible law.

## LG-08. Selection and the extra test positions

The [coherence proof](../letters-ray/coherent.tex) constructs the diagram from $W$ only, the raw visible inputs and independent tie choices. For any of its candidate projections $Z$ and any numbered diagram event $D$, LG-06 gives
$\mathbb E1_D\overline T Z=\mathbb E1_D\overline W Z$ by truncation. Jensen similarly bounds $\mathbb E1_D|W|^p$ by $\mathbb E1_D|T|^p$. One can apply these identities before taking the second limit and then pass by uniform higher moments on each fixed finite diagram. This is needed because the conditioning event used for success may have arbitrarily small mass.

The [selection proof](../letters-orbit/selection.tex) tests old responses using new positions $U$ with $t_U=0$. At every fixed word on $M$, including a word with nonzero $t_M$, each response separately is a legal old chart on that $U$ section. Every old auxiliary word is still tested. LG-06 restores all the data for this test. On $U$ the code of the diagram at $M$, with independent label names erased, has the enlarged equalities. A new switch in $U$ commutes with an arrow in $M$ by the joint clique consisting of their one- or two-site tests and their available cross contacts. No other positions have to be joined to this clique. An old switch uses literal identification of the collapsed-color data. The extreme comparison thus preserves each old law separately conditional on the code, and independent uniform namings preserve the same assertion for the numbered diagram. Conditional Hölder gives common bounds for $T$, hence for $W$ and the candidate readings. Neither the joint law of the old pair nor independence of the two old responses is asserted.

The all-active restriction follows from the enlarged equalities of activity and its common positive mean using $T(R')$. Upon further pullback, the tested internal colors are $b(\beta)$, and each tested transversal is either coded or read in the collapsed class. All these edges therefore belong to a single available clique whenever the logical test does. Doubling positions after the homogeneous Ramsey selection gives a transport permutation $P$ with $P^2=P$, since the two partial changes and the whole change use the same logical inputs on one- or two-maps with possibly different frozen exteriors. Clique consistency makes their transports compose. In the case of an old switch literal identification has the same effect. Bijectivity gives $P=1$. In particular no holonomy on a graph of unavailable pairs is being presumed.

## LG-09. Centering after taking an extreme law

In the full constraint family retain the legal old first response, independent of $t$ by a pointwise equality. Keep the second scalar $Y_2$ with the equality
\[
      Y_2(h_i,t_i)=Y_2(h_i+u,t_i-u)
                \qquad(u\in C)
\]
at each active slot, with all other settings fixed. Both equalities are hereditary because the same change at every site of a tested block commutes with arbitrary fixed offsets. Requiring the entire second response to be a legal old chart at every fixed $t$ could fail. The translation $1_{\{\alpha_i=\beta\}}t_i$ depends on the original singleton and thus need not be a fixed offset. Its use at $t_U=0$ in LG-08 occurs before these further restrictions.

On any final component the first marginal is still the old extreme law. Apply the same joint offset and block-length procedure as [the mass restoration proof](../letters-activation/restore.tex), keeping the other coordinates in the charts throughout. Independent uniform $H$ offsets give orthogonal first-response coefficients. The first response ignores $t$, so the random length argument and the lower-order contradiction for its proper support subgroups apply unchanged. One may instead take the compact limit of the full charts along that same restoration procedure. In either form the first scalar has expected label mass $\kappa d^{-n}$ on an $n$-site fresh test.

Average the common one-word value of $\mathbb E\overline{g_1}Y_2$ over independent uniform $h,t$ on such a test. Setting $h'=h+t$ leaves $Y_2$ unchanged as $t$ varies for fixed $h'$. The first factor becomes the projection of $g_1$ onto its $C^n$-invariant part at $h'$. Only labels in $(C^\perp)^n$ contribute. Their total expected mass is $\kappa |C|^{-n}$. Cauchy gives
\[
      |\mathbb E\overline{g_1}Y_2|
          \le \sqrt\kappa\,|C|^{-n/2}\|Y_2\|_2.
\]
The norm of $Y_2$ is fixed on the selected component. Since $C$ is nontrivial the pairing vanishes. Thus any strict positive real pairing with $T$ forces the selected scalar to be nonconstant. The estimate needs no inherited averaging identity in the final extreme law.

## LG-10. Numerical induction

I checked [the order proof](../letters-root/induction.tex) and [the extreme response proof](../letters-root/extreme.tex) against [the compact table rules](../letters-arity/probability.tex) and [its wave inputs](../letters-activation/waves.tex). A single program index with finite execution histories enumerates open excluded boxes at all dimensions. The equalities on finite scalar values are imposed by a countable list of margins on clipped boxes. The roots of unity in a fixed finite matrix are powers of one root of order $l$ determined by the finite residue tables. If the integer polynomial value $P(z)$ is nonzero at a root, the product of the nonzero values over all $l$ roots has absolute value at least one by the first nonzero coefficient of the characteristic polynomial of multiplication by $P$. Thus the lower bound $\max(1,\sum|P_j|)^{1-l}$ is valid even with roots at which $P$ vanishes. This gives a number test for all the relevant ranks. Actual real-valued normalizers of particular laws do not enter the finite chart code.

The failure of the controlled compact inclusion can be tested by one rational closed box meeting the controlled family and disjoint from the constant family. Both feasibility tests use one arithmetical list, with finite alphabets, number of words, ranks and moment orders as numerical inputs. On an extreme decomposition the conditional norm bound can use a larger index. The probability of exceeding $2^h b_D(h)$ is at most $2^{-h^2}$, so a summable tail and finiteness of the remaining moments suffice. The remaining finite maximum is over numbers in the same table. Applying the inclusion to one scalar at a time in a fixed finite joint family gives constancy of all its listed scalar coordinates on almost every component. Old extremality fixes the corresponding old marginal by the section argument. This establishes exactly the independence used for the diagram levels. A countable family is handled on all finite lists, without choosing a new decomposition successively for each level.

In the pin detector, the all-one phase array is a candidate from the trivial group and is distinct from the prescribed one for the nontrivial type by nondegeneracy. Thus $\sum_D p_D=0$, permitting the original unnormalized response coordinates. Under an allowed map all tested intra-block edges have color $b(\beta)$ and the tested block sums give the same labels in the letter and edge phases. All remaining frozen terms contribute fixed phases. This verifies the chart constraints for the extreme response, including arbitrary colors on contacts outside the tested list.

## LG-11. Positive overlap and the reference at the first limit

In [the complete draft at 7381ae30](../letters-activation/drafts/01/ghost.tex), lines 244–328, halve the constant of `pr:large` so that $\mathbb P(\Gamma_k\ge\gamma)\ge2\gamma$. Markov permits an additional loss of at most $\gamma$ for a fixed cap $R_*$. Put $s=|\Lambda|$, $N=|E|^k$, $L=R_*/\tau$. Positivity and the strict threshold give $s\le LN$. The convolution uses counting measure with mass $1/N$ per hit. Thus $\Gamma_k N^3$ is the number of ordered additive quadruples, between $\gamma N^3$ and $s^3$ on the event. With exponent parameter $d$ and $\theta=\gamma/L^3\le1$, R34 Lemma 15.1 applies to the additive group $E^k\times E^k$ to give constants $c_0,C_0$ and a subgroup coset $\mathcal L$ of size at most $C_0LN$ meeting $\Lambda$ on at least $c_0\gamma^{1/3}N$ points. Smaller rational $\eta$ and larger rational $K$ are allowed in these inequalities.

For each fixed bit matrix $X$, the map $(r,y)\mapsto(r,y+Xr)$ is bijective on the ambient group. The partial inverse Fourier transform of $\mathbf1_{\mathcal L}(r,y+Xr)$ thus has squared uniform norm $|\mathcal L|/N$ before normalizing. For each admissible $y$ its $r$-fiber is one coset of the same subgroup. The position of that coset depends affinely on $y$ modulo this subgroup. Restricting $t$ to its annihilator when taking the character sum makes the coset evaluation well defined and the resulting phase has biadditive polar. The normalized overlap is the sum of $f_r(z)$ on the coset divided by $\sqrt{N|\mathcal L|}$. It is at least $\eta\tau/\sqrt K$ there. The expected score is at least $\gamma\eta^2\tau^2/K$ and LG-07 passes this to every visible size. No measurable choice among dimension-dependent families of continuous phases is required. The first successful coset of a finite residue table suffices.

The later lines 382–408 implement LG-09 by projecting the **whole extended chart** onto its old $t=0$ section after each common offset and block average. This commutes with the old operation since the first response ignores $t$ at all slots. The lower-order contradiction therefore applies to its original extreme marginal. The second scalar is kept in that same chart and needs only its hereditary shift equality and finite second moment. This order preserves the joint expectation while imposing uniform projected masses.
