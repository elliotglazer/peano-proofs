"""The local column calculation of Seventeen.md, sections 1 to 4.
Python 3.12 or later, standard library, no data files and no group library.
"""
from fractions import Fraction as Q
from math import isqrt

N = 17
# Each list contains a denominator, then 17 numerators.
# The choice of basis affects the search cost. Its validity is checked below.
SHORT = [
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0],
    [315, -1, 0, 0, 0, -7, 35, 0, 21, 0, 0, 0, -90, -45, 0, 0, 42, -21],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1],
    [360, 1, 0, 0, -15, 4, 40, -90, 24, 60, 0, 0, 0, 0, 0, 180, -24, 12],
    [1080, -3, -5, -10, 45, -21, -30, 270, -72, 90, -120, -240, 0, 0, 0, 0, -144, 72],
    [840, -1, 0, 0, 35, 28, 0, -210, 56, -140, 0, 0, 120, -360, 0, 0, 112, -56],
    [840, 1, 0, 0, -35, -28, 0, 210, -56, 140, 0, 0, -120, -480, 0, 0, -112, 56],
    [420, -1, 0, 0, -35, -14, 0, 0, 56, -70, 0, 0, 120, 60, 0, 0, -56, 28],
    [7560, 3, 35, 70, 315, -105, 210, 1890, 1512, 630, 840, 1680, 2160, 1080, 0, 0, 0, 0],
    [2520, -1, 0, 0, -105, 56, -280, -630, 336, -840, 0, 0, -720, -360, 0, 0, -336, 168],
    [420, 1, 0, 0, -35, 14, 0, 210, -56, -70, 0, 0, -120, -60, 0, 0, 56, -28],
    [270, 0, 2, -5, 0, -18, 45, 0, 0, 0, 30, 60, 0, 0, -27, 81, -27, 81],
    [2520, 8, -7, 70, 0, -91, -70, 0, -168, -630, 0, 0, 720, 360, 252, -756, -84, -588],
    [540, 0, -1, -20, 0, -27, 0, 0, 0, 0, -60, -120, 0, 0, -54, 162, 162, 54],
    [360, 0, -1, 10, 0, 15, 30, 0, 0, 90, 0, 0, 0, 0, -144, 72, 0, 0],
    [7560, 3, -7, -140, 315, -231, -420, 1890, -1008, 630, 3360, 1680, 2160, 1080, 1512, -756, -504, 252],
]
# Squared length and scalar product are ordinary integer ones in the
# coordinates t a b x e f y u z r R h H j J k K of Seventeen.md.
RATIONAL = [40320, 29160, 972, 96, 360, 36, 8, 30, 12]
PAIRS = [(27,3,1), (14,7,1), (30,15,-1), (30,15,-1)]
TRIVIAL = [1]*9 + [1,0]*4
# One-based indices, B_8 is recovered from the initial five directions.
ORDER = [5,7,6,10,15,14,11,13,9,12,17,16]


def require(test, reason):
    if not test:
        raise ValueError(reason)


