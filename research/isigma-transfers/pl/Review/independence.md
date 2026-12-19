# Two independent cycles at the marked four-dimensional puncture

## Claim and scope

Fix the product presentation $P_0$ of [PL4 §31](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L20396), with the actual signed attachments and the empty link with trivial lift. Over the countable algebraic closure $k$ of $\mathbb Q$ of [C, `C:fields`](../C.tex), the two length-zero choices in [D, `D:sewing`](../D.tex), lines 4058–4097, represent nonzero, linearly independent classes. More precisely, for any supplied witnesses at $P_0$,
$$
             a x+b y=d z,\qquad a,b\in k,\quad
             |x|=|y|=(0,0),\quad |z|=(-1,0)
             \quad\Longrightarrow\quad a=b=0 .
$$
This checks `D:interface`(3) in the auxiliary theory used in `C:negative`. The proof uses $\delta=h+q$ to exclude a primitive, with differential of bidegree $(1,0)$ and signs from $h$. A bidegree $(-1,0)$ primitive would in particular be one of total degree $-1$.

Below I trace a *single proposed relation* to the matched scalar ring and give a separate finite test there by dual numbers. The test can depend on the denominators of the relation. The two cycles are fixed before any relation or proposed trace. I use the earlier bar, page and handle lemmas at their stated hypotheses. Relevant checks of those lemmas are [bars §§3–4](bars.md), [free pairs §7](free-pairs.md) and [exceptional §§4–5](exceptional.md). The terminal application also appears in [negative §§2, 10](negative.md).

## 1. The puncture and the direction of comparison

Compare PL4 lines 1956–1982, 7673–7745, 8174–8238, 8272–8321 and 20396–20493 with `C:puncture` and `C:trace`, C lines 2108–2162. In $X=O\cup_Y Z$ the ball $B_*=D_0\times J$ is taken on the $O$ side, $D_0$ a small closed three-ball inside $W_B$ and $J$ interior to its product interval. Keep the end products $P,R_e$ and insert
$$
                   M=(W_B\setminus\operatorname{int}D_0)\times J .
$$
The boundary at issue is $(D_0\times\partial J)\cup(\partial D_0\times J)$ at actual angle $\theta=0$. The exterior attachments and the polygon-zero product are disjoint from the omission. Use the empty indices with trivial lifts at each paste. All empty shifts and bar lengths are zero. Choose the identity on each product for $x$. For $y$ replace only the polygon-zero identity by the paired torus sheet with opposite displacements and the return relative to the intervening strip. This is defined before localizations, with no crossings through old strands. In length zero only the internal differential acts, so these are cycles. In free replacements take lifts up to witnessed boundaries.

Paste the ball identity at this same boundary index. This is a linear operation on the proposed relation. First commute it past the disjoint attachments. In $((P\cup M)\cup R_e)\cup B_*$ the intersection $(P\cup M)\cap B_*$ is the left disk together with the cylindrical side, whose sole rim is on the right. Reassociate there to $((P\cup M)\cup B_*)\cup R_e$, then at the left rim to combine $M,B_*$ along $\partial D_0\times J$. The product comparison and two collar contractions recover the closed presentation with both specified choices unchanged. No injectivity of a general filling map is needed.

Take the product fractions on the closed coend. The zero-width comparison goes **into** the resulting bar. Both designated words already come from its source. By [`D:support`](free-pairs.tex), lines 9–21 and 252–268, pass a proposed primitive back to this source by subtracting a lifted boundary in the quotient by old strings. With maximum total width $M_0$ on the supplied words, at most $(M_0+1)^{11}$ width tuples occur through that stage. The vacuum projections at slots and matches keep the empty objects and the paired insertion (PL4 lines 11293–11307, 18039–18178 and D lines 2941–3046). In the notation of `D:sewing` the right module is $N=P\otimes_{E_{\rm m}}(Q\otimes R_{\rm c})$ with $P$ now denoting the polygon factor. The left input is the empty $k_O$ of $K$. The words give $n_1,n_\tau$ paired with $k_O$, where $\tau$ is the ordinary squared trace on polygon zero. All module tensors below are derived unless called ordinary. Proceed forward to the remaining first-jet fractions, then to the plus projection.

## 2. Checking both signs on these words

