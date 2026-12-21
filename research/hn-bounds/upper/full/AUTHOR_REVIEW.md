# The order of six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions

## Author verification for the full revision

The manuscript combines the new planar argument with the remaining results of [the preceding edition](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.40.0/double.tex). The checks below are author checks. The eight reports for the older high-dimensional argument are available in its [original review directory](https://github.com/elliotglazer/peano-proofs/tree/public-v1.40.0/research/hn-exponential/review). Their scope is the earlier edition. No formal verification or independent review of the full revised paper is claimed here.

The upper bound is obtained by a finite construction. No enumeration of the resulting graph was attempted. The logarithm of its order is polynomial in the reciprocal gap. A bound of the form $2^{\operatorname{poly}(e)}$ for a gap of $2^{-e}$ remains open.

## Version and inputs

| Object | SHA-256 |
|---|---|
| Complete TeX, 39-page edition | `3366e46a1882245946c34bae7038e41bad229f3dd65b808847f1a18495ad953f` |
| PDF checked | `3425dc3e98812cc5e4e9891f83b536dd8821ae82eafc486c0ac12a95d03914ca` |
| Full assembler `derive.py` | `3bd4c7a66b4949d931f0119b2f163ce73c824a526eb71f48feef32fbc51c51f3` |
| Full checks `check_full.py` | `0f70a5ff86ea083bfa6a1c62743d6efd200c745b89193a4aca3f727a7188d1cb` |
| Intermediate planar text `blocks.tex` | `cff1047c652333e0fd2dcdfdb2b3f896a4488213750b9a139ee7e2aa5e28116a` |
| Preceding TeX, v1.40.0 | `9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c` |
| Preceding PDF, v1.40.0 | `3038d9ca8af848b53def2d68cb3e3c87886d278aae12a27782802331fbe8e7da` |
| Companion source consulted | `0154a2a2d52a10e30620015c5ab88b7e40242d176bad209f8c53cd1f8e846bf9` |
| Angular bands PDF | `6d1d582652d3a77f04050520bae0bb99127bec47739eab03ffb2f059252ef41e` |
| Integer-sphere lattice PDF, v1.17.0 | `d91077c582579e2fd6d437adb5b95000dcbc122afb11c6fe6b5fa358264bfd44` |
| Quaternion transfer PDF, v1.18.0 | `f8781db2d07ff516ae8ddf13a71e004a7b8cb5bddf41bdb146fc8ea24dd10072` |
| Squarefree rotation PDF, v1.22.0 | `96d24b52e848ac118e5b79d20eb625e08347ee8d825b88c574cc4ec53d89fc6b` |

## Claim checks and findings

**A1. Abstract, Theorem 1 and Corollary 2.** A vertex-minimal obstruction to five colours has chromatic number six. The [lower companion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.44.0/releases/v1.44.0/lower.pdf), Theorem 1, gives 451 unit pairs and at least 84 vertices for any such point set. Its proof and computation are separate. The [angular bands inequality](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/research/history/editions/0bfa426b1d00-bands.pdf), Theorem 1, concerns ordinary area on a square of side 8192 and probability on directions. Dividing its exponent-258999 lower bound by $2^{26}$ gives the required exponent 259025. Thus $m=778259$, $h=20$, $J=4611861940287832064$ and $J+1400m+4=4611861941377394668<2^{63}$. The old exponent 92 appears once, in the historical comparison.

**A2. Scalar tests and selection, Sections 3–5.** Substitution in the moment recurrence leaves the power $B^2-\rho_{j-1}$ of the selected prime. Bounding the prime by $8X^{1/B}$ gives exactly the next loss $\rho_j$. The interpolation estimate for the derivative uses distinct classes modulo the indicated power. The large-prime estimate counts affine changes by their two highest coefficients. The two ranges of the inverse and moment estimates overlap at $t=2^{-52}\log L$. In the line estimate, at most one first index is exceptional. Holding one second index free at each retained valuation exposes disjoint successive packets of 32 digits. A packet has $4\cdot5^{31}$ choices. The binomial moment estimate works from $t=64$. A nonrare parent at threshold $0.51\omega$ passes the rounded test at $0.50\omega$ and its rare child fails at $0.52\omega$, using the same parent rounding. The child law is determined by one bit and that rounded parent. This is why the union bound omits the absolute location of a block. The final search is over rational phases and finite algebraic comparisons.

**A3. Transfer, Sections 6–9.** In reflection parity the final fitting set ranges over all coordinates, independently of the coordinate first fixed. With $n=2^{15}$ and $\delta=197/1000$, the lower bound $2(\delta^2/8-1/(2n))^2-1/n$ exceeds $2^{-16}$. The two rounding errors are charged to disjoint sets. The total multiplier loss is below 0.1972. A direct arc estimate and the interpolation identity justify the continuous comparison including aliases. The second rotations have distinct prime denominators and are denoted by $\mathcal R_u$ to distinguish them from the factors forming the blocks. At most five labels are used for the normalized weights. The two Lipschitz bounds 10100 and 11000 give product costs 71000 and 11000. The final difference $0.999-5.051\cdot0.1972=0.0029428$ exceeds 0.002. Dividing by $49\cdot38$ leaves more than $2^{-20}$. More than half the second rotations suffice, giving the exponent loss 21. No comparison of $1400m$ with $J$ is needed in the final size estimate.

**A4. Consequences of the changed margin, Sections 9.1–9.4.** The sparse construction uses unnormalized edge mass. Taking $K_0=2^{e+27}$ restores the expectation above $64|W|$ and leaves degree at most $8K_0$. A directed edge determines its last prime rotation once the other choices are fixed, so sampling probabilities are at most $2K_0/M_1<1$. The deletion bound leaves a fraction at least $31/(4K_0)>2^{-e-25}$. The common denominator, coefficient bound and squared radicand bound all fit below $H_0$ since their logarithms are bounded respectively by $2^{1300m}$, $2^{1300m}+2^{1400m}$ and $2J\,2^{22}R$. A square-class span of dimension $J$ has at most $2^J$ elements. Consequently both the Cartesian count and the conjugate polynomial bound fit the exponent $J+1400m+4$. For the lower height argument all embeddings of the chosen numerator are distinct and positive. The enclosing full bit grid uses $2J+2800m+10=9223723882754789338<2^{64}$ at the numerical input. The height grid and the bit grid are distinct.

**A5. Corollary 17.** Nonzero Fourier frequencies have coordinate sum zero, while the zero mode contributes $v^tM(0)v$. Thus the displayed finite tests imply periodic agreement at least $g/a$. The improved planar row uses $k\le5$. The second planar row invokes the earlier Theorem 1, with its own $J_0$. It also bounds the first row by $m\le512(3e+1184)$ and $h\le3e+1184$. The three remaining rows were checked by substituting $u=2^e$ in [the quaternion transfer paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.18.0/hopf.pdf), Theorem 15. All these finite searches are uniform in the displayed parameters.

**A6. Corollary 18, Lemmas 19–24.** The highest derivative used in the interpolation cost has order $2m+1=\nu$. The phase count includes a zero at its right endpoint. Its strict upper error of one half therefore puts each prescribed node above $\nu/j_i$, in the direction needed to shrink each affected product factor on the half interval. The midpoint and variation factors are $2$ and $\sqrt{15}$. The [earlier Bessel addendum](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/research/hn-exponential/review/08-revision.md) supplies a finite comparison point, now used in the text. At $t=\max(s,1024\nu^2)$ the bound on the energy is $(512/511)(12261/16384)<3/4$. Hence $|J_\nu(s)|\le1/\sqrt s$ for $s\ge2\nu$. With $D=4\lfloor d/4\rfloor$, this gives $kB=15/16$ at $k=2^{D-6}$. The lattice comparison loses at most $1/(32u)$ at $u=2^{6D^2}$, so its finite monochromatic weight is at least $31/(32u)$. Since $D\ge d-3$, the resulting number of colours exceeds $2^{d-9}$. The order bound follows from $27+\log D<D^2$.

**A7. Theorem 25, Proposition 26 and Section 10.7.** In the first derivative case the product of the discarded tail and the interpolation cost decays at least as $R^{-d/4}$. In the second a single light frequency band controls all directions. The cutoff in dimensions seven and eleven is $2^{1024}$. All twenty rows match the earlier input exactly. The full verification programs below passed. The smaller-graph argument uses the new planar bound at $d=2$ and the same calculations as before in higher dimensions. The six-shell loss is $1269759383943/10^{11}<13$, giving the input $u=4550$ in dimension three. The simplex test in dimension four gives gap $1/3600$. The tangent estimate gives the two-dimensional increment factor $2/\exp(1)<14/19$.

## Reproduction

Run these commands beside the full source, with the pinned planar text in this directory or its parent and the predecessor either named `v1.40.0-double.tex` here or in its original release path in a containing checkout.

```text
python -B -X utf8 derive.py --check
tectonic --untrusted --only-cached --keep-logs --keep-intermediates double.tex
python -B -X utf8 check_full.py --pdf
```

The standalone TeX contains the entire article. The assembler with no argument regenerates the TeX. The check without `--pdf` uses the standard library. The PDF mode uses pypdf and pypdfium2 and expects this edition's pagination. The source hash is stable under line-ending normalization. PDF binaries may vary with compilation timestamps.

The release check found 39 nonempty pages, 197 valid internal destinations counted with multiplicity and 21 distinct external URLs matching the TeX. All pages passed raster margin checks. The title, theorem statements, new table, original twenty-row table, Bessel comparison, Cartesian and algebraic estimates and bibliography received additional visual inspection. There are no overfull or underfull boxes, missing glyphs or unresolved labels. The local Fontconfig installation reported a default configuration notice. Tectonic used the bundled Latin Modern math font.

From the [archived high-dimensional supplement](https://github.com/elliotglazer/peano-proofs/tree/public-v1.40.0/research/hn-exponential) the following checks were rerun under Python 3.12.16. The last argument is the [pinned six-shell data](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/harmonics.json).

```text
python -B notes/rates.py
python -B notes/verify.py
python -B notes/recheck.py
python -I -B review/08-audit.py notes/coefficients.json harmonics.json
```

The arithmetic checks, all 9,608 unit intervals and twenty complete tails passed. The Bernstein calculation used at most nine bisections and no tail subdivision. The power-basis replay used maxima of twelve and four. The last audit also checked all 144 initial polynomial coefficients and five energy inequalities. The six-shell input and the external theorems named in the text are cited mathematical inputs. These calculations do not reconstruct the preceding optimizations, the six-shell certificate's original proof or the lower companion's separate enumeration.

| Numerical input | SHA-256 |
|---|---|
| `notes/coefficients.json` | `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c` |
| `notes/profiles.py` | `7f248eb6f017f08a35242ac127a6198a7a10cdddc50d113437b521fef8b07414` |
| `notes/rates.py` | `c03565a0b49bb12d5baed1968cf661d3ca62f7174cc6fd3b3b0b648fde2610e1` |
| `notes/verify.py` | `ec945995dd02cfd163d5dd7c5a281aa86a63c0d398b94a2d2e36209ada792942` |
| `notes/recheck.py` | `15304dc3938eb53febcff6a6f805807a8ef7be89fa0a49bf558bd09faf659843` |
| `review/08-audit.py` | `e6e0bb0f7426bde42cc7e3273619b93b5296d5467af8a25920f3e06e82785c2f` |
| `harmonics.json` | `f821934d5bdcbc3ad23c4be0e3212cf0d88da4b216a1fd209a2d1ac06b5ad14e` |
