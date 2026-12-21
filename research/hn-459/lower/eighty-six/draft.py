"""Reconstruct the proposed exponent 42 article from the frozen exponent 46."""
from pathlib import Path
from hashlib import sha256
here=Path(__file__).resolve().parent

def build():
    s=(here.parent/'moment/final.tex').read_text(encoding='utf8')
    if sha256(s.encode()).hexdigest()!='942a09baa3e35edcff8d25c83268e9bf1e058eba55519837795a64d05e97f9c8':
        raise ArithmeticError('unexpected source')
    def rep(a,b,n=1):
        nonlocal s
        if s.count(a)!=n:
            raise ArithmeticError((a,s.count(a),n))
        s=s.replace(a,b)
    def span(a,b,c):
        nonlocal s
        i=s.index(a)
        j=s.index(b,i)
        s=s[:i]+c+s[j:]
    rep(r'J=63\cdot2^{40}+2^{35}h',r'J=127\cdot2^{35}+2^{33}(h-21)')
    rep('2^{46}','2^{42}',7)
    rep('2^{47}','2^{43}',2)
    rep('counting the overlapping blocks of','centring the valuations of the rational directions,\ncounting the overlapping blocks of')
    rep('and the use of overlapping intervals','a direct tail estimate from high moments and weighted overlapping intervals')
    rep('list the event of a large value is rare on the full progression.','list the high moment of the angular mean is small on the full progression.')
    rep('a frequent event on a parent\nlist to a rare event on a smaller one.','a large norm on a parent\nlist to a small norm on a shorter list.')
    rep('0.1972','0.1992',2)
    rep('1972/10000','1992/10000',3)
    rep(r'\delta&=197/1000,& n&=2^{28},&\omega&=83/10^6,&B&=12288,',r'\delta&=199/1000,& n&=2^{28},&\omega&=1/25000,&B&=6144,')
    rep('153366528','38344704')
    rep('2^{38}','2^{35}',4)

    # Centre the first indices without any additional denominator.
    rep('b^{a2^j}','b^{16\\cdot2^j}',1)
    rep('b^{-a2^j}','b^{-16\\cdot2^j}')
    rep(r'\prod_{j:i_j=1}B_j',r'\prod_{0\le j<\log M_t}B_j^{2i_j-1}')
    rep('For binary digits $i_j,l_j$ put','For binary digits $i_j,l_j$ put, on the list of scale $t$,')
    rep(r'U_{i,l}=',r'U_{i,l}^{(t)}=')
    rep(r'\mathcal U_t=(U_{i,l}:',r'\mathcal U_t=(U_{i,l}^{(t)}:')
    span(r'The two halves of $\mathcal U_{2t}$',r'\begin{equation}\label{cost}',r"""The two choices of the highest binary digit give
the two halves $B_{\log M_t}^{-1}\mathcal U_t$ and
$B_{\log M_t}\mathcal U_t$ of $\mathcal U_{2t}$.
Let $D[t]$ be $5^{16 M_t}$ times the product of the denominators
of all $G_j$ and of $C_j$ with $j<\log M_t$. The exponent of $b$
in $U^{(t)}_{i,l}$ is $32i-16(M_t-1)$, of magnitude below $16M_t$.
The denominator of $b^{e'}$ divides $5^{|e'|}$
by rationalization, also for negative exponents.
Thus $\mathcal U_t\subset D[t]^{-1}\ZZ[\ii]$,
$D[t]\mid D[R]$ and
""")
    rep(r'75 M_t+20m',r'38 M_t+20m')
    rep(r'v(c)+32i,\qquad v(\bar c)-32i .',r'v(c)+32i-16(M_v-1),\qquad v(\bar c)-32i+16(M_v-1) .')
    rep(r'75\cdot2^{14}R+20m',r'38\cdot2^{14}R+20m')
    rep(r'32\cdot2^{14}R\log5>2^{20}R',r'16\cdot2^{14}R\log5>2^{19}R')
    rep('Frequencies with many large values','Frequencies with a large moment')
    rep(r'If $\Pr_x(F_{t,\Theta}(x)>\omega/3)\ge2^{-6.12r_t}$ on the',
        r'If $\|F_{t,\Theta}\|_{2r_t}\ge2^{-18.21}$ on the')
    rep(r'Indeed $\omega/3>2^{-15.15}$ so','Indeed')
    rep(r'dividing $D[R]$. By aligned',r"""dividing $D[R]$. Indeed the fixed higher binary digits give a
power of $b$ of absolute exponent at most $16(M_R-M_t)$, and
the remaining factors are $C_j$ or their inverses for
$\log M_t\le j<\log M_R$. Thus the denominator of $C$ times
$D[t]$ divides $D[R]$. By aligned""")
    rep('large-value condition','moment condition',2)
    rep(r'2^{-27}R',r'2^{-28}R')
    rep(r'2^{20}R<\log L\le\log Q<(75\cdot 2^{14}+4)R<2^{21}R,',
        r'2^{19}R<\log L\le\log Q<(38\cdot 2^{14}+4)R<2^{20}R,')
    rep(r'32\cdot2^{14}R\log 5$',r'16\cdot2^{14}R\log 5$')
    rep(r'8\pi Q^D/G<0.001\omega',r'8\pi Q^D/G<10^{-5}\omega')
    rep(r"\Pr_x(F_{t,\Theta'}>\omega/3)\ge2^{-6.12r_t}",r"\|F_{t,\Theta'}\|_{2r_t}\ge2^{-18.21}")
    rep(r'2^{(2^{32}+2^{30}+2^{22}h)t}',r'2^{(2^{29}+2^{30}+2^{22}h)t}')
    rep(r'4\cdot2^{35}\le2^{32}t',r'4\cdot2^{35}\le2^{29}t')
    rep(r"\Pr_x(F_{\pi,\Theta'}>\omega/3)\ge2^{-6.12r}",r"\|F_{\pi,\Theta'}\|_{2r}\ge2^{-18.21}")
    rep(r'2^{21\cdot2^{30}r}',r'2^{5.24\cdot2^{30}r}')
    rep(r'Since $\omega/3>2^{-15.15}$, expanding',r'Expanding')
    rep('2^{180m-27}','2^{180m-28}')
    rep(r'r<21\cdot2^{30}r',r'r<5.24\cdot2^{30}r')
    rep(r'T=J\omega>5.35\cdot2^{30}+2^{21}h',
        r'T=J\omega=(127\cdot2^{35}+2^{33}(h-21))/25000')
    span('On the entire path call a test rare', 'The probability of any failure of the denominator',
         (here/'tail.tex').read_text(encoding='utf8'))
    span('The probability\nthreshold $2^{-6.12r}',r'\end{proof}',
         r"""The moment thresholds are positive rational powers of two.
""")
    span('% Two weighted applications of Cauchy--Schwarz.', 'Replace the retained real parts',
         (here/'weighted.tex').read_text(encoding='utf8'))
    rep(r'\tau=99/500$ and $\kappa=1-5\tau=1/100',r'\tau=1999/10000$ and $\kappa=1-5\tau=1/2000')
    rep('10100,11000','4002000,4020000')
    rep("11000 D'(y)+71000D'(y-u)","4020000 D'(y)+28100000D'(y-u)")
    rep('7+82000','7+32120000')
    rep('184000','72000000')
    rep('5.051','5.003',4)
    span('The savings here come from varying the','The factor $Q^{2NJ}$',r"""We vary the weights on the angular lists, centre the valuations
of the rational directions and count overlapping blocks of digits
on both sides of a valuation crossing. An efficient congruencing
estimate controls the scalar tests. We derive an exponential tail
directly from a high moment. Weighted overlapping intervals in the
cancellation argument permit long exponent progressions without
increasing the degrees of the scalar tests. """)
    rep('The moment thresholds are positive rational powers of two.',
        'The moment thresholds are algebraic, since their exponents in base two are rational.')
    return s

if __name__=='__main__':
    result=build()
    print(sha256(result.encode()).hexdigest())
    (here/'upper.tex').write_text(result,encoding='utf8',newline='\n')
