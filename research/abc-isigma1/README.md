# An explicit abc inequality with Σ₁ induction

[Paper](../../releases/abc-isigma1-v1.0.0/abc.pdf) · [TeX](../../releases/abc-isigma1-v1.0.0/abc.tex) · [Claim and application inventory](VERIFICATION.md) · [Research history](RESEARCH.md) · [Checks](CHECKS.md)

20 December 2026 · `abc-isigma1-v1.0.0` · `public-v1.43.0`

Let $a+b=c$ with $a,b$ coprime positive integers. Write $r=\operatorname{rad}(abc)$ and put
$$
 K(N)=2^{2^{2^{2^{168N+590}}}}.
$$
The proposed proof in $I\Sigma_1$ is uniform in $N\ge2$ and the triple. The following locations use the pagination of the released PDF.

| Result | Conclusion |
| --- | --- |
| [Theorem 1.1](../../releases/abc-isigma1-v1.0.0/abc.pdf#page=1) | If $c>K(N)$ then $c^{100N-99}\le r^{100N}$. |
| [Corollary 1.2](../../releases/abc-isigma1-v1.0.0/abc.pdf#page=1) | For the original exponent, $c^{N-1}\le r^N$ already holds above $K(N-\lfloor N/100\rfloor)$. |
| [Corollary 1.3](../../releases/abc-isigma1-v1.0.0/abc.pdf#page=2) | For $u,v>0$ the optimal powered ratio $c^v/r^{v+u}$ and a triple attaining it are given by a primitive recursive search through $K(1+\lceil v/u\rceil)$. |

The [PA paper](../../releases/v1.28.0/abc4.pdf) supplies the original scales. The [Fermat paper](../../releases/flt-isigma1-v1.0.0/flt.pdf) treats $N=3$. For the generalization see the [two eliminations](../../releases/abc-isigma1-v1.0.0/abc.pdf#page=8), [estimate (6)](../../releases/abc-isigma1-v1.0.0/abc.pdf#page=12), [choice of one prime](../../releases/abc-isigma1-v1.0.0/abc.pdf#page=30) and [return to arithmetic](../../releases/abc-isigma1-v1.0.0/abc.pdf#page=32). The [three-exponential problem](../abc-three/followup/README.md) remains open in this project.

**Protocol_A tracked author verification.** See the [scope](PROJECT.md), [findings](FINDINGS.md), [closing review](REVIEW.md), [input digests](INPUTS.sha256) and [release digests](SHA256SUMS). This is an informal mathematical argument. The review of the new paper was performed by the model author. No independent referee report or formal derivation is claimed.