def reject(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError("negative test passed unexpectedly")


def dot(u,v):
    require(len(u) == len(v), "dot shape")
    return sum(x*y for x,y in zip(u,v))


def transpose(M):
    return [list(row) for row in zip(*M, strict=True)]


def mat(M,N0):
    T = transpose(N0)
    return [[dot(r,c) for c in T] for r in M]


def integral(row):
    require(all(x == int(x) for x in row), "integrality")
    return [int(x) for x in row]


def unit(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def invert(V):
    A = [[Q(x) for x in row+u] for row,u in zip(V,unit(N),strict=True)]
    det = Q(1)
    for i in range(N):
        j = next((j for j in range(i,N) if A[j][i]), None)
        require(j is not None, "singular")
        if i != j:
            A[i],A[j] = A[j],A[i]
            det = -det
        h = A[i][i]
        det *= h
        A[i] = [x/h for x in A[i]]
        for j in range(N):
            if j != i:
                h = A[j][i]
                A[j] = [x-h*y for x,y in zip(A[j],A[i])]
    return [integral(r[N:]) for r in A], det


def local(v):
    t,a,b,x,e,f,y,u,z,r,R,h,H,j,J,k,K = v
    tests = [(x-t,4), (2*y-t-x,8), (z-e,2),
             (a+e+6*z,8), (b+3*f,4), (j-k,2), (J-K,2),
             (t-u,5), (2*e-2*k+K,5), (2*a-2*j+J,5), (2*t-2*h-H,7),
             (e-t,3), (t+4*e+4*f,9), (z-x,3), (2*k-K-2*u,3),
             (b-a,9), (R,3), (4*a-b-3*r+3*R,27)]
    require(all(x%m == 0 for x,m in tests), "local congruences")


def gram():
    G = [[0]*N for _ in range(N)]
    for i,h in enumerate(RATIONAL):
        G[i][i] = h
    for j,(c,m,s) in enumerate(PAIRS):
        i = 9+2*j
        G[i][i] = Q(c*(m+1),2*m)
        G[i+1][i+1] = Q(2*c,m)
        G[i][i+1] = G[i+1][i] = Q(-s*c,m)
    return [integral(r) for r in G]


def setup(short):
    require(len(short)==N and all(len(r)==N+1 and r[0]>0 for r in short), "shape")
    V = [[Q(x,d) for x in r] for d,*r in short]
    U, det = invert(V)
    require(abs(1/det)==2**12*3**10*5**3*7, "index")
    require(mat(V,U)==unit(N), "inverse")
    for c in transpose(U):
        local(c)
    B = [integral(v) for v in mat(mat(V,gram()),transpose(V))]
    w = integral([dot(r,TRIVIAL) for r in V])
    require(max(B[i][i] for i in range(N)) <= 6, "large norm")
    # W contains -R/3, (J+K)/2, (-J+K)/2, H, B2.
    W = [V[i] for i in (0,2,3)] + [[-x-y for x,y in zip(V[6],V[7])], V[1]]
    for r,i,q in [(0,10,Q(-1,3)),(3,12,1)]:
        require(W[r]==[q*x for x in unit(N)[i]], "special direction")
    for r,s in [(1,1),(2,-1)]:
        require(W[r]==[Q(s*int(j==14)+int(j==16),2) for j in range(N)],
                "mixed direction")
    require(all(dot(r,TRIVIAL)==0 for r in W), "trivial")
    require(mat(mat(W,gram()),transpose(W)) ==
            [[(2,2,2,4,2)[i]*int(i==j) for j in range(5)] for i in range(5)],
            "special Gram")
    return V,U,B,w,W


def canonical(M):
    # The first row is the principal character. Keep its actual sign.
    return (tuple(M[0]), *sorted(min(tuple(v),tuple(-x for x in v)) for v in M[1:]))


def verify_matrix(M):
    require(M[0]==TRIVIAL, "principal")
    require(all(any(row) for row in M), "zero row")
    for r in M:
        local(r)
    require(mat(transpose(M),M)==gram(), "output Gram")


def embeddings(short=SHORT):
    V,U,G,w,W = setup(short)
    idx = [j-1 for j in ORDER]
    require(sorted(idx)==[4,5,6]+list(range(8,17)), "order")
    # Coordinates 0 and 1..12 are the principal character and six pairs.
    # On each pair the previously placed direction has entries +1,-1.
    anchor = [0,1,2,3,3,4]
    pair_dot = mat(mat(V,gram()),transpose(W))
    diff = [integral([Q(r[g],2 if g==3 else 1) for g in anchor])
            for r in pair_dot]
    counts = [0]*(len(idx)+1)
    chosen = []
    results = set()

    def finish(m):
        T = [[0]*m for _ in range(N)]
        for g,k in [(0,0),(1,2),(2,3),(5,1)]:
            T[k][2*g+1:2*g+3] = [1,-1]
        for i,v in zip(idx,chosen,strict=True):
            T[i][:len(v)] = v
        T[7] = [-x for x in T[6]]
        for g in (3,4):
            T[7][2*g+1] -= 1
            T[7][2*g+2] += 1
        require(mat(T,transpose(T))==G, "reconstructed Gram")
        A = transpose(mat(U,T))
        verify_matrix(A)
        results.add(canonical(A))

    def extend(depth,m):
        counts[depth] += 1
        if depth==len(idx):
            finish(m)
            return
        i = idx[depth]
        a = [w[i]]+[0]*(m-1)
        target = [G[i][j] for j in idx[:depth]]
        equal = [False]*m
        for k in range(14,m):
            equal[k] = all((v[k-1] if k-1<len(v) else 0)==
                           (v[k] if k<len(v) else 0) for v in chosen)
        # A fixed difference d costs at least ceil(d^2/2) squares.
        rem = [0]*7
        for g in range(5,-1,-1):
            rem[g] = rem[g+1] + (diff[i][g]**2+1)//2

        def visit(k,h):
            if h<0:
                return
            if k<13:
                g = (k-1)//2
                if h<rem[g]:
                    return
                for x in range(-isqrt(h),isqrt(h)+1):
                    y = x-diff[i][g]
                    left = h-x*x-y*y
                    if left>=rem[g+1]:
                        a[k],a[k+1] = x,y
                        visit(k+2,left)
                return
            if k<m:
                top = min(isqrt(h),a[k-1]) if equal[k] else isqrt(h)
                for x in range(-isqrt(h),top+1):
                    a[k] = x
                    visit(k+1,h-x*x)
                return
            for v,t in zip(chosen,target):
                if sum(x*y for x,y in zip(a,v))!=t:
                    return
            # On fresh coordinates choose the sign positive, then order.
            for twos in range(h//4+1):
                v = a+[2]*twos+[1]*(h-4*twos)
                chosen.append(v)
                extend(depth+1,len(v))
                chosen.pop()

        visit(1,G[i][i]-w[i]**2)

    extend(0,13)
    require(len(results)==1, "uniqueness")
    return counts, results.pop()


# These ordered pairs only assign row numbers and signs after enumeration.
KEYS = [[1,1],[6,-5],[7,15],[28,9],[-14,-13],[-14,-13],[0,32],[0,32],[70,-5],[64,-44],[-64,-44],[20,45],[-48,54],[63,0],[-56,36],[-45,0],[-45,0],[10,15],[10,15],[105,40],[0,-80],[0,-80],[-21,27],[-21,27]]


def label(answer):
    rows = list(answer)
    out = []
    for key in KEYS:
        options = [(tuple(s*x for x in v),j) for j,v in enumerate(rows)
                   for s in [1,-1] if [s*x for x in v[:2]]==key]
        require(bool(options), "numbering")
        v,j = min(options)
        out.append(list(v))
        rows.pop(j)
    require(not rows and canonical(out)==answer,"numbering check")
    verify_matrix(out)
    return out


if __name__ == "__main__":
    counts,res = embeddings()
    print("nodes by depth", *counts)
    print("distinct signed row patterns 1")
    print("row t a b x e f y u z r R h H j J k K")
    ans = label(res)
    for j,v in enumerate(ans,1):
        print(j,*v)
    corrupt = [r[:] for r in SHORT]
    corrupt[0][0] += 1
    reject(setup,corrupt)
    reject(verify_matrix,ans[:-1])
    corrupt = [r[:] for r in ans]
    corrupt[1][0] += 1
    reject(verify_matrix,corrupt)
    reject(verify_matrix,[ans[1],ans[0]]+ans[2:])
    print("negative checks 4")
