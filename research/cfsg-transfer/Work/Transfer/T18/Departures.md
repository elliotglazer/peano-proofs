# The Huang–Stellmacher–Stroth amalgam

References use [CFSG a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG). Within Quasithin write E for EmptyFaithful, S for E/Stellmacher and N for Recognition/Kleidman/F53Hss36. The case numbers refer to [Selected Departures](https://cfsg.axiommath.ai/CFSG_errata.pdf), pp. 21, 33.

**Common application.** For vertex quotients $S_5,S_3$ and edge $S_0$, E/SzF53Defs 16–34 asks for $|E_0|<64$ when $E_0\le S_0$ is elementary abelian, normal in the first vertex, with two noncentral chief factors of the prescribed shapes. S/Frontier13 20–28, Frontier14 12–14 and Final 12–17 supply the distance dichotomy. E/SzF53DichAsm2 18–48 and SzF53A3 24–27 apply it. The contradiction with $|E_0|\ge64$ in E/F112F53Res 32–51 feeds 15.2.8 and then the implication for rank different from two at E/TopAssemblyFrontier21 1727–1735, 1807–1809.

All three dependencies drop out on row II. [The direct action argument](section.tex#L64) gives the full linear action on four or the full orthogonal action on sixteen for the same distinguished maximal local. This supplies [the second implication](../T18.md#L53) of E/Skeleton 51–57 whenever the order differs from four. The [order-four field test](../T19/Local.md#L38) instead uses Background/Harris/R1/R1PlusHolds 17–23 via E/TopAssemblyFrontier21 1431, 1528–1536. The copied use at GH74/QTGen4/DCopy/Quasithin/EmptyFaithful/TopAssemblyFrontier21D 197–209 is removed by the [sectional-rank restrictions](../T10.md#L230). This last statement concerns only the retained applications.

## Case 24

**Orthogonal section at the adjacent vertex**

Write $b$ for minimum critical distance, $G_x$ for a vertex stabilizer, $Q_x=O_2(G_x)$, $Z_x$ for the join of the elementary centers of its Sylow two-subgroups, and $V_x$ for the join of neighboring $Z$'s. S/Assembly2 19–42 needs only $b\le3$ on the orthogonal branch with commuting critical centers starting on the $S_3$ side. Oddness reduces its negation to $b\ge5$ in S/S35Final 27–34.

For a two-edge path $\beta,l,\delta$ starting on the $S_5$ side, S/S35C1Main 22–28, 50–63 separates $V_\beta\cap V_\delta=Z_l$ from intersection order eight with $|V_\beta|=32$. For the orthogonal section $F/E$ with the fixed-point and normality hypotheses of S/S35Stmt 83–88, $B\le V_\delta$ normalized by $Q_l$ and $[B,O^2(G_\beta)]\le F$ imply $B\le F$. In the order-eight case S/S35ChPlane 104–114 identifies the invariant plane and S/S35G7P 39–81 transports the plane by the same group element as its neighbor and uses vanishing on one translate. In the other case S/S35Stmt2 20–24 and S35Ch2UC 42–62 use the double commutator plane modulo $Z_\delta$ and its index-two centralizer in the edge. S/S35Case1 38–66 and S35Case2 49–96 close the two cases. At $b=3$ the classification proof still allows both modules. It excludes the marked $E_0$ in E/SzF53B3Main2 23–40 and SzF53B3O4Main 140–156. No independent exclusion of the order-64 configuration in dimension five is needed here.

## Case 48

**Natural section at the adjacent vertex**

Let $\delta,\gamma,\alpha'$ end the critical path and $R=[V_\beta,V_{\alpha'}]$. Let $W$ be the join of the $V_x$ reached by two steps from $\beta$ (N/Defs 18–20). Assuming $W\nleq G_\gamma$, N/SevenD 38–42, 129–225 proves $[[Q_\delta,O^2(G_\delta)],R]\le Z_\delta$. It then shows that $G_\gamma$ normalizes $\langle R,Z_\gamma\rangle\le V_{\alpha'}$. Transport to $\delta$ gives $R\le V_\delta$. The natural section in N/SevenE 53–141 now contradicts $W\nleq G_\gamma$. N/EndgameE1 278–290 reduces to five. In N/Assembly 33–55 and EndgameE3 102–224 the original and mirrored paths give two fixed planes sharing a nonzero vector. Distinct block labels are impossible. Equal labels give equal planes and, on lifting, the forbidden $Z_\beta\le V_{\alpha'}$. This proves $b=3$ under the natural hypothesis of S/Assembly2 19–22.

## Case 49

**Orthogonal center on the other side**

The conclusion used at S/Assembly2 59–67 is $b=1$ for the orthogonal center on the $S_5$ side. For odd $b>1$, S/S43BaseE 734–744 and S43OddAssembly 35–53 separate $|V_\beta|=64,128,256$. For the two larger orders S/S43OddThreeC 86–142 handles $b=3$. At $b\ge5$, S/S43OddTwelve 23–54 bounds the fixed-space index on $W_\alpha/Z_\alpha$ by two for a swap and four in the residual case, where $W_\alpha=\langle Z_x:d(x,\alpha)=2\rangle$. S/S43OddChainB 47–91 gives at most one noncentral chief factor. S/S43OddFC 128–146 then gives $[V_\beta,Q_\alpha]\le Z_\alpha$ and forces size 64, avoiding the unsupported order-eight bound. For size 64, S/S43OddCore7 165–215 and S43OddSeven 66–73 handle five and larger odd distances.

At size 64 and distance three, S/S43OddGap7Model 107–115 and S43OddGap7DichB 19–26 use both directions of the neighbor containment $[V_\delta,Q_\delta]\le Q_{\delta'}$. The [finite check](masks.py) concerns S/S43OddGap7FLMain 154–166. Write FL for S/S43OddGap7FL. For each of the seven representatives in FLData 27–34, extend an even-weight five-bit vector by left and right multiplication by $\langle(02),(13)\rangle$ and inversion as in FLMain 69–83. Consistency gives dimensions $2,3,4,2,2,3,2$. Recomputing the 30 point pairs, 11 witness triples and 120 permutation pairs of FLVerB 20–34 and FLVerC 20–26 reproduced all 18 columns. For each binary sum apply FLCode 66–103. Of $2^{18}$ sums, 240 met the two point conditions. The zero conclusion held for 112 and a triple witnessed the alternative for 174, with overlap 46. Flipping bit 252 of column 14, counting from zero, produced 33 failures.

The shared normalizer fact in E/S146E1 57, E/S146E11 128 and H13/L32A519 65 is Background/F7Basic 627–632. Applying the forward inclusion also to the inverse proves it without (4.3).

### Reproducing the finite check

From the directory containing [masks.py](masks.py), with Python 3 and Git, run

```sh
python -B masks.py "$CFSG_REPO"
```

The single argument names a local Git checkout or bare repository of AxiomMath/CFSG. The program reads only the pinned FLData.lean blob and checks its SHA-256 digest before extracting numeric inputs. It requires no Python packages, network access or Lean installation. It reconstructs the orbit spaces and compares every column before testing all coefficient choices and the one-bit control. Its observed output was

```text
Orbit dimensions 2 3 4 2 2 3 2
Columns matched 18/18
Tested 262144 masks, admissible 240
Zero only 66, witness only 128, both 46, failures 0
Column 14 bit 252 flipped, failures 33
```

The computation verifies the fixed binary implication. The deduction of the form hypotheses from the local groups and the subsequent contradiction still rely on the arguments cited above. This check does not run the Lean proof.
