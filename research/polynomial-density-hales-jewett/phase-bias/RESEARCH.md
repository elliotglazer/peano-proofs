# Research guide · R38 finite phase sections

[Project scope](PROJECT.md) · [Claims, issues, applications and checks](RECORD.md) · [Manifest](SHA256SUMS)

The original route starts with a sharp lower bound on the real part for phases normalized to one at zero. It leads to an isolated circle boundary and stability of positive kernels. A separate question about the higher moments of a Walsh projection arose from the fourth moment obstruction to attaining the quadratic count at unequal densities. Both topics have finite proofs here. The step from phases to a simultaneous conclusion about exchangeable kernels uses the other project chapters as recorded in PB-04 through PB-09.

## Mathematical development

1. [Disk calculation and subgroup tests](notes/route.md) gives the edited mathematical working notes, including the initial variance approach, how taking the full complex disk closes the induction, and the change in the stability threshold. [First phase proof](drafts/01-bias.tex) proves the squared-radius deficit gap $t^4$. [Second phase proof](drafts/02-bias.tex) gives $t^2$ by using the quadratic starting case and the subgroup of increments with constant squared ratio. The signed phase classification is also checked in the Walsh chapter.
2. The [first stability text](drafts/01-stability.tex) includes the explicit classification of nondegenerate quadratic means. In the current article this calculation has moved to [the phase text](bias.tex) before the stability induction. [Second stability text](drafts/02-stability.tex) uses its sharp real constants. The new coefficient in the exceptional probability estimate uses the stronger gap. A separate one-site refinement is proved in the linear section of the R38 audit work. The earlier kernel recovery test remains in [the exact finite checks](checks/kernels.py) even though the newer recovery proof works on every nonzero component.
3. [Pair collisions and higher products](notes/products.md) explains the change from pair uniqueness and affine projections to a general quotient construction. [First higher-moment proof](drafts/01-moments.tex) contains the full upper bound. [Second higher-moment proof](drafts/02-moments.tex) adds the odd products, partition criterion and matching exponential growth. The [moment tests](checks/moments.py) include a failure when an affine basis is omitted. [Sharpness tests](checks/sharp.py) include an incorrect choice of lifts as a control.
4. The final inputs [bias.tex](bias.tex), [stability.tex](stability.tex) and [moments.tex](moments.tex) are byte copies of their respective second drafts. The draft compilation wrappers [01](drafts/01-read.tex), [02](drafts/02-read.tex), [03](drafts/03-read.tex) record the successive scopes of local layout checks. The draft wrappers are archived verbatim and refer to the parent folder as working location. Their sibling files are project inputs, not embedded historical copies. [read.tex](read.tex) is the current local integration wrapper. It carries a placeholder for the article bibliography and is not the release manuscript.

## Reproducing the diagnostics

Use Python 3.9.6 or a compatible Python 3 version with the standard library. From this folder the four invocations below write the text sent to standard output. Compare that text to [disk.txt](checks/disk.txt), [kernels.txt](checks/kernels.txt), [moments.txt](checks/moments.txt) and [sharp.txt](checks/sharp.txt) in order. Run with assertions enabled.

```text
python3 -B checks/disk.py
python3 -B checks/kernels.py
python3 -B checks/moments.py
python3 -B checks/sharp.py
```

The last checker imports definitions from the third. Two versions of the phase calculation script are preserved [here](drafts/01-disk.py) and [here](drafts/02-disk.py). The output before and after the new assertions was identical. No input outside the scripts is required. A local Tectonic 0.17.0 compilation of [read.tex](read.tex) uses the common arity preamble and the R38 Walsh, equality and kernel chapters in the sibling tree. Assembly replaces the wrapper with the release preamble and bibliography.

The notes linked here are new mathematical notes for the handoff, with edited accounts of working arguments. The retained TeX and programs are the actual working files and snapshots. No more precise all-degree constant for the positive separation from the disk boundary is claimed in this R38 work. A useful continuation is to determine the sharp gap for degrees above two. For moments the dependence of the best exponential rate on $d$ is open in these notes.

