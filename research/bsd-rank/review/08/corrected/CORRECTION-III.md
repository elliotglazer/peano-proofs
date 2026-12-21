# Volume III, Propositions 28.9 and 28.10

Full records must use base sites. A general affine threshold can have a transverse linear part. For example on $a<|r|<pa$ in two dimensions with base the first coordinate, no finite maximum of base linear forms dominates the second coordinate on the whole shell. The original argument replacing the affine intercept by a multiple of $|r|$ does not control that part.

The new proofs use two base sites $\pm Re$ where the unit vector $e$ defines $r$. Their common profile is $g_R=R|r|$. On the shell all the affine pieces have absolute value bounded by $B|q|$ for a single finite $B$. First choose a truncation $L$ using the explicit tail bound in III 6523–6542. Then take $Ra>BL$. This comparison is fixed before the ordinary limits. The proof uses only the scalar and pressure hypotheses already in the volume.

* For the full cyclic alphabet let $k=\sum k_i$, and write $c,c_R$ for the old and enlarged scalar colengths. The intersection of kernels gives $kg_R\le c_R\le kg_R+c$. Adding the two records and erasing the old tests therefore bounds the old increment below by the integral of $c+kg_R-c_R$. This is nonnegative everywhere and equals $c$ throughout the truncation. The missed integral is bounded by the tail estimate times a finite sum of weights.
* For the integral box the full records alone have pressure $\int(\gamma+m)g_R$. The upper comparison already proved in 28.10 bounds the cost of adjoining these records to the old observations. Subtracting gives a lower bound by the integral of $\gamma\min(h,g_R)+m\min(j,g_R)$. Here $\gamma\ge0$. Only the positive overshoots can contribute to the missing integral, even if some profiles are negative. Starting with one old record gives the matching upper bound by symmetry. The final subtraction with one more origin record is unchanged.

## Source correspondence

The base is the revision 14 volume III. Its LF SHA-256 is 44224ba7ea01973fdb70765ff0ddd423966313f64a1df274324ecec5d8565fc0. The corrected LF SHA-256 is 8c5ae5e254bff8acc383e2fc25c60ee07e81361e754f2544a70838d506eec0e3. The two replacements are inside the original proofs. The front matter, hypotheses, conclusions and order of all 402 labels are unchanged. All new displays are unnumbered. The ordered environment list, section and counter commands, and cross-volume references agree. The original unified diff reproduces the corrected text and reverses exactly.

| Revision 14 TeX lines | Corrected TeX lines |
| --- | --- |
| 1–6747 | 1–6747 |
| 6748–6763 | 6748–6798 |
| 6764–6899 | 6799–6934, adding 35 |
| 6900–6911 | 6935–6966 |
| 6912–26579 | 6967–26634, adding 55 |

Section 28 now occupies 5514–6986. Its inserted text including final LF has SHA-256 d930b503c15d9439eba61abeb38dc805ef212c65417a7ebf07c7612e04031be4. The original insertion digest was cf5bf655170c2d5b00e4f5b016ce555d887392ccb8ae12692a133986e884f2ac. All later section boundaries move by 55. Of 419 outgoing cross-volume references, 44 stay fixed and 375 move by 55. The 777 inbound entries retain their 201 distinct label and number pairs. The accompanying [SHA256SUMS-III](SHA256SUMS-III) uses project-relative paths and UTF-8 normalized to LF.

## Consumers

The original cross-volume indices contain 11 uses of 28.9 and 5 uses of 28.10. The following line numbers are for the original consumers, with the new lines also given for III.

* II 9504 uses the branch rectangle length before the revised comparison. II 12948 and 13014 use the forward record and the diagonal width formula. Both still follow on the given base.
* III 6419 invokes the unchanged shell tail estimate. The use at 6832, now 6867, needs the residue record equivalence. The former appeal to global domination at 6905 is replaced by the explicit truncation at 6935–6966. III 11216 and 16458, now 11271 and 16513, retain the same cell hypotheses and positive-shell residue thresholds.
* VI 16004, 16077 and 16612 recover a record from the positive tests and the holding on the negative side. VI 17755–17756 uses the common projectors. No extra transverse holding is needed.
* XI 28986, 29346, 29651, 29709 and 29793 use residue equivalence, finite interpolation, the shell tail and the same cell costs. XI 32371 and 32395 retain the system of scalar inputs and the piecewise branch saving of 28.10. The two added sites in the proofs are fixed on each numerical list before the ordinary limit, as required there.

The separate finite-list proof in ordinary, lines 1992–2010 and 2122–2131, contains the same global majorization step. For a finite tolerance allocate half to the tail using ordinary 1692 and half to the finite comparison on the chosen two sites. The preceding inequalities then prove the corresponding estimates at that tolerance. This correction changes only volume III.
