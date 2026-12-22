"use strict";
// Arithmetic for ordered.tex. The elementary interval, affine majorant
// and total-degree routines are adapted from the independent review466.
// Changed routines for single hits, chain losses, packing and subset counts.
function expect(test,why) { if(!test) throw Error(why); }
const S=14500000,W=14300000,R=25114736,H=100000000,B=135935;
const N=2048, M=64, r=60, L=360*r, D=12*N;
const {floor,min,max,ceil,abs}=Math;
function div(x,y) { // toward minus infinity
  let t=floor(x/y);
  if (t*y>x) t--;
  else if ((t+1)*y<=x) t++;
  return t;
}
function up(x,y) {return -div(-x,y);}
function mul(a,b,c,d) {
  return [div(min(a*c,b*c,a*d,b*d),S),up(max(a*c,b*c,a*d,b*d),S)];
}
function integers(a) {return a.trim().split(/\s+/).map(Number);}
const T=[0,1,2,3,4,6], degrees=Array.from({length:360},(_,k)=>k);
function pairs(z,E,K) {
  // The first ray in a chain has angle zero.
  function directed(i,j,g) {
    let a=0;
    for(let k=0;k<T[i];k++) for(let h=0;h<=j;h++)
      a+=z[(g+L*3+(h-k-2)*60*r)%L];
    return a;
  }
  function benefit(i,j,g){
    if(!i||!K)return 0;
    let v=0; 
    for(let p=0;p<=i;p++){
      const t=i===5||p>0&&p<i?2:p===0?0:1;
      for(let q=0;q<=j;q++)v+=E[t][(g+L*3+(q-p)*60*r)%L];
    }
    return v;
  }
  const A={};
  for(let i=0;i<6;i++){
    expect(directed(i,i,0)===0 && directed(i,i,-1)===0,"own spokes");
    for(let j=i;j<6;j++){
      // Sum forward and reflected full intervals before projection.
      const p=Array.from({length:L},(_,g)=>{
        const value=directed(i,j,g)+directed(j,i,-g-1);
        const discount=benefit(i,j,g)+benefit(j,i,-g-1);
        return value-(K?div(discount,2*K-2):0);
      });
      const b=degrees.map(k=>max(p[k*r],p[(k*r+L-1)%L]));
      const d=degrees.map(k=>{
        const x=b[k],y=b[(k+1)%360];
        let err=0;
        for(let v=0;v<r;v++) {
          const t=y>=x?v:v+1;
          err=max(err,p[r*k+v]*r-x*(r-t)-y*t);
        }
        return up(err,r);
      });
      const nodes=degrees.map(k=>b[k]+max(d[k],d[(k+359)%360]));
      for(let g=0;g<L;g++) {
        for(const t of [g,g+1]){
          const k=floor(t/r)%360,u=t%r;
          expect(nodes[k]*(r-u)+nodes[(k+1)%360]*u >= p[g]*r,"linear majorant");
        }
      }
      A[i*10+j]=nodes;
    }
  }
  return A;
}
function choose(n,k) {
  let r=1;
  for(let j=0;j<k;j++) r=r*(n-j)/(j+1);
  return r;
}
function cap(n,k){
  let z=934;
  for(let j=1;j<=16;j++)z=min(z,div(k*(k-1)+n*j*(j+1)/2,j));
  return z;
}
function total(n,q,witness=false){
  // Include the final degree-five positions. The array entry [d][s]
  // uses all actual degrees and records the best charge on sequences
  // with sum s ending at exactly d after the current prefix.
  const d0=5,d1=div(n-1,2),C=935;
  let F=new Int32Array((d1+1)*C).fill(-1);
  const path=[];
  F[d1*C]=0;
  let hi=0;
  for(let k=1;k<=n;k++){
    const now=new Int32Array(F.length).fill(-1);
    const from=witness?new Int16Array(F.length):null;
    const limit=min(cap(n,k),934-5*(n-k));
    for(let sum=5*(k-1);sum<=hi;sum++){
      let best=-1,arg=-1;
      for(let d=d1;d>=d0;d--){
        if(F[d*C+sum]>best){best=F[d*C+sum];arg=d;}
        if(best<0||sum+d>limit)continue;
        now[d*C+sum+d]=best+q[d];
        if(witness)from[d*C+sum+d]=arg;
      }
    }
    hi=limit;F=now;
    if(witness)path.push(from);
  }
  let best=-1,j=-1;
  for(let i=d0*C;i<F.length;i++)if(F[i]>best){best=F[i];j=i;}
  expect(best>=0,"feasible range");
  if(witness){
    let d=div(j,C),s=j%C;
    const list=[];
    for(let i=n-1;i>=0;i--){
      const v=path[i][d*C+s];
      expect(5<=d&&d<=v&&v<=d1&&s<=cap(n,i+1),"optimal prefix");
      list.unshift(d);
      s-=d;d=v;
    }
    expect(!s&&list.reduce((x,d)=>x+q[d],0)===best,"reconstruction");
    console.log("One optimal relaxed sequence",list.join(","));
  }
  return best;
}

