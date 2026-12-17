# PS-W · Final author read of §§11 and 18

16 December 2026. I read both sections in the assembled TeX and checked the changed proof against its uses. This supplements PS-W00–12 and PS-WF1–5 of `record-covers.md`. The conclusion is limited to those sections and interfaces.

## Version checks

| Text | SHA-256 |
| --- | --- |
| Assembly | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` |
| Earlier PS-W record | `4b0315fa5c8f04b2e1f8ddd4966a76be692745739abe9144f042fef8fb2de442` |
| §11 earlier source | `dd87bb411299213a6184aec847f2bec76243bb5bf44ff621f207c4642fa8864b` |
| §11 earlier section | `c54554552789e239cc6cde2b7aaf6b8897808862535f7d104563bf2d9d8102ce` |
| §11 current source | `34379402ac103d13c2e6107e2994e692e2d8e5077e1d4050dd3f5eb1ba7a460e` |
| §11 current section | `9ef178bc35f017685193b3bd52904f7cfa5b24e3805806dd72c904f7739131ba` |
| §18 source and section, unchanged | `a28afdecc592c8495877fd611d2f8540bdd6f3d8f8df4f29e3a2100c54744026` |

Section hashes start at the section command and end with one LF after the last non-whitespace byte. Both current modules agree with the assembly up to trailing blank lines.

## Revised argument

The only source changes concern PS-W06 in *A disk radius with no high-level height loss*. The marked lift and the deck transformations give every center evaluation over the coefficient field. Simple-root recursion gives the formal evaluation maps before any estimate of convergence on the original cover. Each evaluation matrix is invertible at the center, hence over the formal series ring. In these coordinates the quotient trace-dual element is the characteristic vector of the chosen coordinate. Its pullback selects two entries interchanged by the central involution $\iota$. For the resulting idempotent $e$ the projector $e(1-\iota)/2$ has vanishing two-rowed minors and a nonzero entry. Injectivity from the disk ring transfers the identities and the rank calculation. The invariant part identifies with the base by the chosen section. The complementary idempotents are orthogonal for trace, so the selected trace remains perfect. The argument for the generator, unit square and radius loss therefore applies, including at 2. Formal splitting introduces no new analytic choice in the induction on the coefficient decay predicate.

The clearance $\rho_v$ now has a definition at every place. The complex disk of that radius omits both punctures. Its half-radius circle gives slope $\log D_v+\log 2$. Rechecking PS-W07 and PS-W12 gives the integrated bound $2h(c)+h(c-p)+\ell\log4+\log 2$.

## Applications

I checked the separator use in §9, the split and shared-loop maps in §§10, 15–16, and the gates in §13. Replication applies to the permutation once per coefficient. Positive parameter derivatives cost one common divisor of degree $O_k(1+m)$ and one output map. The rational chart and band bounds in §18 still apply before choosing the high-level frames. The comparison in §§14, 19–20 uses the individual group logarithm in the slope, sums over distinct calls, and holds the coefficient offsets fixed while taking the block limit. The height of a high-level frame never enters the forward budget. I found no unresolved premise in this scope.

