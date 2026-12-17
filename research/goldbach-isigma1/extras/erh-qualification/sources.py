"""Edition and citation controls for TG-EQ. Reads files without modifying them."""
import hashlib
from pathlib import Path
import re
import sys


MANUSCRIPTS = {
    "E": ("releases/v1.28.0/erh-isigma1.tex",
          "4b3771ce84bca78b2643326f93705454d5a8074c5253e03d6255412374747f63"),
    "P": ("research/erh/erh.tex",
          "1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd"),
    "R": ("research/isigma1/erh-isigma1.tex",
          "f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167"),
    "G": ("releases/v1.28.0/goldbach-isigma1.tex",
          "e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524"),
}
P_BLOB = "71150d28b816c1bbf61127aa79af385f6b254f98"
E_CITATIONS = {
    "PA": [524, 539, 590, 639, 704, 819, 1209, 1404, 1552, 1569, 1600, 1669,
           1760, 1816, 1878, 2009, 2078, 2372, 2401, 3758, 3764, 3778, 3926, 4075],
    "Ber": [3611],
    "LLL": [3612],
}
PRIOR = [
    "research/erh/CHECKS.md", "research/erh/COMPUTATIONS.md",
    "research/isigma1/COMPUTATIONS.md", "research/isigma1-review/erh/README.md",
    "research/isigma1-review/erh-extras/tg.md",
] + ["research/isigma1-review/erh/" + name + ".md" for name in (
    "01-logic", "02-input", "06-analytic", "07-excess", "08-lcm", "14-rechecks"
)]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def verify_hash(data, key):
    require(hashlib.sha256(data).hexdigest() == MANUSCRIPTS[key][1], "edition " + key)


def verify_p(e, p):
    require(blob(p) == P_BLOB, "P blob")
    require(e.count(P_BLOB) == 1 and r"\texttt{" + P_BLOB + "}" in e,
            "P bibliography")


def verify_delta(e, r):
    e, r = e.splitlines(), r.splitlines()
    require(e[521:912] == r[521:912], "E 522-912")
    require(e[914:4112] == r[913:4111], "E 915-4112")
    require(e[912:914] == [
        r"basis by $r\mapsto\lfloor r+1/2\rfloor$. This rule commutes",
        "with integral translations. After multiplication back,"
    ] and r[912] == "basis with a fixed rule at a tie. After multiplication back,",
            "rounding")


def inventory(e):
    lines = e.splitlines()
    require(lines[521].endswith(r"\label{s:number}") and
            lines[4112].endswith(r"\label{s:order}"), "section bounds")
    ids = {}
    for n in range(522, 4113):
        line = lines[n - 1]
        matches = re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", line)
        require(len(matches) == line.count(r"\cite"), "citation syntax")
        for key in matches:
            ids.setdefault(key, []).append(n)
    require(ids == E_CITATIONS, "citation list")
    return ids


def reject(test, args, reason):
    try:
        test(*args)
    except ValueError as exc:
        require(str(exc) == reason, "wrong reason")
        print("rejected", reason)
        return
    raise ValueError("accepted alteration " + reason)


def main(root):
    data = {}
    for key, (name, digest) in MANUSCRIPTS.items():
        d = data[key] = (root / name).read_bytes()
        verify_hash(d, key)
        print(key, name, len(d), "bytes", len(d.splitlines()), "lines")
        print("SHA256", digest, "blob", blob(d))
    e = data["E"].decode("utf8")
    r = data["R"].decode("utf8")
    verify_p(e, data["P"])
    verify_delta(e, r)
    print("E 522-4112 equals R 522-4111 except R 913 replaced by E 913-914")
    for key, lines in inventory(e).items():
        print(key, len(lines), *lines)
    print("Prior records for historical comparison")
    for name in PRIOR:
        print(hashlib.sha256((root / name).read_bytes()).hexdigest(), name)
    print("In-memory controls")
    reject(verify_hash, (data["R"], "E"), "edition E")
    reject(verify_p, (e, data["P"] + b"\n"), "P blob")
    reject(verify_p, (e.replace(P_BLOB, "0" * 40), data["P"]), "P bibliography")
    reject(verify_delta, (e.replace("basis by $r\\mapsto\\lfloor r+1/2\\rfloor$",
                                   "basis by arbitrary tie-breaking"), r), "rounding")
    reject(inventory, (e.replace(r"\cite[\S\S1--2]{LLL}", r"\cite{PA}"),),
           "citation list")
    print("Edition and citation checks passed")


if __name__ == "__main__":
    require(len(sys.argv) in (1, 2), "usage: sources.py [repository-root]")
    main(Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[4])

