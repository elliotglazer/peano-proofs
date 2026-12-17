# Findings, objections and scope restrictions

[Ledger](ledger.md) · [History](../RESEARCH.md) · [Exact file identities](../SHA256SUMS)

The entries below retain both the rejected arguments and the revisions used by the articles. The project reviews are internal mathematical checks. They are separate from independent peer review.

## PH-F01. A long progression by itself

The original target was a sampler with all sufficiently large lengths usable. A common upper cutoff cannot be taken uniformly inside the limit of one sequence of matrices. In particular the upper bound on the negative spectral loss for a single sequence does not imply it for the minimum of a fixed progression average over all kernels. The independent pilot check HP-12 gives an explicit obstruction to that stronger shortcut. For step s and length L let $D=sL$, take fair labels 0 and 1, and use the phases
\[
 W(u,v)=(-1)^{uv}\exp(-5\pi i/D^2),
 \qquad v(u)=i^u\exp\big(\pi i(3/D-5/(2D^2))\big).
\]
For the count m of sampled ones, the unrotated product is $i^{m^2}$, of mean $(1+i)/2$. The extra phase at $k=sj$ is $\exp(\pi i(3j/L-5(j/L)^2/2))$. This makes the kernel depend on the proposed progression. HP-12 gives a rational upper bound below $-0.51$ for $L\ge1024$. The source record of that internal audit has SHA-256 d146f089c2ca829b0466c9b437249e0752f021ebdbcaf97a69111117b6581ff6. No such shortcut is needed. Versions 01–03 use the simultaneous bad-test construction of §5. PH-V06 checks the selection of every previous r at arbitrarily many increasing L and PH-V09 and PH-V11 check both later uses.

## PH-F02. Spectral obstruction and shared assignments

A nonnegative two-point sampler on all signed tables is impossible by [PH-L02](../notes/loops.md). The handoff’s control also requires one fixed exterior at each test. The pilot proved the signed loss with constant $1/2$ and gave the cutoff strictly above one third. To improve this, imposing arbitrary common entries by identities would sum those entries rather than fixing them. The joint measurement in [the switch revision](../drafts/switches-01.tex) uses actual diagonal matrix units, one law and corrected exact loop means. PH-V02–03 and PH-V08–10 recheck the whole transfer to (S). The same proof with arbitrary finite lists is consumed by (P3). The tester at PH-C01 rejects a missing diagonal-score branch.

## PH-F03. Incorrect group-order gap

In the development of the combined statistic an intermediate estimate proposed a gap $-2/5$ from below on all orders at least five. This fails on $q(x)=2x^2/5$ as shown at [PH-L02](../notes/loops.md). The resulting lower bound for the score would be invalid. The first saved switch proof already uses the correct $-9/20$ and slope 990. The d=4 nonextremal bound uses eighth roots, while orders below four use the identity term. PH-V08 checks the two alternatives including $c_*=0$ and PH-V10 checks the numerical endpoint. PH-C01 tests the counterexample’s exact residue count.

## PH-F04. The omitted scalar normalization in (P1)

HP-01 of the conditional-system review identified that [the initial hierarchy](../drafts/04/hierarchy.tex), d5d8244697f67ccd15a0d76b6f6acd5324bc8016c409e987cd6d9cf11506ab78, assigns a kernel sample to its nearest reference in the construction but does not explicitly multiply the resulting mass by the factor $\mathbb E g^2$ from the joint conversion. A literal unit-mass reading would make (P1) wrong. This is a real normalization issue. [The repaired text](../hierarchy.tex), b4d073279f452f01002f0d8fd0071fddc9490eda5704a6821a5ae2382a336799, scales every such mass by the physical density $a_n$, puts $1-a_n$ on the zero reference and carries $a_n/n$ for the sampler error. The per-test physical comparison still costs $1/n$. The limit has $\sum w_{\mathcal H}\le\delta$ by construction, stronger than the statement’s upper bound one.

Checked again after the change: disjoint-tuple inner products and the square-difference test in (P1)–(P3), limits in (P4)–(P5), positivity of the individual detector mass in (P7), the independent Bessel estimate of total mass in (E3), the nontrivial order argument and the normalization of (B4). The same positive scaling applies to every moment of positive total degree. No adjustment to the amplitudes of individual labels is necessary. PH-C02 gives an explicit exterior-event example detecting the omitted scale.

## PH-F05. Forcing and ordinary flips

HP-02 questioned the description of forcing as measure preserving at the mean calculation for $F^{s,t}$ in the same initial hierarchy. Forcing arbitrary bits to fixed values changes the law to its conditional law, with density given by a normalized indicator. Flips do preserve measure. Root invariance supplies equality of the relevant conditional and unconditional marginal means by disjoint pinning. The revised hierarchy at PH-F04 says this explicitly. The identity with a normalized conditioning event for (P2) and the argument for higher moments in (P6) both use the correct distinction. PH-V12–13 and PH-V15 include this check.

## PH-F06. Positive projection on the binary system

A shortcut would project to finitely many spectral orders and treat the result as a bounded positive variable. The interpolation in §11 supplies all finite moments but no such bound. Another proposal would transfer only polynomial moments to an additive system and then infer the law of the positive conditional expectation. The moment counterexample at [PH-W03](../notes/obstructions.md) rules out the general inference. Moreover repeated logical sites have independent labels, so they cannot be treated as duplicate uses of a fixed label. [PH-L05](../notes/loops.md) checks this directly. These limitations concern a wider proposed route. (P2) uses the bit and translate algebra on the original binary system, and the extremal argument uses the original Boolean f there. No nonlinear additive transfer premise is included.

## PH-F07. Lower-order spaces and unbounded tests

An $L^1$-small marginal defect alone does not control integrals of unbounded projection squares, as witnessed at [PH-W05](../notes/obstructions.md). For (E2) the accepted weight looks only at other charts and has a pointwise cap. The original logical law dominates its weighted projection average. In the subsequent selected-patch argument the cap must instead be applied with an orbit minimum and the balance tolerance chosen after fixing m. PH-V14–15 check the separate arguments. The earlier subgroup and swap alternatives are recorded at PH-W04 and PH-W06 with their scope.

## PH-F08. The fixed-size projection limit

The first downstream draft 388378b3 of the module “Separation on binary edit orbits” passed from the sequence in (E3) directly to the expected energy at a fixed size n. This needs one additional application of the singleton restriction inequality, since (E3) itself is stated only at the increasing sampled sizes. The draft at 999be34e spells out the comparison with each larger logical dimension and cylinder convergence. The complete hashes and recheck through its selected-patch estimate are at PH-V15. No revision of [extreme.tex](../extreme.tex) is needed.

## PH-F09. Coding and build history

Internal requests for precision concerned the passage from coordinatewise estimates to estimates simultaneous in all labels of an input-dependent finite group, and the abbreviated source link in the early pilot. The current binary and integrated drivers include a first-order induction on lengths of lists of tail witnesses and the full handoff revision. The early article used different font and URL commands; the later checked build uses Latin Modern and explicit link text. This did not change the mathematical statements. The combined clipping and spectral estimates were re-read at the final checked input hashes recorded in PH-V00. The scope of the numerical result remains distinct from the later conditional reductions.
