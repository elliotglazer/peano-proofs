"""Mutation checks. No archive member or replay file is changed."""
from pathlib import Path
import json
import sys
import zipfile
import check156 as c


def reject(label, test, *args):
    try:
        test(*args)
    except AssertionError:
        print("Rejected", label)
        return
    raise AssertionError("Accepted corrupted case "+label)


def main(p):
    assert c.sha(p.read_bytes()) == c.ARCHIVE
    with zipfile.ZipFile(p) as z:
        read = lambda f: z.read("verify156/"+f)
        data = lambda f: json.loads(read("main/full/"+f+".json"))
        reject("non-symmetric matrix", c.check_positive, [[2, 1], [0, 1]])
        reject("zero last pivot", c.check_positive, [[3, 0], [0, 0]])
        reject("indefinite block", c.check_positive, [[2, 3], [3, 2]])
        w = data("witness")
        w["X"][0][1] += 1
        reject("skew correction", c.matrices, w)
        w = data("witness")
        w["c"][0] *= -1
        reject("negative profile", c.profiles, w)
        w = data("witness")
        w["nU"] += 1
        reject("misplaced terminal knot", c.profiles, w)
        tab = data("prices")
        bad = data("prices")
        bad["p"][1200] = 0
        reject("underpriced inner shell", c.prices, bad, data("shares"), data("mixture"))
        det = json.loads(read("recorded/certified.json"))
        txt = (c.DATA/"shells.tsv").read_text(encoding="ascii")
        corrupt = txt.splitlines()
        corrupt[1433] = corrupt[1432]
        reject("duplicated shell", c.unmarked, "\n".join(corrupt), tab, det, [0]*3189)
        assert not c.two_roots(4, 9, c.Q("4.999999"))
        assert not c.two_roots(4, 9, c.Q(-8))
        assert not c.two_roots(4, 9, c.Q(1))
        assert c.two_roots(4, 9, c.Q(5))
        print("Radical sign and equality cases passed")
        rows = (c.DATA/"paired256.txt").read_text(encoding="ascii").splitlines()
        assert len(rows) == 513
        def mutate(h, high, column, value):
            def changed(side, j):
                a = rows[1+2*j+(side=="high")].split()
                if h == j and (side=="high") == high:
                    a[column] = value
                return a
            return changed
        for name, fn in [
            ("wrong frequency", mutate(8, False, 0, "18")),
            ("negative radius", mutate(17, True, 3, "-1")),
            ("wrong library", mutate(19, True, -1, "0"*64)),
            ("wrong interpolation order", mutate(72, True, -2, "5")),
        ]:
            reject(name, c.displacements, fn, 192, rows[0])
        def excessive_center(f):
            if f != "recorded/resultlow/h0.txt":
                return read(f)
            row = read(f).split()
            row[1] = b"0.2"
            return b" ".join(row)
        reject("excessive cost", c.conclude, excessive_center, 192, det,
               (19679649802718, 302887000899400, 135521313791279))
    print("13 deliberately corrupted cases rejected")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
