import numpy as np
from math import sqrt, acos,pi
def val(w,S=1e6,M=2048,K=48,angle=True):
 t=acos(w);u=sqrt(1-w*w);rho=sqrt(3)
 a=((1.75*w*u+(.25-2*w*w)*t+(2*w*w+.5)*pi/6-rho*(1.25*w*w-1.5*w+1)))
 q=(np.arange(M)+.5)[:,None]*t/M
 c=np.cos(q);s=np.sin(q);h=c-w;L=rho*s
 D=h*(np.arange(K)+.5)[None,:]/(2*K)
 y=(c+L)/2; z=(c-L)/2; f=w-L/2
 v=np.sqrt(3*(1-(f+D)**2))-w/2
 g=np.sqrt(3*(1-(f-D)**2))-w/2
 low=np.maximum(np.maximum(-y-D,-z+D),np.maximum(-v-1.5*h,-g+1.5*h))
 high=np.minimum(np.minimum(y-D,z+D),np.minimum(v-1.5*h,g+1.5*h))
 J=(np.maximum(0,high-low)*h*(2*h*S>=24*w)*((L>2*(1-w)+3*h) if angle else True)).mean()*t
 P=4*(a-J/2)/pi/w**2
 return 5/P
if __name__=='__main__':
 print('Exploratory midpoint quadrature. NumPy',np.__version__)
 for w in sorted([i/2000 for i in range(1954,1978)]+[143/145]):
  print(f'{w:.9f} {val(w):.6f} {val(w,angle=False):.6f}')
