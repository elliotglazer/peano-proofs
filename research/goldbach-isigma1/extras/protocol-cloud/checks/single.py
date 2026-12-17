"""TG-PC02. One-product check of the literal finite section or the full TeX paper."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from math import prod
import re


class Invalid(Exception):
    pass


def check(ok, message):
    if not ok:
        raise Invalid(message)


def extract(source):
    # Require one designated section and the exact published layout of its integer.
    mark = rb"\label{tg:cover}"
    check(source.count(mark)==1,"finite section")
    body = source.split(mark)[1].split(rb"\end{proof}",1)[0]
    order = rb"\\begin\{verbatim\}\n((?:[0-9a-f]{64}\n){12}[0-9a-f]{20}\n)\\end\{verbatim\}"
    blocks = re.findall(order,body)
    check(len(blocks)==1,"integer format")
    raw = blocks[0]
    word = int(b"".join(raw.splitlines()),16)
    check(word.bit_length()==3152,"length")
    return raw,word


def table():
    P = 2**4096-2
    for d in range(3,90,2):
        for k in range((d*d-1)//2,4096,d):
            P &= ~(1 << k)
    primes = [2*j+1 for j in range(4096) if (P>>j)&1]
    check(len(primes)==1027 and primes[38:40]==[173,179],"prime list")
    mask = (1<<3780)-1
    union = 0
    for p in primes[:39]:
        union |= P << ((p-1)//2)
    check((union|3)&mask==mask,"initial union")
    return P,prod(primes),mask


X,W,B,H = 2**26-1,7560,120960,120120
low = [a for a in range(1,464,2) if a%3 and a%5 and a%7]
high = [a for a in low if a<=103 and a%11 and a%13]
check(W==2**3*3**3*5*7 and H==2**3*3*5*7*11*13 and B==16*W,"factors")
check(len(low)==107 and len(high)==22 and 8191**2<X<8192**2,"parameters")


def accept(P,M,mask,word,report=False):
    pos = 0
    def hit():
        nonlocal pos
        check(pos<3152,"past last bit")
        pos+=1
        return word & (1 << (pos-1))
    first,large,offsets = [],[],[]
    for i in range(1,16):
        union = 0
        for a in low:
            if hit():
                q = i*W-a
                if i==1:
                    check(P&(1<<((q-1)//2)),"small composite")
                    first.append(q)
                else:
                    large.append(q)
                union |= P>>((a+1)//2)
                if union&mask==mask:
                    offsets.append(a)
                    break
        else:
            raise Invalid("uncovered even row")
    check(pos==1321 and len(first)==34 and len(large)==492,"low scan counts")
    anchors = [3]
    for i in range(1,559):
        for a in high:
            if hit():
                q=i*H+a
                anchors.append(q)
                large.append(q)
                break
        else:
            raise Invalid("missing odd anchor")
    check(pos==3152 and word>>pos==0 and len(large)==1050,"high scan count")
    check(all(8191<q<=X and q%2 for q in large),"prime ranges")
    gaps = [q-p for p,q in zip(anchors,anchors[1:])]
    check(0<min(gaps) and max(gaps)<=H+102<=B-2,"odd gaps")
    check(X==558*H+81903 and 4<=X-anchors[-1]<=B,"endpoint")
    A = prod(large)
    check(A<2**(26*1050),"product bound")
    # One Euclidean algorithm on the complete selection.
    x,y,steps = A,M,0
    while y:
        x,y,steps = y,x%y,steps+1
    check(x==1,"common divisor")
    if report:
        print("sieve bits, entries, initial shifts",P.bit_length(),1027,39)
        print("last offsets in auxiliary rows",*offsets)
        print("bits read",1321,pos-1321,pos)
        print("union shifts",39,526,39+526)
        print("verified by membership and by product",len(first),len(large))
        print("product bits, prime product bits",A.bit_length(),M.bit_length())
        print("gcd, Euclidean divisions",x,steps)
        print("odd translates, first, last, largest gap, remainder",len(anchors),anchors[0],
              anchors[-1],max(gaps),X-anchors[-1])
        print("all odd targets from",7,"through",X)


def controls(P,M,mask,word):
    # The last toggle keeps all interval joins and both scan counts.
    for v,msg in [
            (word | 8,"small composite"),
            ((word>>1321)<<1321,"uncovered even row"),
            (word%(1<<1321),"missing odd anchor"),
            (word | (1<<3152),"high scan count"),
            (word ^ (3<<1321),"common divisor")]:
        try:
            accept(P,M,mask,v)
        except Invalid as err:
            check(str(err)==msg,("wrong reason",msg,str(err)))
            print("rejected",msg)
        else:
            raise Invalid("altered word accepted")


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("--controls",action="store_true")
    options = parser.parse_args()
    raw,word = extract(options.source.read_bytes())
    print("printed hex with line ends, sha256",sha256(raw).hexdigest())
    P,M,mask = table()
    accept(P,M,mask,word,True)
    if options.controls:
        controls(P,M,mask,word)
    print("all requested checks passed")
