# Checking the abc supplement

**[abc-three-handoff-20261217](../public/revisions.md#entry-abc-three-han) · 17 December 2026 UTC.** [Research handoff](../../research/abc-three/followup/README.md) · [Claim and source ledger](../three-handoff.md) · [Findings and diagnostics](../../research/abc-three/followup/CHECKS.md) · [Evidence](../evidence/abc-three-handoff-20261217.json)

This Protocol_A supplement uses the exact [v1.34.0 snapshot](../public/revisions.md#entry-8337e92e7b579). The original [landing page](previous/README.md.txt) and [driver](previous/scripts/protocol_a.py.txt) are preserved. The supplementary driver records two checks with CPython 3.12.14. Run from this tag with Python 3.11 or later.

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

The first check verifies every archived input against the [v1.34.0 evidence](../evidence/v1.34.0.json). The second verifies the [handed-over files](entries.sha256), matches the 56 cited sources, checks 196 links and 57 marked line ranges and repeats the four-level replay, comparing the actual output to the original v1.28.0 record. It also repeats the finite examples and rejects an altered hash, a duplicate and an escaping path. The unrelated prior checks remain at their own tags. No earlier theorem is changed, and three exponentiations remain open.
