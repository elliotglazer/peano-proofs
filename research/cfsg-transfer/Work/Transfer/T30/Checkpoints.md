# T30 · Checkpoint record

## 19 December 2026, 08:48 UTC

The separate earlier approach in [Work/T30](../../T30/README.md) has a dated input record [Inputs.sha256](../../T30/Inputs.sha256) from 08:29 UTC and replay [instructions](../../T30/Checks.md). Preserve that record. The additional [Z15](../../T30/Tori.md) and [Z16](../../T30/Subsystem.md) are independent results about central extensions and displacement in subgroups of the odd exceptional models. Their remaining recognition steps are outside the present transfer objective. Neither result is used as an assumption for the root transfer.

At this checkpoint the earlier replay gave

~~~text
transport 120 labelings 24 signed edges each 1680 wrong-side mismatches
sections 12 of 729 ternary words 33 nested 14 proper upper subgroups
dihedral 47 odd orders 48 even orders
alternating forms 1176 tests 28 with premises 7 odd 21 nontrivial involutions
exceptional sign 336 proper nonempty supports 0 scalar
local links 525 external inputs 300 other numbered rows 29
~~~

The earlier comparison command returned status 1 with 17 differences, comprising six newly linked files from Z15–Z16 and eleven changed inputs during development. The following replacement entries from the input command give the exact normalized SHA-256 changes relative to the 08:29 record. All other entries are unchanged. Paths are relative to the project repository.

~~~text
new f50c649bea3354e777e5351ff74b1832357ef52818c17e2fa557df7335c88ed7  research/cfsg-transfer/HighRank/outer/FixedCells.md
new ade83d1b52177d9718213f95278dc09f91ce5322773b3e54e25121f0f15b9089  research/cfsg-transfer/HighRank/outer/OddCoordinates.md
new 487020fe22a34bb36383d3f8569854627e30f08f4334f817f303055b126c8695  research/cfsg-transfer/HighRank/outer/OddFour.md
new 970c66266ba25777cb0233718d29515f73e9d35e0707b6b287dbb346e4642ea5  research/cfsg-transfer/HighRank/outer/OddGeometry.md
new 4f5268f324e12a02df15ea31e16e3b484b4f4f865d2684f58626c2597b009b25  research/cfsg-transfer/HighRank/outer/RootMatrices.md
changed d497fd31538528b566b9eaeca12d83dc1b164dbe92450c87bacccfde0bee96e6  research/cfsg-transfer/Work/Generation/triality.tex
changed 6f7e79dcf11727da2a17fbfa7d9cc030591e258917802a409a40ab7454e01fb0  research/cfsg-transfer/Work/T14/Checks.md
changed 48cf5e9082d21faf6549b26e1c4c204675e7cfaf871d4ca4ecce0513e82814f3  research/cfsg-transfer/Work/T15/README.md
new 315d9c3fa1916081c77d12a990e6afc5ddc337a239fe2483acaeefc008b498d4  research/cfsg-transfer/Work/T16/Chambers.md
changed 60138e49bd74e5d7a53a457b9ef09069d8e7506e0e128ba94f800562dd944a0d  research/cfsg-transfer/Work/T16/README.md
changed b9cfc0a385d83b85590deffdbdfade275c66d928c36b9c4b7e8d7ce9cf823aed  research/cfsg-transfer/Work/T17/Primitive.md
changed 35c2d3496f5db07591a16d6b6f8733ce6df87208fc1214bb294db18bec00f715  research/cfsg-transfer/Work/T17/Tensors.md
changed 5341e715155260fd334b23e06384320b2176a304bf5f354b348efea33b09c16b  research/cfsg-transfer/Work/T26/Large.md
changed aa9ae99abc84e1a8bce87b03f020fb2631a832eda8915b9a6adb92f9e9b7aaee  research/cfsg-transfer/Work/T26/README.md
changed d989c078d9bb20d2db6d4fce99345e916602296eda0cd25588f52f36a0ede671  research/cfsg-transfer/Work/T26/Verification.md
changed 327cbc0d9bc52d8b57f2d58362ec76ec298c0927f18fd78fdcff7ebd506007b9  research/cfsg-transfer/Work/T29/Catalogue.md
changed 2ea85ef7469cda7a7bd1625fd07a3c230db1180fa109478bfe70b352c32da9cd  research/cfsg-transfer/Work/T29/Ranks.md
~~~

These are version records only. No assertion about all conclusions of the modified drafts is inferred from a replay or carried over from an earlier review. The catalogue transfer uses the pinned sources cited at its actual calls and has its own mathematical dependencies.
