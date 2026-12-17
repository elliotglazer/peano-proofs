# Revisions checked after A0

The [version ledger](README.md) identifies the geometric baseline. These entries are additional findings on the following texts, retained separately. The linked [A1 assembly](../../drafts/a1/pl4.tex) has SHA-256 `8ba20e14daf2a828bcb565442f25e46ea285bb6012850e0931fe4992d662ae56`. I checked that each g7, g9 and g11 file named below occurs verbatim in that assembly. Separate arithmetic resource checks are tracked in [the PA record](arithmetic.md).

## P4E-19. Finite changes of basis and the endpoint

- [g7 front](../../drafts/g7/front.tex) `310fee7792cdb033eaf42077486317468f048cf460d2f4d16f4b84e498807f23`
- [g7 numbers](../../drafts/g7/numbers.tex) `55f6fc35c2c8211d744ab459ddd33fcdd88eaf40df443be2c8d8b160dd7cc1e0`
- [g7 assembly](../../drafts/g7/assembly.tex) `2d83cdace5dc960c38a4ebac19a0589288a32f618524a794e881fef318b72c54`

The exact basis test replaces the brief diagonal-pivot description of A0. At degree $j$ take a boundary basis, the cycles lifting a free homology basis and lifts of the boundary basis one degree below. The image basis of one differential is literally the selected boundary basis in the next group. By the two splittings these are unimodular bases and only unit coefficients occur in the paired positions. Conversely such pairs give direct summands of consecutive free groups with isomorphism between them, leaving just the two indicated homology generators. Both inclusions of tests hold simultaneously in all degrees. P4E-04 applies. The CRT construction uses the common-multiple and coprimality invariants before relying on any code for lists of variable length. The reference to the dimension-one endpoint is now to `cl:finite`, the actual calculation at the ball. The face-order, collapse and omitted-block arguments are unchanged. These three passages, including the changed conclusion tests, are consistent with the last section of A1.

## P4E-20. Orientation of the two sorts of product

- [g9 geometry](../../drafts/g9/geometry.tex) `b4e36a34630b466108fa63d67d3b2d358119f826206025f0369c105d847ef07c`
- [g9 page](../../drafts/g9/page.tex) `ceca3cf26258490efe36d1d2cdb13435920b9338a29df62ca715984239f07ee1`
- [g9 charge](../../drafts/g9/charge.tex) `5da1dd81c9e3ccd89367027c440bb3c0a7b367cd110c357dfa5dc735bd62efcb`

**Objection raised on A0.** The order $M$ followed by $I$ at the geometric product bars, A0 lines 2205–2209, has its initial face oriented positively for $\dim M=3$. The description of a product cut by lower and upper arguments at 6805–6825, with $E_M(y,\bar x)$ using $\operatorname{Hom}(x,y)$, can be misread as making that geometric initial face the negative input. This would exchange the two noncommuting action directions.

**Resolution and consumers.** Inserting $-\partial_t$ before an oriented basis of $M$ at the initial end compensates the sign of moving it past three coordinates. Thus in a geometric bar the initial copy of $M$ is the target and the last is reflected source. The algebraic product interval has to be read in reverse order there, as g9 now says. The first generator acts by postcomposition and the second by precomposition. The signed maps into the two seams therefore have opposite boundary orientations at both attachments. The two actions are used on opposite sides in A0 lines 9743–9764 and the statements at 14453–14459 and 17910–17933 cover this order. At an annular part of $O$, by contrast, an increasing radial direction $r$ starting at the puncture followed by positive angular time and the page gives the orientation. The geometric inner end is negative and the outer end positive. For $P=\mathcal C(W_B)$ and $Q=\mathcal C(-W_C)$, reversal of the page thickening on the $C$ side therefore gives precisely
\[
                  P(x,iz)\otimes Q(jz,y).
\]
The argument at 15443–15536, 16805–16852 has this variance. In A1 lines 15902–15908 the two bends use the left adjoint to move a band off the target and the right adjoint to move it off the source, as required. No change to the slope or group equations results. The separate elaboration on the bar-length argument in g9 `charge.tex` 670 ff. uses the fixed-side placement on $U(xa_s,x')$ as in A1 around 9324. This orientation check does not prove the sweep comparison itself.

## P4E-21. A loop of empty angle lifts

- [g10 sew](../../drafts/g10/sew.tex) `b39816e5c16299d6fa6bc18fbc396f14fcc2bcb0de95c3cfe6650f211e66fcf5`
- [g11 sew](../../drafts/g11/sew.tex) `4840f9d8446812cc4fd283540cbd9af86eca8cb15d645b11459e77acaf72f83a`

**Issue.** At a glued patch with boundary, a spatially constant angle loop traverses the edge configurations as well. The short A0 explanation around lines 18406–18422 cannot be justified solely by treating the spatially constant loop on each side as a loop relative to the given edge. I checked the more explicit kernel calculation in g10, then the product-collar and reverse-time corrections in g11 used at A1 lines 18840–18921.

At prescribed trivial edge angle use the empty band of degree $m$ in the depth direction, with angle $m\rho(r)$ where $\rho$ is zero and one on the respective terminal thirds and linear in between. This controls both prescribed product collars. On the old part $mt$ and on the appended band $m\max(\rho(r),t)$ agree across their join. The far end is fixed modulo one. The path starts with the attached band and ends with the empty trivial data, hence gives $c_X:xa\to x$. The reversed depth band has angle $-m\rho(r)$ modulo one. The mate of the corresponding $-m$ path is the inverse path for $m$, because the two paths have fixed equal ends and differ by a relative loop. On components meeting the prescribed boundary its group is $H^0(X,\partial X)=0$ in the topological notation of the angle test. On closed components use reverse loops directly. On the reflected side it is the **reversed time** path for $-m$ that contributes net winding $m$. The cut loop thus has variation $m$ on each component. This also fits the restriction and collar convention of A1 lines 6350–6414, since the displayed angle paths already have product end germs.

Under the stated kernel balance one obtains $P(c_U)(v a)c_W^{-1}$ and $Q(c_W)(v'a)c_D^{-1}$. Applying $Q$ to the former before composition cancels the two $W$ factors at the same edge parameter. Linearity gives $QP(c_U)((Q(v)v')a)c_D^{-1}$. In a product this is conjugation of an identity. Hence the empty class through a finite list of the indicated pastes is fixed under the global empty loop. The recheck concerns that vacuum calculation. The map at the puncture uses the constant zero lift itself, preserved on the nose under boundary coordinate changes. The final comparison does not require every class at every boundary to be fixed by an arbitrary loop of lift choices.

## P4E-22. Scope after A1

The five geometric modules and the number conclusion retain the arguments reviewed in P4E-01–15, with the g7 and g9 amendments above. The g11 changes precede the puncture argument. In checking that application I used only the dimension of the two-class image and the indicated angle, kernel and collar compatibilities. I found no remaining failure of the finite PL, group, homology or geometric puncture comparison in this scope. The independence theorem and the coherent algebraic comparisons have further review obligations. The alternate vertex calculation in P4E-17 stands as a separate argument and is not claimed to have replaced the primary manuscript proof.