function singles(){
 const D=12288,N=1024,M=32,n=600,l=n+2,U=16384;
 const trig=(mode,j)=>{
    const den=10000000000n*1440n,x=BigInt(j)*31415926535n;
    let v=x**BigInt(mode),b=den**BigInt(mode);
    for(let k=2+mode;k<=19;k+=2){
       let r=den*den*BigInt(k*(k-1));v=v*r+((k&2)?-1n:1n)*x**BigInt(k);b*=r;
    }
    expect(v>=0n&&v<=b,"trigonometric range");
    return [Number(v*BigInt(S)/b)-1, Number((v*BigInt(S)+b-1n)/b)+1];
 };
 const cos=[],sin=[];
 for(let j=0;j<=n;j++){cos.push(trig(0,j));sin.push(trig(1,j));}
 function side(sign){
   const P=Array.from({length:4},()=>new Float64Array(l*l)),Q=P.map(t=>new Float64Array(l*l));
   for(let i=0;i<N;i++){
     const j=i+1;
     const c=div(S*(D*D-j*j),D*D+j*j),C=up(S*(D*D-i*i),D*D+i*i);
     const a=div(2*S*D*i,D*D+i*i),A=up(2*S*D*j,D*D+j*j);
     const f=div(a*R,S),F=up(A*(R+1),S);
     const h=c-W,k=C-W,cap=up(S*(4*D+1100*j),100*D);
     const j0=div(3*h,2),j1=up(3*k,2),mass=up((S+C)*k,S);
     const cs=[],cu=[],vl=[],vu=[];
     for(let z=0;z<=n;z++){
       const [ca,cb]=cos[z],[sa,sb]=sin[z],u=sign===1?a:-A,v=sign===1?A:-a;
       let [cl,ch]=mul(c,C,ca,cb),[sl,sh]=mul(u,v,sa,sb);
       let [x,y]=mul(c,C,sa,sb),[X,Y]=mul(u,v,ca,cb);
       const [lo,hi]=mul(x+X,y+Y,R,R+1);
       cl-=sh;ch-=sl;cs.push(cl);cu.push(ch);
       vl.push(ch<=S/2?2*S:cl+lo);
       vu.push(cl<=S/2?2*S:ch+hi);
     }
     vl.push(4*S);vu.push(4*S);
     for(let t=0;t<M;t++){
       const m0=t-M/2,m1=m0+1;
       const dl=div(m0*(m0<0?k:h),M),du=up(m1*(m1<0?h:k),M);
       const xl=W/2-up(F,2)+dl,xh=W/2-div(f,2)+du;
       const top=min(cap,3*W-2*S-xl);
       const lo=max(dl-up(C-f,2),-du-up(C+F,2),-top-j1);
       const hi=min(du+up(C-f,2),-dl+up(C+F,2),top-j0);
       if(hi<=lo||xl>=3*W/2-S)continue;
       let lower=sign===1?lo+j0:-hi-j1,len=hi-lo+j1-j0;
       expect(len*mass<=S*S/35,"quadrature product");
       let left=0,right=0;while(cs[left]>xh+W/2)left++;while(cu[right]>xl+W/2)right++;
       expect(0<left&&left<=right&&right<=n,"cutoffs");
       for(let z=0;z<l;z++){
           let val0=max(0,min(len,vl[z]-W-xh-lower))*mass;
           let val1=max(0,min(len,vu[z]-W-xl-lower))*mass;
           let l0=val0%U,l1=val1%U,h0=(val0-l0)/U,h1=(val1-l1)/U;
           let i=left*l+z,j=right*l+z;
           P[0][i]+=h0;P[1][i]+=h1;P[2][j]+=h0;P[3][j]+=h1;
           Q[0][i]+=l0;Q[1][i]+=l1;Q[2][j]+=l0;Q[3][j]+=l1;
       }
     }
   }
   for(let k=0;k<4;k++)for(let i=l;i<l*l;i++){
     P[k][i]+=P[k][i-l];Q[k][i]+=Q[k][i-l];
   }
   // Reverse recursion, add this hit to an optimal terminal sequence.
   let a=new Float64Array(l*l),b=new Float64Array(l*l),ah=0,al=0;
   for(let j=n;j>0;j--){
      for(let i=0;i<j;i++){
        const p=max(i-1,0),r=j*l,s=p*l;
        let x0=P[0][r+j-1]-P[2][s+j-1],y0=Q[0][r+j-1]-Q[2][s+j-1];
        let best=-1,low=0;
        for(let k=j+1;k<l;k++){
          const y=Q[1][r+k]-Q[3][s+k]-y0+b[r+k];
          let add=floor(y/U);
          const x=P[1][r+k]-P[3][s+k]-x0+a[r+k]+add;
          const z=y-U*add;
          if(x>best||x===best&&z>low){best=x;low=z;}
        }
        expect(best>=0&&Number.isSafeInteger(best)&&best<1e14,"bounded prefix");
        a[i*l+j]=best;b[i*l+j]=low;
        if(!i&&(best>ah||best===ah&&low>al)){ah=best;al=low;}
      }
   }
   return BigInt(ah)*BigInt(U)+BigInt(al);
 }
 let p=side(1),q=side(-1);
 let denom=12n*1024n*32n*14500000n**2n*135935n;
 expect(p===14571058536414060n&&q===11738396099721859n,"single-hit calculation");
 expect((p+q)*1000n*100000000n<235n*denom,"one hit upper bound");
 console.log("Single-hit signed maxima",String(p),String(q),"sum below 0.235");
}
function table(rows){
 const a={};
 for(const line of rows.split("\n")){let [k,w,m]=integers(line);(a[k]??={})[w]=m}
 return a;
}
function dirloss(E){
 const A=Array.from({length:6},()=>Array(6));
 for(let i=0;i<6;i++)for(let j=0;j<6;j++){
   A[i][j]=degrees.map(t=>Array.from({length:i?i+1:0},(_,a)=>{
     let s=i===5||a>0&&a<i?2:a===0?0:1,m=1e9;
     for(let l=-60;l<60;l++){
        let x=0;for(let b=0;b<=j;b++)x+=E[s][(t*60+l+3600*(b-a)+43200)%21600];
        m=min(m,x);
     }
     return m;
   }));
 }
 return A;
}
function pack(E){
 const lows=Array.from({length:10800},(_,i)=>min(...E.map(t=>min(t[i],t[21599-i]))));
 const out=[];
 for(let k=1;k<=169;k++){
   let a=lows.findIndex(x=>x<k*100000);
   expect(a>0&&a<3600,"initial interval");
   let lim=floor(21600/a);
   let left=7200;
   expect(lows[left]<k*100000&&lows[10799]<k*100000,"unused endpoints");
   for(let right=7201;right<=10799;right++)if(lows[right]<k*100000){
     let rad=min(a,floor((right-left-1)/2));if(rad)lim=min(lim,floor(10800/rad));
     left=right;
   }
   out.push(lim);
 }
 return out;
}
function baseInputs(profile,endpointData,maxima,bounds,out){
 const E=[[],[],[]];
 for(let line of endpointData.split("\n").slice(1)){
   let v=integers(line);expect(v.length===3,"endpoint row");v.forEach((x,i)=>E[i].push(x))
 }
 const p=integers(profile);expect(E[2].length===21600&&p.length===21607,"table lengths");
 const z=p.slice(7),A=pairs(z,E,0),C=dirloss(E),m=table(maxima),bounds0=table(bounds),caps=pack(E);
 expect(out.split("\n").find(s=>s.startsWith("packing bounds"))==="packing bounds "+caps.join(" "),"packing");
 return {E,z,A,C,m,bounds0,caps};
}

