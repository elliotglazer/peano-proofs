# Claim and source inventory

17 December 2026. The scope and trust boundary are in [PROJECT.md](PROJECT.md). This is a component of a research manuscript, with author checks under Protocol A. There is no separate release or claim of formal verification. The elementary supporting arguments are reconstructed in the two components and the shared arithmetic module. No external published theorem or software certificate is required. DG-S1 is a source of techniques only.

## Versions

| ID | Files | SHA-256 |
|---|---|---|
| DG-V1 | [First partial reader and components](drafts/01/SHA256SUMS) | `8f984623ea442742428136d000c23e980e25ff3363f6240a89dfe876281b3af6` |
| DG-V2 | [Final partial reader and components](drafts/02/SHA256SUMS) | `4300413980a8590b9551ee84d2ad20b43b4ca0ba38ce2067825b9b6b6a0a6acc` |
| DG-VP | [projection.tex](projection.tex), both versions | `111f4dd2416bdd3a639907a764a82a2ae45f4975f896f7c3a29cc61d3989d54d` |
| DG-VD | [diagonal.tex](diagonal.tex), both versions | `dc6c22e3a8b7e3b6ef020f520ff6b1130f03d08d4c5045206e4447fe959c26ca` |
| DG-N1 | [Original corner argument](notes/decomposition.md) | `957497dee34e26d996e97d14bcf563ce762ef70f5bca5332d29b4d13341ac8ed` |

## Inputs

* DG-S1, the proposed Hexagon preprint identified and hashed in [PROJECT.md](PROJECT.md). Its text index locates §§5.1–5.5 at lines 2658–2891 and §§6.1–6.3 at 2892–3168. We use the setup and arguments of Lemmas 5.1–5.5 and the two-axis, duplication and matching arguments through Theorem 6.4. The separate-probe consequences correspond to §9.1 beginning at 3749. The tests without stationarity are needed for §§11.2 and 12.2 beginning at 4237 and 4519. All are supplied in the manuscript. In particular the construction at `dg:pieces` is an explicit substitute for infinite decomposition choices.
* DG-S2, [probability tables](../arithmetic/probability.tex), SHA-256 `4520286f0928d8eebed0343a035ec6b186003668b8c2a7194db0e148225f91d7`. This is an internal proof and convention. DG-P1 and DG-P5 check how it is used.
* DG-S3, [compact-coordinate names](../arity/compact.tex), first checked at `0dd30e72a4075c7ffcf91e7d438f35effce2524df98e15cee65cda8bcf1ee479` and rechecked for lines 1–143 at `7a929bb3f024518bb0118f305304597a201cba2816685cfd76f02d742677dcc9`. The only matching required is the passage from the supplied law coordinates to the prefix tables. It is described in DG-P1.
* DG-S4, [environment](../arity/markers.tex), SHA-256 `033851d35779f378c908da0a5e613c5d0c7bf4974172f00d86416e3ef1aba258`. Lines 94–115, 258–274, with the incident application at 470–485. DG-P1 and DG-A check the hypothesis match. The two chapters explicitly take the environment as input. They require no lower bound on incidence to prove their operator claims. The construction of the environment belongs to its own source module.
* DG-S5, [shared preamble](../arity/preamble.tex), SHA-256 `48c18759ac8651165766716ae2f790d87b7e0c0fa32f8d67eb32407dd35e0cbc`. No proof depends on the TeX build.

## Claims

| ID and role | Proof location | Main inputs and consumers |
|---|---|---|
| DG-1. Conditional Hilbert spaces and slices | DG-VP 1–131, `dg:line` | DG-S2–4, DG-P1. Used throughout. |
| DG-2. Conditional copies, restriction and mixed identity | DG-VP 133–254, `dg:disjoint`, `dg:move`, `dg:medial` | DG-1, DG-P2. Used by DG-4,6–8 and DG-A1–3,5. |
| DG-3. Proper-cut products with ambient range | DG-VP 257–319, `dg:leaves` | DG-1, DG-P2. Used by DG-8, DG-A1–2. |
| DG-4. Separate probes including omitted-role test | DG-VP 321–448, `dg:probe`, `dg:probejoined` | DG-1–2, DG-P2. Used by DG-A3. |
| DG-5. Compact supporting spaces and arithmetic selection | DG-VD 11–241, `dg:pieces` | DG-1, DG-S2, DG-P3. Used by DG-6,8–10. |
| DG-6. Transverse disallowance of nonscalar spaces | DG-VD 244–334, `dg:compress` | DG-1–2,5, DG-P4. Used by DG-8, identity also in DG-A1. |
| DG-7. Ordered duplication | DG-VD 336–484, `dg:repeat` | DG-1–2, DG-P4. Used by DG-8 and twice in DG-A1. |
| DG-8. Commutativity | DG-VD 487–562, `dg:commute` | DG-1–3,5–7, DG-P4. Used by DG-9. |
| DG-9. Diagonal form, uniqueness, actions and measurability | DG-VD 564–708, `dg:diag`, `dg:meas` | DG-1,5,8, DG-P5. Used in DG-A1–5. |
| DG-10. Perfect tuples without general diagonalization | DG-VD 710–756, `dg:perfect` | DG-1,5, DG-P5. DG-9 only for the final matching statement in stationary laws. Used in DG-A4–5. |

The [proof checks](checks/proof.md) supply the detailed scope of DG-P. The [consumer checks](checks/applications.md) give DG-A1–5 with the actual input files and hashes. The [finite diagnostics](checks/finite.md) and [findings](FINDINGS.md) include the rejected auxiliary sign rule. The partial reader states its assumption and does not claim the full density theorem.

