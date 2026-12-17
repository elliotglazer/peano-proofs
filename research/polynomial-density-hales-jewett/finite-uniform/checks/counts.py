"""Bookkeeping and pinned-source check. No automatic proof-depth inference."""
from hashlib import sha256
from pathlib import Path
import re
import sys


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def run():
    here = Path(__file__).resolve().parents[1]
    release = (Path(sys.argv[1]).resolve() if len(sys.argv)>1
               else here.parents[2]/"releases/v1.30.0/ordered-squares.tex")
    assert digest(release) == "8056fc1fd70e2192dc9d3042e2f73b2736c66fee62c737fe45c80aec00130abb"
    text = release.read_text()
    lines = text.splitlines()
    expected = [(193, "lem:convert"), (402, "lem:persistence"), (481, "prop:limit"),
                (1226, "sw:convert"), (1329, "sw:gram"),
                (1526, "pa:pointwise"), (1624, "pa:kernel"), (1730, "pa:round"),
                (1843, "ph:positive"), (1900, "ph:select"), (2141, "ph:projs"),
                (2196, "ph:stars"), (2436, "ph:extreme"), (2495, "ph:order"),
                (2639, "bx:lower"), (2796, "bx:separation"),
                (3019, "ar:bsg"), (3081, "ar:pure"), (3252, "arb:balance"),
                (3563, "arb:probs"), (3610, "arb:types"), (3723, "arb:mixed"),
                (3750, "arb:mono"), (3896, "arb:companion"), (3926, "arb:weyl"),
                (4038, "arb:mixture"), (4371, "ba:atoms"), (5573, "br:marked"),
                (5602, "br:count"), (5692, "br:coarse"), (5953, "br:overlaps"),
                (6039, "br:flat"), (6162, "mg:low")]
    for n, label in expected:
        assert "\\label{"+label+"}" in lines[n-1], (n,label)
    print("R34", digest(release), "checked label anchors",len(expected))
    joined = (here/"regressive.tex").read_text()
    labels = re.findall(r"\\label\{(fu:\w+)\}",joined)
    refs = re.findall(r"\\ref\{(fu:\w+)\}",joined)
    assert len(labels) == len(set(labels))
    assert all(label in labels for label in refs)
    assert joined.count("\\begin{document}")==joined.count("\\end{document}")==1
    assert joined.count("\\bibitem{R34}")==1
    assert "ef7d3edc0d165efe9cb00c8bb69ae7b97bb49e16" in joined
    print("assembly",digest(here/"regressive.tex"),"labels",len(labels),"references",len(refs))
    sampler = [1,3,2,3,3,3,3]
    orbits = [2,6,6,2,4,4,2,4]
    system = [8,2,2,4,2,3,3,4,2]
    assertions = 8*4+16+16+16+16
    largest = 0
    for name, entries, lifts in (("sampler",sampler,0),("edit",orbits,4),("system",system,1)):
        used = 8*sum(entries)+32*lifts+assertions
        largest = max(largest,used)
        print(name,"entries",sum(entries),"lifts",lifts,"subtotal",used)
        assert str(used) in joined
    assert largest==464 and largest<=480
    rank=512
    assert largest+32<=rank
    assert "R_{514}" in joined
    print("rank",rank,"arity",rank+2,"margin after logical reserve",rank-largest-32)
    assert (512+1)*2**13 < 2**24
    assert 2**10 * 2**24 + 2**24 < 2**40
    print("height margins for the recorded local templates passed")


if __name__ == "__main__":
    run()

