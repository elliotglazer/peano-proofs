# HJ-M07–09. Averaging subgroups and the remaining loop term

These mathematical notes record the alternatives behind [the full polar transfer](../flags.tex) and [the shorter diffuse transfer](../../bridge/short.tex). The initial attempts described here are a reconstruction from the argument and surviving revisions. The equations are computed with a finite list of sites. See [HJ-M06](../PROJECT.md) for the original preprint.

## HJ-M07. What a flag of subgroups can do

An average over a uniform column of $\mathbb Z/e$ takes independent uniform values in the subgroup spanned by its labels. It is tempting to classify a signed moment by this subgroup and treat the observed labels as a probability measure on it. That is unjustified. For example, the Fourier coefficients of a bounded product of many functions need not have bounded total variation. Haar shifts instead give bounded tests $M_L(n)$ for membership of all columns in a fixed $L$. Their inclusion and exclusion weights count generated spans, and there are boundedly many subgroups once the group is fixed.

The first issue was a sparse exceptional site. For $G=L^\perp$ and $R=L\cap G$, repeated labels representing generators of $L/R$ produce subset-sum shifts of full support modulo $G$ after restoring the anchor rectangle. If a required direction occurs only once, that support need not be full. Large $n$ does not fix this. The replacement bound (T5) assumes domination at all exceptional values and cannot be applied with a missing direction. Moreover a bound on the cost per label tuple would give an exponentially growing bound when summed.

The useful flag calculation is in the direction of smaller annihilators. On a separate $t$-site part take the interpolation polynomial in the characters of $L/R$. The finite product of differences of evaluation rules kills a term of low degree in any character. The surviving terms have enough representatives to use the anchor argument (T6). The error here costs $|L/R|^t$, which is harmless because the reserve and remaining sites are chosen **after** $t$. At another interpolation node, at least one nonzero coset has been activated in the shift law. Its support $G'$ is a subgroup strictly containing $G$. Replace a short part of these shifts by Haar on $G'$ at cost $C^{k+1}r\rho_*^{-r}/\sqrt t$, retaining a law on all other sites.

Two conclusions require different treatment of those other sites.

* To recover one common linear functional on all generated spans, one needs to remove the remaining shifts. They may be numerous but all lie in $G'$. In (T1) the offset at the same averaging length can be arbitrary in a much longer prefix. This is exactly the estimate needed for (T10). The averaging estimate is proved by going from long finite groups to short ones. At a failing length an extension gives a residual energy decrease and a lower-order average. The new actions are only required on that smaller subgroup. Going forward instead would require extending a representation after each new subgroup was chosen.
* To rule out a particular bad marked tuple under diffuseness, the goal is zero for **every** choice of old shifts. Freeze these shifts and retain a reserve on which they have no support. The new annihilator is strictly smaller. (DB6) can take the induction hypothesis on the shorter list without removing the frozen shifts, since the base estimate (DB4) survives arbitrary translates on other sites. This gives a much shorter proof for §25. It does not retain the general convergence conclusion of [the full argument](../flags.tex).

## HJ-M08. The missing hypothesis for a quadratic refinement

A polar-isotropic subgroup need only make the restricted refinement additive. For example $Q(x,y)=(xy+y)/3$ as a phase on $\mathbb F_3^2$ has nondegenerate polar pairing and is nonzero on the isotropic line $x=0$. Products with independent linear refinements create a stronger issue. On signed copies of a single refinement one has
\[
   2Q(a)-B(a,a)=\ell(a),\qquad
   2q_K(a)=B_K(a,a)+\ell\Big(\sum_i\epsilon_i a_i\Big)
\]
for an additive $\ell$, by expanding sums. Thus on an isotropic relation with vanishing signed total the restricted $q_K$ has order at most two. This identity does not apply to unrelated linear parts on several types. Even in the single-refinement case it alone does not justify putting all marked slots into the relation. Tests on individual marked positions care about their pairing with the tail as well as the value of their loop phases.

The [explicit binary obstruction](../../bridge-energy/obstruction.md), HE-01–07, gives the indicator defect under unrelated linear parts. Its joint relation admits the subgroup of tuples $((0,y_i))_{i=1}^3$ with $\sum_i y_i=0$, of order nine with three projection sizes three. The comparison $81>27$ is the reverse of the required counting inequality. In the underlying single slots a nonzero cyclic shift acts through a single character at each sample. This pinpoints why the example cannot violate the diffuse result. I replayed the accompanying residue control at the version in [the interface hashes](../checks/interfaces.txt). These observations concern the attempted extension to arbitrary diagonal edits. The final test makes binary edits only.

## HJ-M09. Arithmetic cost of offsets

For the long argument, an expression for a schedule can contain a call to the lower-order bound with an earlier schedule as input. A proof by informal induction over all arbitrary functions would hide the issue of coding these calls in arithmetic. The program-tree formalization following (T1) fixes the original schedule table, then quantifies over **numbers** coding expressions and their evaluation trees. Assuming a given expression is total, appending a call of strictly lower order gives another total expression by the induction hypothesis. The same argument iterates on the number of expressions appended. The bound is a proof of totality in PA. No primitive recursive rate is used.

For the actual diffuse theorem all calls can instead be made on numerical subgroup lists. The tolerance for the base cyclic maximum must be independent of its length. Otherwise the reserve chosen to meet the cyclic bound could itself worsen the required smallness. In (DB6) it depends on the target size and requested accuracy through the interpolation coefficients, before $s$ is chosen. Only the ambient lengths and reserve depend on $s$. That separation is the feature needed for (W11).

