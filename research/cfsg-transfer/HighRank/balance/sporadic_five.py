"""Small-letter follow-up to sporadic_nine.py. See FiveLetters.md."""
from pathlib import Path
import sys
from math import factorial
from sporadic_balance import NAMES, inputs, parse, require, validate
from sporadic_nine import EXTENDED, outer


def checks(files):
    for name in NAMES:
        c, power = parse(files, name)
        inside = [(i, c[i]) for i in validate(c, power)]
        outside = []
        if name in EXTENDED:
            d, other = parse(files, name + '.2')
            require(d[1] == 2*c[1], 'extension order')
            outside = outer(inside, [(i,d[i]) for i in validate(d,other)])
        for kind, classes in [('inner', inside), ('outer', outside)]:
            for t, central in classes:
                for s in (5,6,7):
                    v, r = divmod(central, factorial(s)//(1 if kind == 'inner' else 2))
                    if r or not (v in (1,2) if kind == 'inner' else v % 4 != 0):
                        continue
                    record = (name, kind, t, s, central, v)
                    if kind == 'outer':
                        if name == 'He' and s == 7:
                            require(c[1] % 27 == 0 and c[1] % 81, 'Sylow order')
                            size = [d[i] for i in range(2,len(d)) if other[3][i] == 1]
                            require(size and min(size) % 27, 'Sylow obstruction')
                            yield record + ('three-centralizers', *size)
                        else:
                            prime = {'ON':19, 'McL':11, 'He':7, 'M12':5}[name]
                            sizes = [d[z] for z in range(2,len(d))
                                     if z != t and other[prime][z] == t]
                            require(sizes, 'missing mixed class')
                            if name == 'M12':
                                require(10 not in sizes, 'possible S5')
                            else:
                                require(v % 2 == 0 and (v//2) % prime == 0
                                        and 2*central//max(sizes) >= v//2, 'small orbit')
                            yield record + ('power', prime, *sizes)
                    elif name == 'J1':
                        require(all(k % 4 for j,k in enumerate(c)
                                    if j > 1 and power[2][j] != 1), 'order four')
                        yield record + ('no-four',)
                    else:
                        sizes = [c[z] for z in range(2,len(c)) if z != t and power[5][z] == t]
                        if name == 'J2':
                            require(sizes and 10 not in sizes, 'possible twice S5')
                        else:
                            require(inside == [(2,240),(3,192)], 'M12 class list')
                            mixed = [(i,c[i]) for i in range(2,len(c))
                                     if i != 3 and power[3][i] == 3]
                            require(mixed == [(10,6)], 'M12 cubing test')
                        yield record + ('power', 5, *sizes)


def main(path):
    rows = list(checks(inputs(Path(path).read_bytes())))
    require([r[:4] for r in rows] == [
        ('M12','inner',2,5), ('M12','outer',13,5), ('J1','inner',2,5),
        ('J2','inner',3,5), ('McL','outer',20,6), ('He','outer',27,6),
        ('He','outer',27,7), ('ON','outer',26,5)], 'size survivors')
    for row in rows:
        print(*row)


if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n')
    main(sys.argv[1])
