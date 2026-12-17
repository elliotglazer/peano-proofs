"""Read and check the 494 historical entries as local data, without Git."""
from pathlib import Path
import argparse
from copy import deepcopy
from hashlib import sha256
import json
import re
import sys
from release_text import require, reject

ARCHIVE = Path(__file__).resolve().parents[1] / "research/history"


def inspect(entries, parts):
    require(len(entries) == 494 and len(parts) == 44, "catalogue counts")
    seen, ends, numbers = {}, {}, {}
    packed = direct = aliases = 0
    for order, row in enumerate(entries, 1):
        n = row["id"]
        require(n == f"N{order:03d}" and n not in seen, "identifier")
        require(re.fullmatch(r"[\w.-]+", row["name"]), "file name")
        if "duplicate" in row:
            require(row["duplicate"] in seen, "alias")
            body = seen[row["duplicate"]]
            aliases += 1
        elif "version" in row:
            require(row["path"] == f"editions/{n}.txt", "earlier edition")
            body = (ARCHIVE / row["path"]).read_bytes()
            direct += 1
        else:
            key = row["path"]
            require(key in parts and re.fullmatch(re.escape(row["topic"]) + r"-\d{2}\.txt", key),
                    "volume")
            block = parts[key]
            start = ends.get(key, 0)
            a, size = row["offset"], row["bytes"]
            header = "===== {id}   {name}   {bytes} bytes =====\n".format(**row).encode()
            require(start + len(header) == a and block[start:a] == header, "boundary")
            require(row["line"] == numbers.get(key, 1) + 1, "line")
            body = block[a:a+size]
            require(block[a+size:a+size+2] == b"\n\n", "separator")
            ends[key] = a + size + 2
            numbers[key] = row["line"] + body.count(b"\n") + 2
            packed += 1
        require(body and len(body) == row["bytes"] and sha256(body).hexdigest() == row["sha256"],
                "payload")
        body.decode("utf8")
        seen[n] = body
    require(ends == {k: len(b) for k, b in parts.items()}, "unused bytes")
    require((packed, direct, aliases) == (397, 95, 2), "body counts")
    return seen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", metavar="N060")
    args = parser.parse_args()
    entries = json.loads((ARCHIVE / "index.json").read_bytes())
    parts = {p.name: p.read_bytes() for p in ARCHIVE.glob("*.txt")}
    bodies = inspect(entries, parts)
    if args.show:
        if args.show not in bodies:
            parser.error("no entry with that identifier")
        sys.stdout.buffer.write(bodies[args.show])
        return
    for pred, key, value, why in (
        ("offset", "offset", 0, "boundary"), ("version", "path", "../missing", "earlier edition"),
        ("duplicate", "duplicate", "N001", "payload"), ("sha256", "sha256", "0"*64, "payload"),
    ):
        changed = deepcopy(entries)
        next(r for r in changed if pred in r)[key] = value
        reject(why, inspect, changed, parts)
    print("Verified 397 bodies in 44 volumes, 95 edition copies and two aliases.")
    print("Rejected a bad offset, path, duplicate pointer and digest.")


if __name__ == "__main__":
    main()