Use PL4 lines 2215–2238, 2325–2347, 11880–11923 and 20015–20333 together with C lines 1849–1886 and D lines 3835–3962. The old matches have positive sign on self matches and the external $03$ match, negative on the other external matches. Keep the outgoing sheets $b_i$ with their actual returns. In the independent pant chart $b_i=f+gz$, $z^2=xyw$, and $b_i^2=xyw$. Thus $2fg=0$ and the odd valuation at $x$ excludes $g=0$ in independent leg fractions. This proves that $1,b_i$ is a basis. It does **not** determine the geometric sign. Write
$$
               u=\frac{\prod_i b_i}{\prod_l t_l},\qquad p=(1+u)/2
$$
with $t_l$ the ordinary slot readings. There are two incidences per slot, so $u^2=1$. The commutator with $u$ is locally nilpotent on cohomology by length descent on the incident factors and commutation of the resulting left and right actions. On mixed eigenspaces it is $\pm2$. Thus $p$ is central on cohomology in $F_1$ and $R$, and localization at $p,1-p$ gives a splitting on restriction.

* On $N$, the two product cuts use the words $A,BA^{-1}B^{-1},[A,B]^{-1}$ and their $A,B$ interchange. The commutator traces agree by inversion. With self squares $u_0,v_0$ and commutator trace $d_0$ the readings $u_0d_0,v_0d_0$ multiply to $u_0v_0d_0^2$. The cable gives the paired square by simultaneous reversal. With $T_j$ the polygon squared traces the numerator consequently acts by
  $$
       (T_0T_1T_0)(T_2T_3T_1)(T_2T_0T_3)(T_0T_2)
                           =T_0^4 T_1^2 T_2^3 T_3^2 .
  $$
  The slot lists $(03,06,57,05),(13,23),(14,17,46),(24,25)$ give exactly those powers. Midpoints $8,9$ contribute no extra slot. The multiplicative calculation uses the ordered product placements and still holds with the paired insertion on polygon zero. Thus $p$ retains both classes.
* On $K$ one must compare lifts on closed $Y$. With the outward sign $\sigma$ and the two disjoint bank ramps $r_-,r_+$ in one transverse coordinate, $f_T=\sigma(r_--r_+)$ extends by zero off the slots. Then $f_B=f_T-\sigma$ vanishes at the split tori. The contractions of the two real lifts on a common prism realize the two relative returns. Their difference gives a constant loop of winding $\pm1$. To pass winding $m$ through a fixed paste use the band of angle $m\rho(r)$ with $\rho(r)=\max(0,\min(1,3r-1))$. The contraction $c_X$ has angle $mt$ on the old part and $m\max(\rho(r),t)$ on the band. The outer angle stays zero modulo one. Reflection uses $\rho(1-r)=1-\rho(r)$ and the inverse path. For adjacent kernels the factors $Q(c_W^{-1})$ and $Q(c_W)$ cancel by balance, leaving the same transformation of their composite. Product identities are fixed. This proves $u k_O=k_O$ after the actual pastes without a faithfulness assumption on closed $Y$.

## 3. Recovering a relation on the polygon factor

For a comparison $f:A\to B$ with nonnegative cofiber after the indicated tests, suppose $c$ is a degree-zero cycle and $fc=d z$. In the convention $d(w,v)=(dw+fv,-dv)$ the degree $-1$ cone cycle $(-z,c)$ has a primitive $(w,v)$, giving $c=d(-v)$. For a length-zero inclusion with nonnegative higher layers, take a primitive in the larger complex and consider its highest written positive length. Its image there is a degree $-1$ cycle. Subtract the differential of a lift of a layer primitive and continue to length zero. This is induction on existence of an initial list of successful subtractions, with the supplied length bound. It requires no test for vanishing of all negative cohomology during the induction.

Use PL4 lines 18491–18514, 18570–18625, 19623–19681 and 19900–20013 and D lines 1084–1118, 3597–3626 and 3741–3834. Switch notation as in `D:sewing`. Here $A$ denotes seam 3, $H$ the neighboring pants 0, 1, 2, $a$ the exposed slots 03, 13, 23, $b$ the remaining two cuffs per neighbor and $B$ the sewing on 4, 5, 6, 7. The paths agree on all $b$-bar strings, inserting the unit of $A$ at length zero on the $a$ bars. The first is
$$
        F_0=B\otimes_{C_b} S_H\ \longrightarrow\
        R'=B\otimes_{E_b} R_H\ \longrightarrow\
        R=R_A\otimes_{E_a} R'.
