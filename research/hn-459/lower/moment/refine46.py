"""Apply paired valuation counting to the complete congruencing revision."""
from pathlib import Path
from sys import argv
from hashlib import sha256
import assemble
here=Path(__file__).resolve().parent

def revise():
    s=assemble.revise()
    if sha256(s.encode()).hexdigest()!='36b2f4036367c60c51f2022a1ff6d03d91e128143c3a24bbdebd8ea6f0197b7c':
        raise ArithmeticError('intermediate source changed')
    def swap(old,new,n=1):
        nonlocal s
        if s.count(old)!=n:raise ArithmeticError((old,s.count(old),n))
        s=s.replace(old,new)
    def part(start,end,insert):
        nonlocal s
        a=s.index(start)
        b=s.index(end,a+1)
        s=s[:a]+insert+s[b:]
    swap('2^{2^{2^{47}}}','2^{2^{2^{46}}}',5)
    swap('J+1400m+4<2^{47}','J+1400m+4<2^{46}',2)
    swap('2J+2800m+10<2^{48}','2J+2800m+10<2^{47}')
    swap('2^{2^{2^{48}}}','2^{2^{2^{47}}}')
    swap(r'J=61\cdot2^{41}+2^{36}h',r'J=63\cdot2^{40}+2^{35}h')
    swap(r'weights on the angular lists, an explicit efficient congruencing',
         r"""weights on the angular lists, counting the overlapping blocks of
digits on both sides of a valuation crossing, an efficient congruencing""")
    start=s.index(r'Put $d_B=')
    end=s.index(r'\section{Blocks of rational directions}')
    moment=s[start:end]
    for x,y in [('9B/8+1)=169881600','65B/64+1)=153366528'),
                ('9k/8','65k/64'),('2^{11100}','2^{67100}'),
                ('2^{11101}','2^{67101}'),('2^{11000}','2^{67000}'),
                ('2^{10000}','2^{65536}'),('2^{10100}','2^{65600}'),
                ('2^{20200}','2^{131200}'),('{640}','{4096}'),
                ('640 batches','4096 batches'),('9/8','65/64'),
                (r'\frac98',r'\frac{65}{64}'),('{639}','{4095}'),
                ('exceeds $50t_0$','exceeds $60t_0$'),
                ('36t','50t'),('72w+36B','100w+50B')]:
        if x not in moment:raise ArithmeticError(x)
        moment=moment.replace(x,y)
    s=s[:start]+moment+s[end:]
    part(r'\begin{lemma}\label{avoidline}',r'\subsection*{Determinants and denominators}',
         (here/'line.tex').read_text(encoding='utf8'))
    part(r'For the uniform list $\mathcal U_t$, write',r'Take $D_C$',r"""For the uniform list $\mathcal U_t$, put $r_t=\lfloor4t/3\rfloor$
and let $\mathcal D_t$ be the set of differences $\Delta$ of
two sums of $r_t$ directions as in Lemma~\ref{avoidline} with
$u=t$. By the multiset bound,
\[
 |\mathcal D_t|\le\binom{dM_t+r_t}{r_t}^2
      \le \big(\mathrm e(d\,2^{14}+1)\big)^{2r_t}\le2^{244t}.
\]
Here $j!\ge(j/\mathrm e)^j$ follows by integrating $\ln x$.
""")
    swap(r'2^{364t_0}\big(1+2\log(2t_0D[t_0])',r'2^{488t_0}\big(1+2\log(3t_0D[t_0])')

    part(r'If $\Pr_x(F_{t,\Theta}',r'Given $\psi$ and $S$',r"""If $\Pr_x(F_{t,\Theta}(x)>\omega/3)\ge2^{-6.12r_t}$ on the
uniform progression, then there are two linearly independent
$\Delta\in\mathcal D_t$ with
\begin{equation}\label{bigsum}
            M_P(\Theta(\Delta))\ge2^{-36.45r_t}\ge2^{-50t}.
\end{equation}
Indeed $\omega/3>2^{-15.15}$ so
$\EE_x F_{t,\Theta}^{2r_t}\ge2^{-36.42r_t}$.
Expanding the power bounds this mean above by
$\EE_\Delta M_P(\Theta(\Delta))$ with the law in
Lemma~\ref{avoidline}. If all qualifying differences lie
on one rational line, this is at most
$2^{-36.45r_t-2}+2^{-36.45r_t}$, a contradiction since
$r_t\ge341$. The differences have rational coordinates, so
dependence would imply containment in such a line.

""")
    swap(r'32t_0D[t_0]^2 A2^{36t_0}',r'64t_0D[t_0]^2 A2^{50t_0}',2)
    swap(r'absolute value at most $2t_0D[t_0]$',r'absolute value at most $3t_0D[t_0]$')
    swap(r"F_{t,\Theta'}>3\omega/16)\ge2^{-3.9t}",r"F_{t,\Theta'}>\omega/3)\ge2^{-6.12r_t}")
    part(r'The difference $\Delta$ of two independent sums of $t$',r'Each image is on the scalar grid',r"""By \eqref{bigsum} there are two independent differences
in $\mathcal D_t$ with $M_P(\Theta'(\Delta))\ge2^{-50t}$.
""")
    swap('+200m+36t+84','+200m+50t+84')
    swap('1+8A2^{36t}','1+8A2^{50t}')
    swap('most $364t$ bits','most $488t$ bits')
    swap('2(2tD[t])^2','2(3tD[t])^2')
    swap(r'2+4\log(2tD[t])',r'2+4\log(3tD[t])')
    swap(r'M=2^{14}u,\qquad r=\lfloor u\rfloor',
         r'M=2^{13}u,\qquad r=\lfloor4u/3\rfloor')
    swap('index is at most $1/M$','index is at most $1/(2M)$')
    swap(r'$r\le u<1.01r$',r'$0.75r\le u<0.753r$')
    swap('2^{20000}','2^{100000}')
    swap(r'>3\omega/16)\ge2^{-3.9r}',r'>\omega/3)\ge2^{-6.12r}')
    swap(r'2^{24\cdot2^{30}r}',r'2^{21\cdot2^{30}r}')
    swap(r'3\omega/16>2^{-16}',r'\omega/3>2^{-15.15}')
    swap(r'2^{-35.9r}',r'2^{-36.42r}')
    swap(r'2^{-36r}',r'2^{-36.45r}',2)
    swap(r'2^{-36r-2}',r'2^{-36.45r-2}')
    swap('2^{11101}','2^{67101}',2)
    swap(r'\rho\log L+72wr',r'\rho\log L+72.9wr')
    swap(r'(144w+2^9+6\cdot2^{22}+2^{20})r<24\cdot2^{30}r',
         r'(145.8w+2^9+6\cdot2^{22}+2^{20})r<21\cdot2^{30}r')
    swap(r'T=J\omega>10\cdot2^{30}+2^{22}h',r'T=J\omega>5.35\cdot2^{30}+2^{21}h')
    swap(r'with $r=t$ at uniform lists',r'with $r=r_t$ at uniform lists')
    swap(r'0.189\omega)<2^{-3.9r}',r'0.335\omega)<2^{-6.12r}')
    swap(r'M_P\ge2^{-36t_0}',r'M_P\ge2^{-50t_0}')
    part(r'$0.999\omega$ and satisfies',r'The probability of any failure of the denominator',r"""$0.999\omega$ and satisfies
\[
           \Pr_x(F>0.336\omega)<2^{-6.12r}.
\]
For a fixed test satisfying this last bound, reaching such
an empirical mean requires at least $0.663T$ indices above
$0.336\omega$. For the count $X$ of those indices, independence
gives $\EE 2^{6.05r X}\le\exp(J2^{-0.07r})$. Hence the probability
is at most $2^{-4Tr}$ by Markov's inequality, since $r\ge341$
and $6.05\cdot0.663-(\log\mathrm e)2^{-23}/(341\omega)>4$.

For the root the logarithm of the number of tests is
\[
      2\log(GD[R])<28.25\cdot 2^{30}R
\]
by \eqref{sel-Lbounds} and \eqref{cost}. The tail exponent is
$4Tr_R>28.5\cdot2^{30}R$, since $r_R>1.333R$.
For a rare child on the large-list path of parameter $r$, the
parent count has logarithm at most $21\cdot1.01\cdot2^{30}r$
by \eqref{sel-ratio}. Here $4T>21.4\cdot2^{30}$. For a small child
of scale $t$ the parent is a uniform list at scale $2t\le a$.
We use Claim~\ref{sel-small} for that parent, and
\[
          4Tr_t-2(2^{32}+2^{30}+2^{22}h)t>2^{30}t .
\]
In each case the tail exponent exceeds the logarithmic cost
by more than $2^{27}$ times the corresponding parameter.
There are at most $B^2$ polynomials. A large stage with lower
scale $t$ has 128 steps and two choices of favoured half,
and all child parameters are at least $t$. Thus after counting
both children at each step, the total failure probability is
at most
\[
            2^{11} B^2\sum_{j=256}^\infty 2^{-2^{27}j}<1/4 .
\]

""")
    swap('obtained $2^{2^{2^{63}}}$ vertices with',
         'obtained a bound of $2^{2^{2^{63}}}$ vertices with')
    swap('in the style\nof Wooley. All estimates needed here are included.',
         r"""following the method of
Wooley's \emph{Vinogradov's mean value theorem via efficient
congruencing}. All estimates needed here are included.""")
    swap('specified halves. \n','specified halves.\n')
    swap('and all phases there are rational in turns.',
         r"""and all phases there are rational in turns. The probability
threshold $2^{-6.12r}$ is the positive $25$th root of
$2^{-153r}$.""")
    return s

if __name__=='__main__':
    result=revise()
    output=here/'final.tex'
    if argv[1:]==['--write']:
        output.write_text(result,encoding='utf8',newline='\n')
    elif result!=output.read_text(encoding='utf8'):
        raise ArithmeticError('changed output')
    print('Final source',sha256(result.encode()).hexdigest())
