# Uniformity at the final induction

I checked [§§1–3 and 36](../transfer.tex) and [§6](section.tex) at
`e7840896e74c6f10bdbd4f6178fe159bfa8a225e` on the stated ordinary group inputs. I found no need for
stronger induction or a same-order classification hypothesis. The following details supplement the
[earlier reading](Reading.md).

## An input convention

At lines 152–166 read the second array **after zeroing its unused row**. In
[II](../../../../../releases/cfsg-v2.0.0/cfsg.tex), lines 370–397, the raw remainders for $a=0$ are
unconstrained. For instance on the additive table of order two, rank rows $(2,0),(0,1)$ give an
admissible remainder coding by the coding lemma. Every consulted rank is below the order. Normalization
changes neither the input test nor the output relation. In the converse direction first reaching times
give the required normalized coding.

## One possible induction formula

For the filtered list $L_m$ at lines 652–656 take the primitive recursive test
$$
 P(b,m,j) \iff j\le |L_m|\ \land
 \forall i<j\ \mathrm{ok}\bigl(L_m[i],W(b,L_m[i])\bigr),
$$
unpacking the triple and giving $W$ a default on failed searches. Treat correctness of $b$ as a standing
hypothesis in proving the step. For $j<|L_m|$ at order $n$, truncate the available prefix to the start of the
order-$n$ block. By recoding and transport it gives the assertion for every smaller simple input, including
unbounded codes. The assertion with this universal quantifier is a consequence used in the step. The
induction formula itself remains $\Delta_1$. The four implications yield $C(G)$, possibly by
contradiction, and then $D(b,G)=1$ and a passing $W(b,G)$. The simultaneous marks in the last two cases
at lines 1680–1683 are retained on the same local subgroup or tuple just produced.

For closed computations at lines 504–537 the fixed certified presentations yield a standard parameter
$b_0$. The two correctness statements imply $D(b,X)=D(b_0,X)$ for group inputs with Boolean outputs. This
permits replacing the **test** inside a closed hypothesis. No standardness of $b$ or equality of the two
returned certificates follows. A restriction on the original label still uses
[the parameter bounds](../T30/section.tex), lines 288–306, or a separate mask.

## Scope of the auxiliary steps

* At lines 275–278 use a supplied total bound or a coded list of bounds. Mere pointwise existence of
  bounds given by universal conditions would introduce a collection problem. When an induction needs a
  prefix with witnesses, include the positive witnesses and traces only. Exactness of omissions is
  established separately.
* At lines 421–455 fix $A$ and test uniqueness for all actions of dimension up to the cutoff. Pad bases
  and flags, test maximal steps by quantifying a candidate intermediate basis, and test matching by a
  finite permutation and a tuple of invertible intertwining matrices. This has fixed field block count, so
  lines 727–772 give a numerical test. For $J$ test membership against all maximal left ideal bases the
  same way. A longest independent tuple of members of length at most $\dim A$ spans $J$. No list of all
  left ideals is needed.
* In §6, lines 185–235, vary the elementary abelian group $B$ as well as the transitive family at each $j$.
  Restricting to components of $X$ would miss the diagonal images. In
  [the prime descent](../T21/section.tex), lines 260 ff., vary both $P,M$ for each larger prime before
  selecting one pair.
* For [B5.6](../T20/section.tex), lines 142–147, each simple section of the supplied $X$ needs only an
  affirmative witness in the existential record. In [the embedding minimum](../T22/section.tex), lines
  219–238, first project away $V$. After minimizing $|B|$, use the module from the **new** witness to bound
  the second minimum. A smaller acting group may need a larger module.
* In [the classical involution induction](../T11/section.tex), lines 45–80 and 260–278, nonempty families
  force $3^e<n$ at strict cutoff $n$. A failure at $q=3$ on a permitted table of order $n$ refutes
  unrestricted $A_m$ for every $m>n$. Hence $A_m$ implies $m\le n$ and $B_m$ follows by restricting $B_n$.
  This proves the universally quantified implication inside the failure argument. It never requires an
  induction predicate quantifying over arbitrary $m$.