$$
The strict comparison on each proper set of two cuffs applies because $B$ already accepts the full $b$ collars. All slot parameters occur on $R'$, including $a$. Denote ordinary and further first-jet localizations by subscripts $\mathrm o,\mathrm f$. On the corresponding sides multiplication gives
$$
 R'_{\mathrm f}\otimes_{R'_{\mathrm o}} R_{\mathrm o}
       \simeq R_{\mathrm f}\simeq
 R_{\mathrm o}\otimes_{R'_{\mathrm o}}R'_{\mathrm f}.
$$
Indeed place each parameter on the same incident factor for both products. Internal centrality gives length descent of the commutator. The telescope then computes both fractions by the finite geometric sum on each numerator. The same check works for the initial common ordinary denominators. Neighboring actions and the empty unit are retained. In particular the restriction of $K_{\mathrm f}$ is extension of the earlier restriction. Restrict a nonnegative right test to the earlier $R'$ for the page bound. This avoids carrying any upper bound on $h$ past first-jet inversion.

Suppress the final fraction subscripts. For every nonnegative right $F_0$-test $T$, strictness of $F_0\to R'$ preserves nonnegativity and $H^0_\delta$ on induction. Both $K$ and the cofiber of the empty filling over $R'$ have relative bound zero by `D:page`. Hence
$$
 T\otimes_{F_0}K\ge0,\qquad
 H^0_\delta T\hookrightarrow H^0_\delta(T\otimes_{F_0}K)
$$
by the empty filling. For clarity, the minus component of the filling from $F_0$ is already null as a module map. Take $dz_-=k_O^-$ by the sign check. On homogeneous $v\in F_0$ a nullhomotopy is
$$
 H(v)=(-1)^{h(v)}v z_-,\qquad (dH+Hd)(v)=v k_O^- .
$$
This works on the free source, hence survives derived testing. Since $K^+$ splits off on restriction, the same injection and lower bound hold with $K^+$ alone. This explicit formula suffices for the factorization at D lines 3965–3979.

On the other path $F_1=S_A\otimes_{J_a}F_0$ has cohomology basis $1,u$ over $H(F_0)$, since the remaining factors in $u/b_A$ are units there. For $F_0\to F_1^+$ the inverse on cohomology is twice the constant coordinate. For any nonnegative right $F_1$-test $L$, balance with $K^+$ is thus balance of $L^+|_{F_0}$ with $K^+$ over $F_0$. In particular this is the actual change-of-balance equivalence for $N^+$, already supported at $p$.

For $F_1\to F_2=R_A\otimes_{C_a}F_0\to R$ use D lines 338–415, 3768–3807 and 4008–4056. Make the two changes on $A$ (transverse determinants of absolute values $1,2,2$, then full boundary), followed by a full-boundary change on each of the three neighbors. All first jets needed for these steps have been inverted. Only the modules $N^+,K^+$ have been restricted to the **unsplit** intermediate algebras. In each step the local source $U$ is strict over its ordinary base and its change cofiber has relative bound one there. The mixed comparison $V\otimes_U U'\simeq V'$ contracts the regular last factor, with the incident face induced by the collar on all strings. The right $U$-action survives even after common fractions, permitting repeated removal of the last change cofiber in a word. Thus a length $s$ prefix contributes at least $s$ before $[s]$ and the test with $K^+$ preserves this bound. By `D:seam` each step passes the relative lower bound zero to the next and pulls a relation back to length zero. Only at the end identify balance over $R$ with that over $R^+$. Agreement of the two paths gives a primitive of $a n_1+b n_\tau$ in $N^+$, hence in $N$ by the sign calculation and splitting.

## 4. Pullback to scalars and an independent finite specialization

In this paragraph $S_H$ again denotes the three punctured-torus charts of D lines 3628–3739. Let $J_{\rm m}$ have eleven independent match series. Put $V=Q\otimes R_{\rm c}$ and $D_{\rm m}=\operatorname{cofib}(J_{\rm m}\to E_{\rm m})$. Here $P_{\rm f}\ge0$, $V$ has relative bound zero and $D_{\rm m}$ relative bound one over the ordinary base. By `D:ordinary` each layer
$$
   (P_{\rm f}\otimes_{J_{\rm m}}D_{\rm m}^{\otimes_{J_{\rm m}}s}
                    \otimes_{J_{\rm m}}V)[s]
$$
is nonnegative. This also supplies the nonnegative $N^+$ test used in §3. Descend the primitive to length zero and use the cofiber bounds zero and one, respectively, in
$$
  \mathcal A_{\rm f}=(J_P)_{\rm f}\otimes_{J_{\rm m}}(S_H\otimes J_{\rm c})
      \longrightarrow (J_P)_{\rm f}\otimes_{J_{\rm m}}V
      \longrightarrow P_{\rm f}\otimes_{J_{\rm m}}V .
$$
For the second arrow use the intrinsic bound one on the polygon unit cofiber and the relative bound on $V$. No flatness of $P_{\rm f}$ over the eleven variables is required. The two placements come from $1,\tau$ on the left, so we obtain $a+b\tau=0$ in the ordinary matched ring.

Indeed by PL4 lines 2622–2720, 2875–2894, 16067–16077, 16186–16209, 19682–19753 and `C:match` lines 198–244, each triple first has distinct independent $u,v,D$ and
$$
            d^2=D,\qquad z^2-uvz+uv(u+v-2-d)=0 .
$$
The basis is $1,d,z,dz$ at order zero. At every higher order the new dependent coefficients are solved in that order by units $2d_0$ and $2z_0-u_0v_0$. Thus the three charts with the two cable variables are free of rank $4^3$ after ordinary fractions of $J_{\rm m}$. These fractions are flat by finite clearing of denominators. Repetition is made on the opposite factor *after* this test. In the order $03,12,45$ the triples of polygon indices are $(0,1,0),(2,3,1),(2,0,3)$ and the cable takes $0,2$. The discriminant of the second monic equation is $uv((u-4)(v-4)-8+4d)$. Removing $uv$ and taking the product over both signs gives
$$
                     ((u-4)(v-4)-8)^2-16D ,
$$
with constant term $64$ even after repetition. The pants discriminant retains constant term $16$. The pin tests therefore keep the ordinary denominators nonzero. The matched module is free over $(J_P)_{\rm f}$ with the same basis. D's projection onto the all-unit basis coefficient and then the constant Laurent coefficient in positive jets sends $1,\tau$ to $1,T_0$. Taking that coefficient is legitimate even though one cannot evaluate an inverted first jet at zero.

### Finite dual-number test for the particular relation

An alternative detector avoids even a transcendental target. Start **after** descent to the ordinary scalar equality. Use a finite expression for that equality including any denominators which witness equality in a localization. There is no evaluation of the entire rational function field at a point of $k$.

1. Form $\Delta(T_0,T_1,T_2,T_3)$ by multiplying the ordinary denominators occurring in this proof after repetition, all $T_i(T_i-4)$ and the preceding discriminant tests. A joint ordinary denominator on the nine entries is admitted precisely when nonzero at the pin, so its repeated polynomial is nonzero. In particular $u-D$ on row $03$ is inadmissible. The additional terms of PL4 lines 2875–2894 have a negative index and vanish on the regular vacuum coefficients (lines 19657–19681). Include the tests making any derivative inverses valid. The product is nonzero.
2. For $m=\deg\Delta$ there is a tuple $(c_i)$ with entries in $\{3^2,4^2,\ldots,(m+3)^2\}$ at which $\Delta$ is nonzero. Otherwise, univariate interpolation in each of the four variables, successively, makes every coefficient zero. Each list has $m+1$ distinct elements in characteristic zero. This is bounded finite search and polynomial arithmetic.
3. Work over $L=k[\epsilon]/(\epsilon^2)$ and take jet order $n$ at least one and at least every order in the proof. Give the independent series these values modulo $s^{n+1}$.
   $$
        T_0(s)=c_0+\epsilon+s,\qquad
        T_i(s)=c_i+s\quad(1\le i\le3).
   $$
   Use the *same* series at both $03$ occurrences and every other occurrence of each polygon. The four first-jet coefficients are units. At $s=\epsilon=0$ choose a square root $d$ and then a root $z$ of the second monic equation for each row in $k$. For either equation with current residual $\epsilon e$ lift by adding $-\epsilon e$ divided by its derivative at the chosen root, first for $d$ and then for $z$ with $d$ already lifted. For $j=1,\ldots,n$ do the same triangular correction on the $s^j$ residuals, now dividing in $L$ by the respective order-zero derivatives. Their residues are nonzero by $\Delta(c)\ne0$. This finite recurrence satisfies all used coefficient equations. Every required ordinary inverse exists because its constant residue is nonzero. The variable $\epsilon$ is independent of the jet parameter $s$.
4. Read the coefficient variables in $L$ from these series and evaluate the single equality there, forgetting the grading. The result is
   $$
                    0=(a+b c_0)+b\epsilon .
   $$
   The $\epsilon$ coordinate gives $b=0$ and the other gives $a=0$. Equivalently the two outputs of $1,\tau$ form the columns $(1,0),(c_0,1)$ with determinant one.

This is a test on finite arithmetic witnesses. It does not require a choice of roots simultaneously at infinitely many points or a lower bound obtained by strict comparison of dimensions. The simpler all-unit coefficient argument already present in D suffices.

## 5. Application to the exclusion

In `C:negative`, lines 2418–2476, the history $G(K,w,u)$ fixes this initial presentation and its comparison, and a supplied trace gives a finite list ending in a ball. First carry the two cycles and their positive comparison witnesses forward. Fix the nontrivial scalar pair in $k$ and primitive provided **at the ball** by `D:interface`(2). Carry the primitive back along that same list. For example, if $x=f(x')+dv$ and $y=f(y')+dv'$, a primitive $z'$ on the primed side gives $f(z')+a v+b v'$ on the unprimed side. In the other direction subtract $a v+b v'$ from an unprimed primitive and use the indicated injection on this one relation. The two inductions assert existence of finite initial histories with fixed parameters. Neither tests independence. This also handles a list of length zero. The resulting relation at the actual puncture contradicts §4.

The universal exclusion of simultaneous finite certificates precedes restoration of the existential witness by the first-order construction of $G$. The finite detector adds no parameter to the statement being conserved. I find no residual gap in this implication or necessary change to the inspected C and D passages. The free-source nullhomotopy in §3 appears explicitly in D lines 3968–3976 and in [the last projection notes](../D-notes.md). This check does not establish the earlier geometry or bar lemmas independently of their referenced proofs.

## Versions

Line references above use the following files as read on 19 December 2026. SHA-256 covers the file bytes.

| Text | Bytes | SHA-256 |
|---|---:|---|
| [pl4.tex](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex) | 911168 | `73717fffe1804ad89d16212d8a245fcab9a5a37400b8c259a1a33867fd35ac6e` |
| [C.tex](../C.tex) | 116839 | `9a3aa5ac67926c1345b142388a9e0664cc7458ea8fcc0c77189f4ce15b2e55d1` |
| [D.tex](../D.tex) | 170291 | `36be1d79b893ff36aa25a8e0c34ddbcd67adcaefc4074b89905386c9469f6de0` |
| [free-pairs.tex](free-pairs.tex) | 13494 | `8c46c1c07864eabe8859e23a62d909acfbebc84c164e9bbdb2c6a88a114a884b` |
| [D-notes.md](../D-notes.md) | 26754 | `b149c82787b848396234fdeb52068dc0f4461f3917ebdfdd51d4cfaecbc44f57` |
| [bars.md](bars.md) | 23929 | `84a480620146a7c08c6bab1cc9c603c573a931791882e11a3327146a9d27fcfd` |
| [free-pairs.md](free-pairs.md) | 34627 | `01da1d08227a4894700799c32975be25558b69fbe4c9af1a32425a7df1afb30e` |
| [exceptional.md](exceptional.md) | 50433 | `96a1d7e9fb675d148197fae1f99228e809197b06f03379252524cb98648ea8cc` |
| [negative.md](negative.md) | 40596 | `13a3258008726235b282cd2f61eb62027c54d61ba319b38d45bfd9206a2e6201` |
