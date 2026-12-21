"""Exact arithmetic tests for the final overlapping-interval revision."""
from fractions import Fraction as Q
from check_rotations import check, exponential

m0=2**21
n=2**28
B=12288
w=32*B**2
J0=63*2**44
J1=2**39
e=259025
m=max(m0,3*e+1184)
h=(m-1).bit_length()
J=J0+J1*h
W=J+1400*m+4
omega=Q(83,10**6)

def cancellation(length=n,window1=1472,window2=10816):
    a,b=window1,window2
    check(a+b==B and 2*a<length and 2*b<length,'window lengths')
    delta=Q(197,1000)
    c=(Q(a*length,4*(length+2*a))*delta**2-Q(1,2))*Q(2,a-1)
    c0=Q(18737,10**6)
    test=lambda x:Q(b*length,2*(length+2*b)*(b-1))*x**2-Q(1,b-1)
    check(c>0 and test(c)>omega,'window contradiction')
    check(c>c0 and test(c0)>omega,'rounded window comparison')
    return c,test(c)

def multiplicities():
    # Left and right boundaries, both parities, and short and long windows.
    count=0
    for n0 in range(2,25):
        for a in range(2,14):
            windows=[range(q,q+2*a) for q in range(1-2*a,n0)]
            check(len(windows)<n0+2*a,'number of intervals')
            for x in range(n0):
                for y in range(x,n0,2):
                    actual=sum(x in W and y in W for W in windows)
                    check(actual==max(0,2*a-(y-x)),'overlap')
                    count+=1
    return count

def run():
    check(m==m0 and h==21 and W==1119855528902660 and W<2**50,'main exponent')
    check(2*J+2800*m+10<2**51,'coefficient bits')
    check(m0<2048*1184 and J0<2**62 and J1<2**43,'comparison')
    print('J =',J,'m =',m,'h =',h,'J + 1400m + 4 =',W)
    c,value=cancellation()
    print('Window C_0 =',c,'weighted average >=',value,'>',omega)
    print('Checked',multiplicities(),'overlap multiplicities in small cases.')
    check(10*n<2**(16*1024),'frequency lifts')
    check(4*n*(J0+J1*m0)<2**100 and n<2**(21*10),'rotation errors')
    check(16*n*n<2**64 and 8*(16*n*n)*4*32<2**100,'arc errors')
    # log p >= R, log H = 2^50 m(1+h) and R=2^(180m).
    # At m0 even replacing h by m is harmless. Increasing m one step
    # multiplies R by 2^180 and m(1+m) by less than four.
    check(2**50*m0*(1+m0)+200<2**100,'frequency scales')
    check(75*2**14+4<2**21 and 32*2**14*2==2**20,'log L')
    check(20*m0*(89+180*m0)<2**100,'D upper')
    check(4*B<2**16 and B>=8 and 2*B**2<2**29,'prime threshold')
    check(384*B**2+2*B**2*29<2**38 and 6*B*37<2**22,'inverse costs')
    check(w==9*2**29 and 16*B**3*14<2**51 and 128*B**3<2**51,'moment order')
    check(2**19*B*(B+1)<2*Q(271,100)**32,'rho')
    check(Q(1,2**20)+Q(1,2**19)+Q(72*w+36*B,2**47)<Q(1,180),'meeting boxes')
    check(Q(1,180)+Q(36,2**47)+Q(3,2**100)<Q(1,160),'sigma')
    check(Q(2,160)+Q(4+200*B*m0,2**100)<Q(1,32),'inverse range')
    check(4*2**38<=2**32*256 and m0//2**13==256,'small bottom')
    small=364+4*2**22+2*(200*2**14+36+2+4*2**14)+1+4
    check(small<2**26 and small+6*2**26<2**30 and 6*2**19<2**22,'small counts')
    check(omega/2>Q(1,2**17) and 3*omega/16>Q(1,2**16),'moment thresholds')
    print('Small remainder apart from denominators <=',small,'<',2**26)

    d=4*5**31
    v0=Q(9,2**40)
    elo,ehi=exponential(1,24)
    check(elo>Q(271,100) and ehi<3 and ehi**20<2**29,'e')
    check(exponential(11,66)[1]<60000,'exp 11')
    check(v0**2*d>=1 and v0*2**37>1,'unit probabilities')
    cap=Q(2801,100)
    left=Q(271,100)*11*28*2**13
    check(left**10>2**227,'line exponent')
    mgf=v0*cap*2**14*60000*Q(29,20)
    check(mgf<Q(327,1000),'moment generating function')
    check((Q(4,10)-mgf)*2**100>39,'extra digits')
    print('Line exponent > 45.4 minus',mgf)
    check(3*(2**14*d*57+1)<2**100,'difference count')
    check(75*2**14*57+1<2**27,'large denominator')
    other=400+2+4*2+2*(80+4*m0+200*B*m0+2**53+2**35)
    check(other<2**100 and 2*w*2<2**35,'remaining costs at m0')
    high=Q(4*w*45,2**30)+cap+Q(6,8)+Q(1,2**10)
    check(high<840,'parent exponent')
    check(Q(129,128)*(1+Q(1,2**100))<Q(101,100),'stage ratio')
    print('High count in units of 2^30 r <',high)
    check(J0*omega>85*2**30 and J1*omega>2**25,'effective sample')
    root=2*(1+B*(75*2**14+4)+2**21)
    check(root<29*2**30,'root count')
    check(Q(104,10)*85/cap-29>1,'root tail')
    check(Q(104,10)*85-Q(101,100)*840>1,'large transition')
    check(Q(4,10)*85-Q(840,28)>1,'stationary transition')
    check(Q(85,4)-2*(4+1)>8 and 2**25//4==2*2**22,'small transition')
    check(Q(809,1000)*Q(1299,100)-Q(145,100)/(2**40*omega)>Q(104,10),'large Markov')
    check(Q(28,100)-Q(145,100)/(2**76*omega*256)>Q(1,4),'small Markov')
    check(Q(47,100)*Q(9,10)-Q(145,100)/(2**40*omega)>Q(4,10),'change of scale')
    check(2**11*B**2*2*4<2**64 and 256*2**25>64 and 2**30>29*2**25,'union')
    print('Log root count <=',root,'R <',29*2**30,'R')
    for labels,definition in [('short exponent interval',{'length':2**15}),
                              ('equal windows',{'window1':6144,'window2':6144})]:
        try:
            cancellation(**definition)
        except ArithmeticError as err:
            check(str(err)=='window contradiction','unexpected invalid control')
            print('Rejected',labels)
        else:raise ArithmeticError('accepted '+labels)
    print('All final arithmetic checks passed.')

if __name__=='__main__':
    run()
