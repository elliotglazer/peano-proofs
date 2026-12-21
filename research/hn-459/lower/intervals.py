"""Second revision of the planar selection proof. Called from revision.py."""
from pathlib import Path

def improve(s):
    def swap(x,y,n=1):
        nonlocal s
        if s.count(x)!=n:
            raise ArithmeticError((x,n,s.count(x)))
        s=s.replace(x,y)

    swap('2^{2^{2^{54}}}','2^{2^{2^{50}}}',5)
    swap(r'$J+1400m+4<2^{54}$',r'$J+1400m+4<2^{50}$',2)
    swap('2^{55}','2^{51}',2)
    swap(r'm=\max\{2^{19},3e+1184\}',r'm=\max\{2^{21},3e+1184\}')
    swap(r'J=63\cdot2^{48}+2^{42}h',r'J=63\cdot2^{44}+2^{39}h')
    swap(r'$m=778259$, $h=20$',r'$m=2^{21}$, $h=21$')
    swap(r'm\le512(3e+1184)',r'm\le2048(3e+1184)')
    swap(r"""The lower bound is the companion result \cite[Theorem~1]{Lower}.
It also shows that every planar point set requiring six colours
determines at least $458$ unit pairs.""",r"""The lower bound is due to \cite[Theorem~1]{Lower}.
The present revision of that paper \cite[Theorem~1]{companion}
also shows that every finite planar point set requiring at least
six colours determines at least $459$ unit pairs.""")
    swap(r'\bibitem{Lower}',r"""\bibitem{companion}
\emph{Five-colourings of planar point sets with few unit distances},
companion paper in this volume, 2026.
\bibitem{Lower}""")
    swap('weights on the angular lists and using a different moment order\nfor large lists.',
         """weights on the angular lists, using a different moment order
for large lists and applying the cancellation argument over
overlapping intervals. The latter change permits long exponent
progressions without increasing the degrees of the scalar tests.""")
    swap(r'n&=2^{15},&\omega&=2^{-16},&B&=2^{14}',
         r'n&=2^{28},&\omega&=83/10^6,&B&=12288')
    swap(r'D=l+r\le B=n/2',r'D=l+r\le B')
    swap(r'w=32B^2=2^{33}',r'w=32B^2=9\cdot2^{29}')
    swap(r'\rho=\rho_{32B}<2^{-18}',
         r'\rho=\rho_{32B}\le d_B\exp(-32)<2^{-19}')
    swap(r't_0\ge64',r't_0\ge256')
    swap(r'\log q<96B',r'\log q<6B\log(4B)',2)
    swap(r'\log q\ge96B',r'\log q\ge6B\log(4B)',2)
    swap('The exceptional powers cost at most',
         r'Since $6B\log(4B)<96B$, the exceptional powers cost at most')
    swap(r'p_0&=2^{450m}D[R]D_S,\qquad Q=AL,\qquad p=Qp_0,',
         r'p&=2^{450m}D[R]D_S,\qquad Q=AL,')
    swap('2^R p_0^2 D_C W_0','2^R p D_C W_0')
    swap(r'apart from $2\log D[R]$',r'apart from $\log D[R]$')
    swap(r'Thus $\log Q<2^{22}R$, $\log p<2^{23}R$.',
         r"""Thus $\log Q<2^{21}R$ and $\log p<2^{21}R$.
Also $\log p\ge 32\cdot2^{14}R\log5>2^{20}R$ by the power of
five in $D[R]$.""")
    swap(r'since $Q^2/p=Q/p_0$ is a multiple of',
         r'since $Q/p$ is a multiple of $W_0D_C$ and $Q^2/p$ a multiple of')
    swap(r'$Q/p_0$, and',r'$Q^2/p$, and')
    swap(r'a=2^{-26}R',r'a=2^{-27}R')
    swap(r'\log Q-2\log D[R]',r'\log Q-\log D[R]')
    swap(r'2^{21}R<\log L\le\log Q<(150\cdot 2^{14}+4)R<2^{22}R',
         r'2^{20}R<\log L\le\log Q<(75\cdot 2^{14}+4)R<2^{21}R')
    swap(r'2\log D[R]\ge64\cdot2^{14}R\log 5',
         r'\log D[R]\ge32\cdot2^{14}R\log 5')
    swap(r'(2^{34}+2^{30}+2^{22}h)t',r'(2^{32}+2^{30}+2^{22}h)t')
    swap(r'\eqref{cost}, $t\ge64$, and $m<2^{14}t$.',
         r"""\eqref{cost}, $t\ge256$, and $m<2^{14}t$. Indeed
$4\cdot2^{38}\le2^{32}t$, the six denominator terms cost at most
$6(2^{26}+2^{19}h)t$, and all other terms total less than
$2^{26}t$.""")
    swap(r'u/19\rfloor',r'u/28\rfloor')
    swap(r'19r\le u<19.01r',r'28r\le u<28.01r',2)
    swap(r'2^{-44r',r'2^{-45r',4)
    swap(r'below $-44.28r$',r'below $-45.4r$')
    swap(r'below $0.222r$',r'below $0.327r$')
    swap(r'\omega/4)\ge2^{-8r}',r'3\omega/16)\ge2^{-13r}')
    swap(r'is at most $2^{91\cdot2^{34}r}$',r'is at most $2^{840\cdot2^{30}r}$')
    swap(r'Expanding $\EE_x F^{2r}\ge2^{-45r}$',
         r'Since $3\omega/16>2^{-16}$, expanding $\EE_x F^{2r}\ge2^{-45r}$')
    swap(r'v/r<39',r'v/r<57',2)
    swap(r'2^{34}(44r+2)',r'9\cdot2^{30}(45r+2)')
    swap(r'\rho\log L\le2^{30}a\le 19.01\cdot2^{30}r',
         r'\rho\log L\le2^{29}a\le 28.01\cdot2^{29}r')
    swap(r'\log D[v]\le 2^{26} r',r'\log D[v]\le 2^{27} r')
    swap(r'r\ge a/20',r'r\ge a/29')
    swap(r'In units of $2^{34}r$',r'In units of $2^{30}r$')
    swap(r'88+2\cdot19.01/16+6/256+2^{-14}<91',
         r'810+28.01+6/8+2^{-10}<840')
    swap(r'T=J\omega=63\cdot2^{32}+2^{26}h',
         r'T=J\omega>85\cdot2^{30}+2^{25}h')
    swap(r'0.251\omega',r'0.189\omega')
    swap(r'0.252\omega',r'0.190\omega',2)
    swap(r'2^{-8r}',r'2^{-13r}',2)
    swap(r'2^{-5.92Tr}',r'2^{-10.4Tr}')
    swap(r'0.747T',r'0.809T')
    swap(r'7.99r X',r'12.99r X')
    swap(r'2^{-Tt/6}',r'2^{-Tt/4}')
    swap(r'2^{tX/2}',r'2^{0.7tX}')
    swap(r'\exp(J2^{-t/2})',r'\exp(J2^{-0.3t})')
    swap(r'2^{-Ta/3}',r'2^{-0.4Ta}')
    swap(r'2\log(GD[R])<19\cdot 2^{32}R',
         r'2\log(GD[R])<29\cdot 2^{30}R')
    swap(r'5.92\cdot63\cdot2^{32}R/19.01',
         r'10.4\cdot85\cdot2^{30}R/28.01')
    swap(r'91\cdot1.01\cdot2^{34}r',r'840\cdot1.01\cdot2^{30}r')
    swap(r'5.92T\ge 5.92(63/4)2^{34}>93\cdot 2^{34}',
         r'10.4T>10.4\cdot85\cdot2^{30}=884\cdot 2^{30}')
    swap(r'(91/19)2^{34}a',r'(840/28)2^{30}a')
    swap(r'(63/12)2^{34}a',r'34\cdot2^{30}a')
    swap(r'T/6-2(2^{34}+2^{30}+2^{22}h)>2^{32}',
         r'T/4-2(2^{32}+2^{30}+2^{22}h)>2^{33}')
    swap(r'$n^2$ polynomials',r'$B^2$ polynomials')
    swap(r'least $t/20$',r'least $t/29$')
    swap(r'2^{11} n^2\sum_{j=64}',r'2^{11} B^2\sum_{j=256}')
    i=s.index(r'Apply this to $\mathcal A=\mathcal B$')
    j=s.index(r'But $\mathcal B_{D-1}^{(2)}',i)
    w=(Path(__file__).resolve().parent/'windows.tex').read_text(encoding='utf8')
    s=s[:i]+w+'\n'+s[j:]
    return s
