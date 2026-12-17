"""Replay a parity obstruction as ordinary line equations with integer masks."""
import ast
from collections import Counter
from itertools import combinations
from pathlib import Path
edges=list(combinations(range(5),2))
def prove():
    selected=ast.literal_eval(Path(__file__).with_name('selected1.txt').read_text())
    used=set()
    def line(g,u,z,b=0):
        if not u or u&z or u&b or z&b or u|z|b>31:raise ValueError('bad sites')
        if not (0<=g<1024):raise ValueError('bad graph')
        e=sum(1<<r for r,(i,j) in enumerate(edges) if (1<<i)&u and (1<<j)&u)
        if e&g:raise ValueError('bad internal edges')
        used.symmetric_difference_update({(g,u,z,b,e)})
        return g+e
    def expand(g,u,z,b=0):
        if not u:return
        bit=u&-u
        line(g,bit,z,b|(u-bit))
        expand(g,u-bit,z,b)
        expand(g,u-bit,z|bit,b)
    for g,u,z in selected:
        h=line(g,u,z)
        expand(h,u,z)
    expand(7,4,19)
    residual=set()
    for g,u,z,b,e in used:
        residual.symmetric_difference_update({(g,z|u,b),(g+e,z,b),(g+e,z,b|u)})
    print('selected rows',len(selected))
    print('primitive lines',len(used),sorted(Counter(bin(u).count('1') for g,u,z,b,e in used).items()))
    print('residual',sorted(residual))
    if residual!={(7,19,4)}:raise ValueError('wrong target')
    row=used.pop()
    g,u,z,b,e=row
    residual.symmetric_difference_update({(g,z|u,b),(g+e,z,b),(g+e,z,b|u)})
    if residual=={(7,19,4)}:raise ValueError('mutation not detected')
    print('negative control passed')
if __name__=='__main__':prove()