function exactlists({A,C,bounds0}){
 const x=[0,0,0,0];let cases=0,check4=0,prune4=0;
 function ray(I,h){
    let tot=0;
    for(let p=0;p<h;p++)if(I[p])for(let i=0;i<=I[p];i++){
      let m=0;
      for(let q=0;q<h;q++)if(q!==p){
         const a=x[q]-x[p];
         m=max(m,C[I[p]][I[q]][a<0?a+360:a][i]);
      }
      tot+=m;
    }
    return tot;
 }
 for(let key of Object.keys(bounds0[3])){
   let I=Array.from(key,v=>+v-1),[a,b,c]=I;
   const u=A[10*a+b],v=A[10*a+c],w=A[10*b+c];
   let best=-1e12;
   for(x[1]=0;x[1]<360;x[1]++)for(x[2]=0;x[2]<360;x[2]++){
     let score=u[x[1]]+v[x[2]]+w[(360+x[2]-x[1])%360];
     best=max(best,2*score-ray(I,3));
   }
   expect(best<=2*bounds0[3][key],"triple "+key);
 }
 console.log("Triples",Object.keys(bounds0[3]).length);
 const K=[4,5,6,8,12,15],swap=new Map;
 function plus(i,j,l){
   const key=i*100+j*10+l;
   if(swap.has(key))return swap.get(key);
   const vi=A[10*i+l],vj=A[10*j+l];
   const p=degrees.map(d=>{
     let best=-1e12;
     for(let t=0;t<360;t++)best=max(best,vi[t]+vj[(t+360-d)%360]);
     return best;
   });
   swap.set(key,p);return p;
 }
 for(let word of Object.keys(bounds0[4])){
   let I=Array.from(word,v=>+v-1),[a,b,c,d]=I;
   const u=A[10*a+b],v=A[10*a+c],w=A[10*b+c];
   const e=A[10*a+d],f=A[10*b+d],h=A[10*c+d];
   const e0=max(...e),f0=max(...f),h0=max(...h),ef=plus(a,b,d),eh=plus(a,c,d),fh=plus(b,c,d);
   const goals=K.map(k=>bounds0[k][word]),scales=K.map(k=>2*(k-1));
   function possible(sum,penalty){
     for(let t=0;t<K.length;t++)if((sum-goals[t])*scales[t]>3*penalty)return true;
     return false;
   }
   cases+=6;
   for(let j=0;j<360;j++)for(let k=0;k<360;k++){
     x[1]=j;x[2]=k;
     const idx=(k-j+360)%360;
     const base=u[j]+v[k]+w[idx];
     const up=base+min(ef[j]+h0,eh[k]+f0,fh[idx]+e0);
     if(!possible(up,0)){prune4++;continue;}
     const cost=ray(I,3);
     if(!possible(up,cost)){prune4++;continue;}
     for(let l=0;l<360;l++){
       let score=base+e[l]+f[(l+360-j)%360]+h[(l+360-k)%360];
       if(possible(score,cost)){
         x[3]=l;check4++;
         if(possible(score,ray(I,4)))throw Error("quartet "+word+" "+x.join(","));
       }
     }
   }
 }
 console.log("Quartet bounds",cases,"three-angle prunings",prune4,"final scores",check4);
}
function fives({E,z,A,C}){
  function sum2(t,p){return degrees.map(i=>{
    let h=-1e12;for(let j=0;j<360;j++)h=max(h,t[j]+p[(j-i+360)%360]);
    return h;
  })}
  // A homogeneous configuration can start after a largest gap. Keep all
  // repetitions and order the remaining four angles cyclically.
  const h=A[11],E0=C[1][1].map(x=>x[0]),E1=C[1][1].map(x=>x[1]);
  const m2=sum2(h,h);
  expect(degrees.every(i=>h[i]===h[(360-i)%360]),'homogeneous evenness');
  let seen=0,test=0;
  for(let a=0;a<=180;a++)for(let b=a;b<=min(288,360-a);b++){
    const ab=b-a;
    const u=h[a]+h[b]+h[ab],l=max(a,ab);
    for(let c=b;c<=min(288,360-l);c++){
      const end=min(288,360-l,360-(c-b),floor((360+c)/2));
      if(end<c)continue;
      const v=u+h[c]+h[c-a]+h[c-b];
      const bound=v+min(m2[a]+m2[c-b],m2[b]+m2[c-a],m2[c]+m2[ab]);
      if(bound<=37500000)continue;
      const p0=max(E0[a],E0[b],E0[c]),p1=max(E1[a],E1[b],E1[c]),
        q0=max(E0[(360-a)%360],E0[ab],E0[c-a]),q1=max(E1[(360-a)%360],E1[ab],E1[c-a]),
        r0=max(E0[(360-b)%360],E0[(360-ab)%360],E0[c-b]),r1=max(E1[(360-b)%360],E1[(360-ab)%360],E1[c-b]),
        s0=max(E0[(360-c)%360],E0[(360+a-c)%360],E0[(360+b-c)%360]),
        s1=max(E1[(360-c)%360],E1[(360+a-c)%360],E1[(360+b-c)%360]);
      const d=p0+p1+q0+q1+r0+r1+s0+s1;
      if(5*(bound-37500000)<=2*d&&8*(bound-42000000)<=2*d&&14*(bound-47000000)<=2*d)continue;
      for(let e=c;e<=end;e++){
         seen++;
         let w=v+h[e]+h[e-a]+h[e-b]+h[e-c];
         if(5*(w-37500000)<=2*d&&8*(w-42000000)<=2*d&&14*(w-47000000)<=2*d)continue;
         let g=max(p0,E0[e])+max(p1,E1[e])+max(q0,E0[e-a])+max(q1,E1[e-a])+
             max(r0,E0[e-b])+max(r1,E1[e-b])+max(s0,E0[e-c])+max(s1,E1[e-c]);
         for(let t of [E0,E1])g+=max(t[(360-e)%360],t[(360+a-e)%360],t[(360+b-e)%360],t[(360+c-e)%360]);
         test++;
         if(5*(w-37500000)>2*g||8*(w-42000000)>2*g||14*(w-47000000)>2*g)throw Error("five homogeneous "+[a,b,c,e]);
      }
    }
  }
  console.log("Five two-chains. Remaining angles",seen,"exact scores",test);
  for(const [k,limit] of [[6,44000000],[9,49500000],[15,54500000]]){
    const p=pairs(z,E,k),v=p[1],w=p[11],vw=sum2(v,w),ww=sum2(w,w);
    expect(degrees.every(i=>w[i]===w[(360-i)%360]),'mixed evenness');
    let counts=0,prunes=0,best=-Infinity;
    for(let a=0;a<360;a++)for(let b=a;b<360;b++){
       const base=v[a]+v[b]+w[b-a];
       for(let c=b;c<360;c++){
          const total=base+v[c]+w[c-a]+w[c-b];
          if(total+min(vw[a]+ww[c-b],vw[b]+ww[c-a],vw[c]+ww[b-a])<=limit){prunes++;continue;}
          for(let d=c;d<360;d++){
             counts++;best=max(best,total+v[d]+w[d-a]+w[d-b]+w[d-c]);
          }
       }
    }
    expect(best<=limit,"mixed five "+k);
    console.log("One singleton plus four two-chains, knot",k,"pruned",prunes,"scores",counts,"largest remaining",best);
  }
}
function stars({m,bounds0:n,caps},report){
  const sk=[2,3,4,6,9,15,0],short=[3,4,5,6,8,12,15,0];
  n[0]=m[0];
  const five={6:{22222:37500000,12222:44000000},9:{22222:42000000,12222:49500000},15:{22222:47000000,12222:54500000}};
  function mix(data,idx,k,key){
    if(data[k])return data[k][key];
    let a=0;
    while(idx[a+1]&&idx[a+1]<k)a++;
    const p=idx[a],q=idx[a+1],u=q?(p-1)*(q-k):p-1,v=q?(q-1)*(k-p):k-p;
    const y=data[p][key]*u+data[q][key]*v;
    expect(Number.isSafeInteger(y)&&u>0&&v>0,"interpolation");
    return up(y,u+v);
  }
  let vals={};
  for(let k=2;k<=42;k++){
    const q={};
    for(let word in m[min(4,k)]){
      q[word]=mix(m,sk,k,word);
      if(k>=3&&n[min(k,4)][word]!==undefined)q[word]=min(q[word],mix(n,short,k,word));
    }
    if(k<5){vals[k]=q;continue;}
    const fivevals={};
    function all(prefix,start){
      if(prefix.length===5){
        let x=0;
        for(let j=0;j<5;j++)x+=q[prefix.slice(0,j)+prefix.slice(j+1)];
        if(k<=15&&five[6][prefix])x=min(x,3*mix(five,[6,9,15],max(k,6),prefix));
        fivevals[prefix]=x;return;
      }
      for(let j=start;j<=6;j++)all(prefix+j,j);
    }
    all("",1);vals[k]=fivevals;
  }
  const cut=Array.from({length:94},(_,v)=>50000*caps.reduce((a,h)=>a+max(v-h,0),0));
  const prices=Array(94).fill(0),n0=Array(7).fill(0);
  let count=0;
  function visit(i,d,k,t){
    if(i<=6){
      for(let j=0;d+i*j<=42;j++){n0[i]=j;visit(i+1,d+i*j,k+j,t+T[i-1]*j);}
      return;
    }
    if(d<5)return;count++;
    const v=d-n0[1],den=k<5?2:6*choose(k-2,3);
    let sum=0;
    function subsets(j,left,key,freq){
      if(!left){sum+=2*freq*vals[k][key];return;}
      if(j<=6)for(let h=0;h<=min(n0[j],left);h++)
        subsets(j+1,left-h,key+String(j).repeat(h),freq*choose(n0[j],h));
    }
    if(k>=2)subsets(1,min(k,5),"",1);
    const outside=35545537*(v-t)+38390315*(t-v/2);
    const score=den*outside+min(sum,den*(23500000*t-cut[v]));
    expect(Number.isSafeInteger(score)&&Number.isSafeInteger(sum),"integral cost");
    prices[d]=max(prices[d],up(score,den*100000));
  }
  visit(1,0,0,0);
  for(let d=43;d<=93;d++)prices[d]=up((38390315+47000000)*d-2*cut[d],200000);
  expect(count===41011&&report.split("\n").find(x=>x.startsWith("prices "))==="prices "+prices.slice(5).join(" "),"all vertex bounds");
  console.log("Stars",count,"prices",prices.slice(5).join(","));
  let best=0,n0best=[];
  for(let n=11;n<=186;n++){
    let v=total(n,prices);if(v>best){best=v;n0best=[];}if(v===best)n0best.push(n);
  }
  expect(best===228807&&n0best.includes(87),"maximum");
  total(87,prices,true);
  let paired=467n*10270161n*2000n+1779531n*BigInt(best);
  expect(paired===9999499523517n&&paired<10000000000000n,"final score");
  console.log("Packing and all orders passed. Maximum",best,"at",n0best.join(","),"sum",String(paired)+"/2000000000000");
}
function verify(profile,endpointData,maxima,bounds,report){
  singles();
  const d=baseInputs(profile,endpointData,maxima,bounds,report);
  console.log("Packing thresholds",d.caps.length,"from",d.caps[0],"through",d.caps[d.caps.length-1]);
  exactlists(d);fives(d);stars(d,report);console.log("PASS");
}
if(typeof require==="function"&&typeof process!=="undefined"){
  const fs=require("node:fs"),path=require("node:path");
  const base=process.argv[2]||path.resolve(__dirname,"../../lower/eighty-six/five/ordered");
  const args=["../bands/profile.dat","../clean/endpoint.dat","../clean/maxima.txt","bounds.txt","vertex.txt"];
  verify(...args.map(f=>fs.readFileSync(path.join(base,f),"utf8").replace(/\r/g,"").trimEnd()));
}
