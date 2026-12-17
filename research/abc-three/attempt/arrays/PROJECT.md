# Arithmetic part of the three-level abc investigation

17 December 2026 UTC. The uniform integer target uses \(N=n+2\), \(n\ge0\), positive coprime \(a+b=c\) and \(R=\prod_{p\mid abc}p\). Write \(T_0(x)=x\) and \(T_{j+1}(x)=2^{T_j(x)}\). The [earlier project](../../../abc/PROJECT.md) states the Alpöge benchmark as
\[
               c^{N-1}\le T_3(12N+66)^{N-1}R^N .
\]
A separate goal here is the maximum form \(c^{N-1}\le\max(T_3(CN+C')^{N-1},R^N)\) for explicit absolute integers \(C,C'\), possibly larger than in the benchmark. All working assertions are to be interpreted arithmetically in PA, using the Peano interpretation in the linked articles. The three-level goal remains open in these notes unless a later proof establishes all of its inputs. Only a complete manuscript and author inventory can support a release.

The original starting points are the [published project record](../../../abc/RESEARCH.md), the [four-level manuscript](../../four/abc4.tex), its [linear modulus alternative](../../four/wt-linear-row.md) and the [price comparison](../../../../releases/v1.24.0/erh.tex). Unpublished preprints and software formalizations are sources of ideas. No additional axiom or software result is accepted here as a PA proof.

## Local inventory

* [AR3-D01–04](notes/displacement.md) gives a conditional limitation on low-height interpolation. It records an important correction concerning multiplicity. No inference about arbitrary packet transports is claimed.
* [AR3-F01–05](notes/roots.md) develops a candidate arithmetic encoding and specifies its missing interface.

The working directory is local. There are no external writes from this part of the project. No essential computation is used for AR3-D. Hashes of the inputs read are below. Relative paths in this guide refer to the working layout.

| Input | SHA-256 |
|---|---|
| pe/releases/v1.25.0/abc.tex | `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0` |
| abc-extra/abc4.tex | `6e5fc63fa698171eb2dd30896ecce8964e836ea4ac1319ba7927c9d131c3cfcf` |
| abc-extra/modules/transport.tex | `30ebe6d8529215cee0fdbe00ba3b007138b786830efd49e35e95f55875877d8f` |
| abc-extra/modules/polar.tex | `b709d76354185884f442ecd2b0a1088e7cb6d3eda6d02653169dbcb4ec02add9` |
| abc-extra/modules/gluing.tex | `4cec246f92684b3b3fd1e3839b6227b0e1ccc0159e312a7faefe029360988732` |
| abc-extra/modules/application.tex | `a4136b093492f9fb814cb42793f441ac1055730ee6c4b22f685621d5c4e9f25e` |
| abc-extra/wt-linear-row.md | `c4f5e8b8642a6ed3287b7911eb53a04507605e88c62d8028a313ed43088b9170` |
| pe/research/abc/notes/wt-alpoge.md | `cf3d45940265992c652ef5d496155ad3cd9aa81b4a6d3eac72dc366f891743b3` |
| pe/research/abc/notes/alpoge-criterion.md | `2e1e1160a4c4ccf0c4cf7325cd00c59d0c472df85645a00b7da407ef01a99d96` |
| pe/releases/v1.24.0/erh.tex | `546f1e86c112e5687145559323e3a6dc5e5b4f6db1f9a4b2a72e3d239e2441de` |
| protocol.md | `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75` |

## Conditional manuscripts and supplementary work

The [basic reduction](checks/partial.tex) and [branch reduction](checks/branch.tex) are independent conditional assemblies using [the shared fields module](modules/fields.tex). Each proves its implication from the corresponding obstruction hypothesis in its text. The obstructions remain open. [AR3-B01–04](notes/branches.md) gives the motivation and limitations of the extra columns. The basic assembly includes a finite-range certificate variant. The [author checks](checks/arithmetic.md) concern these arithmetic arguments and the common inputs in those assemblies. Earlier numerical bounds in released articles remain unchanged.

## Cyclotomic calculation and its limits

The later [cyclotomic manuscript](checks/cyclotomic.tex) gives a Laurent family of helpers, exact interpolation at the middle site under explicit polynomial-dependence hypotheses, a permitted choice of positive Witt slots, and a lower bound for a proposed direct ordinary projection. The last calculation concerns a full Laurent identity and a particular legitimate choice of representative shifts. Its [tracked author review](checks/cyclotomic.md) and [hashes](checks/cyclotomic-hashes.txt) supersede the preliminary descriptions of this alternative. The full abc threshold still requires further work. [AR3-A01–05](notes/attempts.md) records other approaches and the precise problems encountered with scaling, higher slots and height charges. The earlier drafts of the projection bound are in [the first draft](drafts/cy-01/projection.tex) and [the corrected ordinary-degree comparison](drafts/cy-02/projection.tex).

The assembly scripts record the original working paths. Each assembled TeX source contains the entire manuscript and bibliography and can be typeset on its own. The mathematical generator for every finite object is in the corresponding argument. None of the assembly scripts or typesetting logs is a proof checker.
