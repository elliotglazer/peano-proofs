"""TG-EC46. Pin and compare the reviewed editions without repository metadata."""
from hashlib import sha1, sha256
from pathlib import Path
import sys


FILES = {
    "E": ("releases/v1.28.0/erh-isigma1.tex",
          "4b3771ce84bca78b2643326f93705454d5a8074c5253e03d6255412374747f63"),
    "R": ("research/isigma1/erh-isigma1.tex",
          "f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167"),
    "P": ("research/erh/erh.tex",
          "1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd"),
    "G": ("releases/v1.28.0/goldbach-isigma1.tex",
          "e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524"),
}


def require(cond, message):
    if not cond:
        raise ValueError(message)


def main():
    if len(sys.argv) > 2:
        raise SystemExit("usage edition.py [path-to-archive]")
    root = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[5]
    lines = {}
    for key, (path, target) in FILES.items():
        data = (root / path).read_bytes()
        require(sha256(data).hexdigest() == target, "unreviewed edition of " + key)
        lines[key] = data.splitlines(keepends=True)
        print(key, target, path)
        if key == "P":
            blob = sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
            require(blob == "71150d28b816c1bbf61127aa79af385f6b254f98", "different PA source")
            print("P content identifier", blob)
    shared = lines["E"][9211:16556]
    require(shared == lines["R"][9208:16553], "changed central proof")
    print("identical E 9212--16556 and R 9209--16553", sha256(b"".join(shared)).hexdigest())
    for first, last in [(9720, 13356), (13357, 13861), (15735, 16166)]:
        citations = []
        for n in range(first, last+1):
            line = lines["E"][n-1]
            if b"\\cite" in line:
                require(b"{PA}" in line, "check new citation")
                citations.append(n)
        print("E", first, last, "PA citation lines", *citations)


if __name__ == "__main__":
    main()

