"""Complete revision with efficient congruencing, from the overlapping-interval manuscript."""
from pathlib import Path
from hashlib import sha256
from sys import argv
here=Path(__file__).resolve().parent
base=here.parent
pin='00c970d7625d79f054ed07058d35ad72a8cf8c655164e464c44908abf32cf1be'

def revise():
    s=(base/'double.tex').read_text(encoding='utf8')
    if sha256(s.encode()).hexdigest()!=pin:raise ArithmeticError('unexpected base source')
    def swap(old,new,n=1):
        nonlocal s
        if s.count(old)!=n:raise ArithmeticError((old,s.count(old),n))
        s=s.replace(old,new)
    def part(start,end,insert):
        nonlocal s
        a=s.index(start)
        b=s.index(end,a+1)
        s=s[:a]+insert+s[b:]
    swap('2^{2^{2^{50}}}','2^{2^{2^{47}}}',5)
    swap('J+1400m+4<2^{50}','J+1400m+4<2^{47}',2)
    swap('2J+2800m+10<2^{51}','2J+2800m+10<2^{48}')
    swap('2^{2^{2^{51}}}','2^{2^{2^{48}}}')
    swap(r'J=63\cdot2^{44}+2^{39}h',r'J=61\cdot2^{41}+2^{36}h')
    swap(r"""weights on the angular lists, using a different moment order
for large lists and applying the cancellation argument over
overlapping intervals.""",
         r"""weights on the angular lists, an explicit efficient congruencing
estimate for the scalar tests, and the use of overlapping intervals
in the cancellation argument.""")
    i=s.index(r'Put $w=32B^2')
    j=s.index(r'Set',s.index(r'\end{proof}',i))
    segment=s[i:j]
    moment=segment[segment.index('For the denominator'):segment.index(r'\begin{proof}')]
    moment=moment.replace('2^{2^{52}}','2^{2^{11100}}').replace('2^{2^{53}}','2^{2^{11101}}')
    header=r"""Put $d_B=B(B+1)/2$, $\rho=2^{-40}$ and
\[
              w=B(9B/8+1)=169881600 .
\]
"""
    eff=(here/'efficiency.tex').read_text(encoding='utf8')
    s=s[:i]+header+moment+eff+'\n'+s[j:]
    swap(r'2^{2^{52}}L^\rho',r'2^{2^{11100}}L^\rho')
    swap(r'2^{52}+2w+B\log(100B)',r'2^{11100}+2w+B\log(100B)')

    part(r'\begin{lemma}\label{avoidline}',r'\begin{proof}',r"""\begin{lemma}\label{avoidline}
Give each group of a list of directions probability at most
$1/M$, distributing the mass uniformly within that group.
Suppose $M=2^{14}u$ with $u\ge256$ and write $r=\lfloor u\rfloor$.
For $2r$ independent directions with this distribution and
any fixed rational line through the origin, the probability
that the sum of the first $r$ directions minus the sum of the
last $r$ is on the line is at most $2^{-36r-2}$.
\end{lemma}
""")
    swap(r'Expose the $2t$ indices',r'Expose the $2r$ indices')
    i=s.index('Let $p_i$ be the group probabilities')
    j=s.index(r'\end{proof}',i)
    mgf=s[i:j].replace('11MX','14MX').replace('exp(11)','exp(14)').replace('11\\mathrm','14\\mathrm').replace(
        '60000','1203000').replace('45.4r','36.48r').replace('0.327r','0.237r').replace(
        r'28r\le u<28.01r',r'r\le u<1.01r').replace(
        'this proves the claim.',r'and $r\ge256$, this proves the claim.')
    part(r'where $u=2^{-36}$.',r'\end{proof}',r"""where we use
$v_0=9\cdot2^{-40}$ in place of $u$ in this last bound, since
$v_0^2d\ge1$.

"""+mgf)
    swap(r"""$d^{-(K'-1)/2}\le u^{K'-1}$
where we use
$v_0=9\cdot2^{-40}$ in place of $u$ in this last bound, since""",
         r"""$d^{-(K'-1)/2}\le v_0^{K'-1}$
where $v_0=9\cdot2^{-40}$, since""")
    swap(r"""Write $\mathcal D_t$ for the possible values of $\Delta$ in
Lemma~\ref{avoidline}.""",
         r"""For the uniform list $\mathcal U_t$, write $\mathcal D_t$ for
the possible differences $\Delta$ of two sums of $t$ directions
as in Lemma~\ref{avoidline} with $u=t$.""")
    swap(r'>\omega/2)\ge2^{-t}',r'>3\omega/16)\ge2^{-3.9t}',2)
    swap(r'2^{-35t-2}',r'2^{-36t-2}',2)
    swap(r'2^{-35t}',r'2^{-35.9t}',2)
    swap(r'Indeed $\EE_x F_{t,\Theta}^{2t}',r'Indeed $3\omega/16>2^{-16}$ so $\EE_x F_{t,\Theta}^{2t}')
    part(r'r=\lfloor u/28\rfloor',r'\begin{selection}\label{sel-high}',r"""r=\lfloor u\rfloor .
\]
The largest probability of a group index is at most $1/M$.
At a uniform dyadic list of scale $v$ we have $u=v$.
Throughout this large-list argument, $r\le u<1.01r$ and
$r\ge a>2^{20000}$.

""")
    swap(r'2^{-13r}',r'2^{-3.9r}',3)
    swap(r'2^{840\cdot2^{30}r}',r'2^{24\cdot2^{30}r}')
    swap(r'F^{2r}\ge2^{-45r}',r'F^{2r}\ge2^{-35.9r}')
    swap(r'By Claim~\ref{sel-line}',r'By Lemma~\ref{avoidline}')
    swap(r'2^{-45r-2}',r'2^{-36r}')
    swap(r'2^{-45r-1}',r'2^{-36r-2}+2^{-36r}')
    swap(r'v/r<57',r'v/r<3',2)
    swap(r"""2^{53}+
                  \rho\log L+9\cdot2^{30}(45r+2)""",
         r"""2^{11101}+
                  \rho\log L+72wr""")
    part(r'Here $\rho\log L\le2^{29}a',r'\end{proof}',r"""Here $\rho\log L\le2^8 a\le2^8r$ by \eqref{sel-Lbounds},
and $\log D[v]\le2^{22}r$ by \eqref{cost} since $v/r<3$
and $r\ge a$. The terms $400r+2+4\log(2r)+2(80+4\log m+
D\log A+2^{11101})$ have sum below $2^{20}r$, since
$r\ge2^{180m-27}$ and $m\ge2^{21}$. The total is at most
\[
       (144w+2^9+6\cdot2^{22}+2^{20})r<24\cdot2^{30}r .
\]
""")
    swap(r'T=J\omega>85\cdot2^{30}+2^{25}h',r'T=J\omega>10\cdot2^{30}+2^{22}h')
    swap(r'On the path from $R$ through $a$ call a test rare if',
         r'On the entire path call a test rare if, with $r=t$ at uniform lists of scale $t$,')
    part(r'At $a$ repeat the same test',r'The last test must be rare if','')
    swap('according to its criterion.','according to its scale.')
    swap('At the repeated node it determines one.','')
    part(r'$0.999\omega$ and satisfies, respectively,',r'The probability of any failure of the denominator',r"""$0.999\omega$ and satisfies
\[
           \Pr_x(F>0.190\omega)<2^{-3.9r}.
\]
For a fixed test satisfying this last bound, reaching such
an empirical mean requires at least $0.809T$ indices above
$0.190\omega$. For the count $X$ of those indices, independence
gives $\EE 2^{3.8r X}\le\exp(J2^{-0.1r})$. Hence the probability
is at most $2^{-3Tr}$ by Markov's inequality, since $r\ge256$
and $3.8\cdot0.809-(\log\mathrm e)2^{-25}/(256\omega)>3$.

For the root the logarithm of the number of tests is
\[
      2\log(GD[R])<29\cdot2^{30}R
\]
by \eqref{sel-Lbounds} and \eqref{cost}. The tail exponent is
$3TR>30\cdot2^{30}R$. For a rare child on the large-list path
of parameter $r$, the parent count has logarithm at most
$24\cdot1.01\cdot2^{30}r$ by \eqref{sel-ratio}, also below
the tail exponent by more than $2^{30}r$. For a small child
of scale $t$ the parent is a uniform list at scale $2t\le a$.
We use Claim~\ref{sel-small} for that parent, and
\[
            3T-2(2^{32}+2^{30}+2^{22}h)>2^{30}.
\]
There are at most $B^2$ polynomials. A large stage with lower
scale $t$ has 128 steps and two choices of favoured half,
and all child parameters are at least $t$. Thus after counting
both children at each step, the total failure probability is
at most
\[
            2^{11} B^2\sum_{j=256}^\infty 2^{-2^{30}j}<1/4 .
\]

""")
    return s

if __name__=='__main__':
    result=revise()
    output=here/'double.tex'
    if argv[1:]==['--write']:
        output.write_text(result,encoding='utf8',newline='\n')
    elif result!=output.read_text(encoding='utf8'):
        raise ArithmeticError('changed output')
    print('Final source',sha256(result.encode()).hexdigest())
