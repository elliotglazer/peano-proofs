"""Bind a completed Liu replay to the paper's smaller arithmetic certificates.

This reads only the files named in a pinned archive and the indicated
numerical outputs of an existing calculation. It launches no subprocesses.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile

import check156 as c


def plain(p):
    return p.read_bytes().replace(b"\r\n", b"\n")


def check_sources(z, root):
    whole = {n[10:] for n in z.namelist() if n.startswith("verify156/") and not n.endswith("/")}
    assert len(whole) == 613
    def get(name):
        return z.read("verify156/"+name)
    rows = get("SHA256SUMS").decode("ascii").splitlines()
    assert len(rows) == 612 and {r.split("  ", 1)[1] for r in rows} | {"SHA256SUMS"} == whole
    for s in rows:
        dig, name = s.split("  ", 1)
        assert c.sha(get(name)) == dig
    keys = ("witness", "prices", "labels", "smaller", "mixture", "shares")
    info = {name: c.sha(get("main/full/"+name+".json")) for name in keys}
    assert info["witness"] == c.WITNESS and info["prices"] == c.PRICES
    result = {"archive": c.ARCHIVE, "inputs": info, "SHA256SUMS": c.sha(get("SHA256SUMS"))}
    if root:
        changes = {}
        for name in sorted(whole):
            b = get(name)
            live = (root/name).read_bytes()
            if b != live:
                assert name == "edge/cert34/ball34.cpp"
                u = re.sub(rb'\blong\b', b'long long', b)
                assert re.sub(rb'(?<=\d)L\b', b'LL', u) == live
                changes[name] = {"original": c.sha(b), "live": c.sha(live)}
        result["source_changes"] = changes
    return result


def replay(z, root):
    out = check_sources(z, root)
    def get(name):
        return z.read("verify156/recorded/"+name)
    cert = root/"main/full"
    assert json.loads((cert/"certified.json").read_bytes()) == json.loads(get("certified.json"))
    assert c.sha(plain(root/"edge/cert34/ext48.balls")) == c.SHELLS
    raw = (root/"edge/cert34/ext48.balls").read_text(encoding="ascii").splitlines()
    tsv = "".join("\t".join(row.split())+"\n" for row in raw).encode("ascii")
    assert tsv == plain(c.DATA/"shells.tsv")
    masked = [s[s.index("MASK upper"):].split() for s in
              (cert/"mask-report.log").read_text(encoding="ascii").splitlines() if "MASK upper" in s]
    assert masked == [get("mask-report.log").decode("ascii").split()]
    out["masks_units_1e-11"] = list(map(int, masked[0][3:]))
    low = root/"probes/cert34"
    lib = (low/"dual-build.sha256").read_text().strip()
    assert lib == c.sha((root/"main/cert156/dual/libdual34v2.dylib").read_bytes())
    v = 256 if (cert/"combined256.json").exists() else 192
    content = [lib]
    delta = {}
    for j in range(v):
        for side, n in (("low",5), ("high",8)):
            file = f"result{side}/h{j}.txt"
            s = (low/file).read_text(encoding="ascii").split()
            t = get(file).decode("ascii").split()
            assert s[0] == t[0] == str(2*j)
            content.append(" ".join(s))
            for group, first, stop in (("center", 1, 2), ("errors", 2, n+1)):
                k = side+"_"+group
                d = delta.setdefault(k, [0, c.Q(0)])
                for i in range(first, stop):
                    a = abs(c.rounded_binary64(s[i])-c.rounded_binary64(t[i]))
                    if a:
                        d[0] += 1
                        d[1] = max(a, d[1])
    out["compared_scalars"] = {k: {"number_changed": t, "largest_change": str(v0)}
                               for k,(t,v0) in delta.items()}
    out["frequencies"] = v
    rows = ("\n".join(content)+"\n").encode("ascii")
    out["paired_sha256"] = c.sha(rows)
    out["same_rows_as_project"] = (rows == plain(c.DATA/"paired256.txt"))
    class Table:
        def read_text(self, encoding):
            return rows.decode(encoding)
    selected = []
    def from_archive(name):
        return z.read("verify156/"+name)
    def price(d):
        return json.loads(z.read("verify156/main/full/"+d+".json"))
    coeffs = c.matrices(price("witness"))
    adjustments = c.prices(price("prices"), price("shares"), price("mixture"))
    det = json.loads((cert/"certified.json").read_bytes())
    c.unmarked(tsv.decode("ascii"), price("prices"), det, adjustments)
    costs = c.loss_bounds(out["masks_units_1e-11"], coeffs)
    for n in (192, 256):
        if n > v:
            continue
        table = json.loads((cert/f"combined{n}.json").read_bytes())
        assert table == json.loads(get(f"combined{n}.json"))
        tail = [s.split() for s in (root/"hybrid/total34/short.log").read_text().splitlines()
                if s.startswith(str(n)+" ")]
        assert len(tail) == 1 and int(tail[0][2])*10**6 == table["tail_alias_upper"]
        c.conclude(from_archive, n, det, costs, Table())
        selected.append(table)
    out["endpoints"] = selected
    main_files = ["probes/cert34/bg.dat", "probes/cert34/phases.dat",
        "main/cert156/dual/libdual34v2.dylib", "main/cert156/dual/sums1536.bin",
        "edge/cert34/ext48.in", "edge/cert34/ext48.balls", "main/full/certified.json",
        "hybrid/total34/short.log"] + ["probes/cert34/coeff"+x+".dat"
                                        for x in ("0","1","half","quarter","three")]
    out["generated_sha256"] = {f: sha256((root/f).read_bytes()).hexdigest() for f in main_files}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("zip", type=Path)
    ap.add_argument("--root", type=Path, help="verify156 after a full or extended replay")
    ap.add_argument("--json", type=Path, help="new receipt, or an existing one to compare exactly")
    args = ap.parse_args()
    assert c.sha(args.zip.read_bytes()) == c.ARCHIVE
    with ZipFile(args.zip) as z:
        result = replay(z, args.root) if args.root else check_sources(z, None)
    b = (json.dumps(result, sort_keys=True, indent=2)+"\n").encode("ascii")
    if args.json:
        if args.json.exists():
            assert plain(args.json) == b
        else:
            with args.json.open("xb") as f:
                f.write(b)
    print("612 archive pins passed")
    if args.root:
        print(result["frequencies"], "frequencies and all reported endpoints passed")
        print("Identical normalized rows to project run:", result["same_rows_as_project"])
        print("Receipt SHA-256", c.sha(b))


if __name__ == "__main__":
    main()
