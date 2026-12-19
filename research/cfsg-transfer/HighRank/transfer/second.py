"""Independent search through all seventeen directions, without pair placements.
It shares the rational change of basis and agrees on a single feasible result.
"""
from pathlib import Path
from columns import SHORT, TRIVIAL, gram
from placements import check_basis, placements, mul, tr, dot, require, canon


def conditions():
    rules = []

    def add(m,**terms):
        names = 'tabxefyuzrRhHjJkK'
        require(all(x in names for x in terms), "coordinate")
        rules.append((m,[terms.get(x,0) for x in names]))

    add(4,x=1,t=-1)
    add(8,y=2,t=-1,x=-1)
    add(2,z=1,e=-1)
    add(8,a=1,e=1,z=6)
    add(4,b=1,f=3)
    add(2,j=1,k=-1)
    add(2,J=1,K=-1)
    add(5,t=1,u=-1)
    add(5,e=2,k=-2,K=1)
    add(5,a=2,j=-2,J=1)
    add(7,t=2,h=-2,H=-1)
    add(3,e=1,t=-1)
    add(9,t=1,e=4,f=4)
    add(3,z=1,x=-1)
    add(3,k=2,K=-1,u=-2)
    add(9,b=1,a=-1)
    add(3,R=1)
    add(27,a=4,b=-1,r=-3,R=3)
    return rules


def main():
    F = gram()
    G,b,U,index = check_basis(SHORT,F,TRIVIAL,conditions())
    print("index",index)
    order = [1,2,3,4,5,6,7,8,10,11,9,13,14,15,12,17,16]
    counts,patterns = placements(G,b,[i-1 for i in order])
    print("placements",*counts)
    answers = []
    for B in patterns:
        A = mul(B,tr(U))
        require(mul(tr(A),A)==F and A[0]==TRIVIAL, "input columns")
        ones = [j for j,col in enumerate(tr(A)) if sum(x!=0 for x in col)==1]
        if ones:
            print("impossible rows",len(A),"one-coordinate support at",
                  *['tabxefyuzrRhHjJkK'[j] for j in ones])
        else:
            answers.append(A)
    require(len(answers)==1, "multiple survivors")
    lines = (Path(__file__).parent/"columns.txt").read_text(encoding="utf8").splitlines()
    expected = [list(map(int,s.split()[1:])) for s in lines[3:-1]]
    require(canon(answers[0])==canon(expected), "comparison")
    print("surviving rows",len(answers[0]),"signed multiset agrees")


if __name__ == "__main__":
    main()
