# Involution centralizers in the Thompson group, Baby Monster and Monster

## 1. Claim, named groups and published inputs

For $T=\mathrm{Th},\mathrm B,\mathrm M$ and any automorphism $\alpha$ of
order two, the group $C_T(\alpha)$ has trivial odd core. This is the
assertion at [§15.1, lines 119–183](section.tex#L119-L183). We use
$O(H)=O_{2'}(H)$. The claim for the identity automorphism follows
from simplicity and even order. The comparison with the fixed tables
at positions $23,24,25$ is [the one in lines 86–117](section.tex#L86-L117)
and [Edition §1](Edition.md#1-the-identification-and-the-marks).
All three groups have trivial outer group by column A of Table 1,
pp. viii–ix of J. H. Conway, R. T. Curtis, S. P. Norton, R. A. Parker
and R. A. Wilson, [*ATLAS of Finite Groups*](https://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf),
Clarendon Press, Oxford, 1985. Thus $\alpha$ is conjugation by a unique
involution of the named simple group. In the setting $S=F^*(X)$ of
the proposition, the faithful map into $\operatorname{Aut}(T)$ has
image containing $\operatorname{Inn}(T)$, so these three cases have
$X=S$. This identifies the actual centralizer, including for the full
automorphism group in [Edition §4](Edition.md#L99-L101).

The local statements in M. Aschbacher and G. M. Seitz,
[*On groups with a standard component of known type*](https://doi.org/10.18910/12268),
Osaka J. Math. **13** (1976), 439–482, here called AS, are
[(15.2), (15.3), (15.6)](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=37)
on pp. 474–475. Their proof references [31], [12], [18], respectively,
are marked unpublished on [p. 482](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=45).
We use the following later published local statements for the actual
simple groups. This avoids assuming the unpublished characterizations
or an order formula for hypothetical groups.

* R. A. Wilson, [*Some subgroups of the Thompson group*](https://doi.org/10.1017/S1446788700031335),
  J. Austral. Math. Soc. Ser. A **44** (1988), 17–32,
  [p. 18, first paragraph of §2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6129383746FB3DA1D9E53E653A7AAFB3/S1446788700031335a.pdf/div-class-title-some-subgroups-of-the-thompson-group-div.pdf#page=2).
  The class count and extension by $A_9$ occur before the four-group
  analysis. The note added in proof on the preceding lines concerns
  other simple subgroups.
* J. van Bon, [*On distance-transitive graphs and involutions*](https://doi.org/10.1007/BF01787642),
  Graphs Combin. **7** (1991), 377–394,
  [§3.24, p. 391](https://ir.cwi.nl/pub/2336/2336D.pdf#page=15),
  [§3.25, p. 392](https://ir.cwi.nl/pub/2336/2336D.pdf#page=16)
  and [§3.26, p. 393](https://ir.cwi.nl/pub/2336/2336D.pdf#page=17).
  Use the first class and centralizer statements of the three
  subsections. In particular §3.25 gives all **four** centralizers
  before omitting the nonmaximal one from the graph problem. No
  hypothesis about a graph or maximality enters those statements.
* M. Aschbacher, R. Guralnick and Y. Segev,
  [*Elementary abelian 2-subgroups of Sidki-type in finite groups*](https://doi.org/10.4171/GGD/18),
  Groups Geom. Dyn. **1** (2007), 347–400,
  [p. 364, Lemma 5.1](https://ems.press/content/serial-article-files/29479?nt=1#page=18).
  The first sentence of §5 sets $M=F_1$. The lemma explicitly gives
  both classes in $M$ and the two centralizers, with the first
  quasisimple. Its immediate attribution is to the published GLS
  volume on almost simple $K$-groups. The minimal counterexample
  hypothesis in Lemma 4.21 is absent in Lemma 5.1. The quotient-first
  notation for the second extension agrees with van Bon's description
  of its normal $2$-subgroup and quotient.

These citations are to the journal texts. They supply the published
local descriptions. The argument does not require or claim that the
papers construct the groups independently. I checked the journal
statements against the AS rows,
and the [*ATLAS* corrections index](https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlas.html),
[correction sheets](https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlasmods.pdf)
and [second list](https://brauer.maths.qmul.ac.uk/Atlas/info/fullatlasmods.html)
for the conventions and orders used here. I found no correction
affecting the indicated class counts or factors. In particular the
notation change for $M$ and the replacement presentation do not
change its two centralizers.

## 2. Seven centralizers

Use a subnormal series in which each factor is either a $2$-group
or a nonabelian simple group of even order. An odd normal subgroup
projects trivially into the top factor. It is then an odd normal
subgroup of the next term. Repeating down the series proves vanishing.
One can refine a $2$-group factor by successively taking a central
subgroup of order two in a nontrivial quotient. No extension in
this argument is required to split.

Here are the series, listing the factors from the bottom. A block
$[2^a]$ denotes a section of that order, with no exponent or
commutativity assumption. The labels refer to involutions in $T$.

| $T$ | Class | Successive factors |
| --- | --- | --- |
| $\mathrm{Th}$ | $2A$ | $[2^9], A_9$ |
| $\mathrm B$ | $2A$ | $2,{}^2E_6(2),2$ |
| $\mathrm B$ | $2B$ | $[2^{23}],\mathrm{Co}_2$ |
| $\mathrm B$ | $2C$ | $[2^2],F_4(2),2$ |
| $\mathrm B$ | $2D$ | $[2^9],[2^{16}],D_4(2),2$ |
| $\mathrm M$ | $2A$ | $2,\mathrm B$ |
| $\mathrm M$ | $2B$ | $[2^{25}],\mathrm{Co}_1$ |

For $\mathrm B$, van Bon §3.25 gives a central double cover of
${}^2E_6(2)$ as a normal subgroup of index two at $2A$. At $2C$ use
the normal subgroup
$2^2\times F_4(2)$ of index two. These and the $2B$ row agree
with the *ATLAS* entry for $\mathrm B$, table of maximal local
subgroups, $N(2A),N(2C),N(2B)$, respectively. In these entries
normalizing the cyclic subgroup of order two is centralizing the
involution. At $2D$ keep the last factor of two after
$D_4(2)$. In the *ATLAS* convention $D_4(2)$ is the simple
$\Omega_8^+(2)$, of order $174182400=2^{12}3^5 5^2 7$,
as in the entry headed “Orthogonal group” for $O_8^+(2)$.
The full orthogonal group in that entry has an index-two simple
subgroup. The normal series uses the simple factor whichever
notation is used for the orthogonal group.

The simple factors here are the ordinary simple groups in the
fixed comparison. For the two Conway groups and $\mathrm B$ see
*ATLAS* Table 1. For $D_4(2),F_4(2),{}^2E_6(2)$ use the
entries in the order list at the end of the same book, identifiable
by their respective $2$-parts $2^{12},2^{24},2^{36}$ and their
names. In particular the first Baby Monster row uses the simple
quotient between
the two factors of order two. None of these Lie groups is a
small nonsimple exception. For $\mathrm M$ at $2A$ the involution
generates the full central kernel, since its image in the
centerless simple quotient is central and that kernel has order
two. Hence the quotient onto $\mathrm B$ also retains the
specified involution in the kernel. This proves the claim by the
normal series argument for every possible class.

## 3. Correction at the fourth Baby Monster class

Let $d$ be of class $2D$, put $H=C_{\mathrm B}(d)$ and
$Q=O_2(H)$. The original journal image of
[AS, p. 474, (15.3)(7)](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=37)
has a **subscript** in the first occurrence of $O_2$ and a
**superscript** in the last occurrence. With $d$ denoting their
$\theta$, the last assertion is
$$
                    C_{\mathrm B}(O^2(H))=\langle d\rangle .
$$
Here $O^2(H)$ is the intersection of the normal subgroups of
$2$-power index. It differs from the largest normal $2$-subgroup
$Q$. The earlier reading with $Q$ in this equation was a
transcription error.

In fact the reading with $Q$ is impossible even inside $H$.
Since $\langle d\rangle$ is central in $H$ it lies in $Q$. Thus
$C_{\mathrm B}(Q)\le C_{\mathrm B}(d)=H$, giving
$C_H(Q)=C_{\mathrm B}(Q)$. Choose $P\in\operatorname{Syl}_2(H)$
and $S\in\operatorname{Syl}_2(\mathrm B)$ with $P\le S$.
Then $Q\le P$, so
$$
            1\ne Z(S)\le C_{\mathrm B}(Q)=C_H(Q).
$$
If this centralizer had order two, it would equal $\langle d\rangle$
and give $d\in Z(S)$. Hence $S\le H$. But the $2D$ row in §2
gives $|H|_2=2^{9+16+12+1}=2^{38}$, whereas $|\mathrm B|_2=2^{41}$
by *ATLAS* Table 1 and AS p. 474. This contradiction treats
both proposed ambient groups. The vanishing proof in §2 uses
only the factors and needs neither centralizer assertion.

The affected [section](section.tex#L181-L183) had SHA-256
`b68ee912cd9f50fdb68a3f04a181065f214949bd56ec439fb53612a0f434c134`.
The earlier [Edition §2](Edition.md#L73) at SHA-256
`9bf114ac02a57b1975dbd8eac8464e698becfd228a3bc7f334991eb888ac57f2`
contains the same reading. This correction supersedes it.
The revised section checked here has SHA-256
`315cf0c102eda2d013091ec76bc5e06f80a6ff11f9a3f309742843078eb5f42f`.
Lines 181–183 now use exactly the composition factors of the
fourth row. The conclusion of the proposition and its transport
to the marked automorphism are unchanged. This is a Protocol_A
tracked author check of the three local cases. No additional
computer calculation is used.
