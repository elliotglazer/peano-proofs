// Independent integer replay of the angular bound in five/bands.
// In memory call reviewBands(profileText, maximaText).
// An optional command-line entry is included at the end of this file.
"use strict";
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
function enclosure(mode,j) {
  // Evaluate Taylor with a common denominator and exact powers.
  const den=10000000000n*360n*60n;
  const a=BigInt(2*j+1)*31415926535n;
  let n=a**BigInt(mode),b=den**BigInt(mode);
  for(let i=2+mode;i<=15;i+=2) {
    const d=BigInt(i*(i-1))*den*den;
    b*=d; n=n*d + ((i&2)?-1n:1n)*a**BigInt(i);
  }
  expect(n>=0n && n<=b,"Taylor");
  return Number(n*BigInt(S)/b);
}
function trig() {
  const c=Array(L),s=Array(L),den=10000000000n*360n*60n;
  const radius=Number((BigInt(S)*31415926535n+den-1n)/den)+2;
  for(let j=0;j<45*r;j++) {
    let a=enclosure(0,j),b=enclosure(1,j);
    for(let u=0;u<4;u++) {
      const x=u*90*r+j,y=(u+1)*90*r-1-j;
      c[x]=a; s[x]=b;
      c[y]=(u%2?-b:b); s[y]=(u%2?-a:a);
      [a,b]=[-b,a];
    }
  }
  return [c,s,radius];
}
function cells() {
  expect(R*R<3*S*S && 3*S*S<(R+1)**2,"sqrt(3)");
  let one=0n,two=0n;
  const rows=[];
  for(let i=0;i<N;i++) {
    const j=i+1;
    // Each trig numerator here is below 2^53.
    const c=div(S*(D*D-j*j),D*D+j*j), C=up(S*(D*D-i*i),D*D+i*i);
    const a=div(2*S*D*i,D*D+i*i), A=up(2*S*D*j,D*D+j*j);
    const f=div(a*R,S),F=up(A*(R+1),S);
    const h=c-W,k=C-W;
    const p=div(S*(4*D+1100*i),100*D),P=up(S*(4*D+1100*j),100*D);
    const j0=div(3*h,2),j1=up(3*k,2);
    const w=div((S+c)*h,S),v=up((S+C)*k,S);
    expect(h>=0 && k<=S/70 && w>=0 && v<=S/35,"weights");
    const X=[],Y=[],x=[],y=[];
    let rowMin=Infinity,rowMax=-Infinity,low=Infinity,high=-Infinity,len=0,len2=0;
    for(let q=0;q<M;q++) {
      const l=q-M/2,m=l+1;
      const dl=div(l*(l<0?k:h),M),du=up(m*(m<0?h:k),M);
      const xl=W/2-up(F,2)+dl,xh=W/2-div(f,2)+du;
      const xh2=W/2-div(f,2)-dl;
      expect(xl>0 && xh2>0,"positive X");
      // The reduction on the two sides needs a lower bound only.
      const y0=max(du-div(c-F,2),-dl-div(c+f,2));
      const y1=min(dl+div(c-F,2),-du+div(c+f,2));
      const cap=min(p,3*W-2*S-xh),cap2=min(p,3*W-2*S-xh2);
      const bot=max(y0,-cap-j0),top=min(y1,cap-j1);
      if (xh<3*W/2-S) {
        len+=max(0,top-bot);
        if(xh2<3*W/2-S) len2+=max(0,min(top,cap2+j0)-max(bot,-cap2+j1));
      }
      // Empty columns do not enter the angular calculation.
      if(xl>=3*W/2-S) continue;
      const upper=min(P,3*W-2*S-xl);
      const lo=max(dl-up(C-f,2),-du-up(C+F,2),-upper-j1);
      const hi=min(du+up(C-f,2),-dl+up(C+F,2),upper-j0);
      if(hi<=lo) continue;
      X.push(xh); x.push(xl); y.push(lo); Y.push(hi);
      rowMin=min(rowMin,xl);rowMax=max(rowMax,xh); low=min(low,lo); high=max(high,hi);
    }
    expect(len<=6*M*S/5 && len2<=len,"length");
    one+=BigInt(len*w); two+=BigInt(len2*w);
    if(x.length) rows.push({c,C,a,A,j0,j1,v,x,X,y,Y,rowMin,rowMax,low,high});
  }
  const norm=BigInt(D)*BigInt(M)*BigInt(S)**2n*BigInt(B);
  const scale=BigInt(H)**2n;
  return {rows,norm,scale,single:H-Number(one*scale/norm),double:H-Number(two*scale/norm)};
}
function raw(rows,cc,ss,rad) {
  const A=cc-rad,B=cc+rad,U=ss-rad,V=ss+rad;
  let sum=0n;
  for(const row of rows) {
    const {c,C,a,j0,j1,v,x,X,y,Y,rowMin,rowMax,low,high}=row;
    const [cl,ch]=mul(c,C,A,B),[sl,sh]=mul(a,row.A,U,V);
    const ex=cl-sh,ey=ch-sl,u=max(0,rowMin+ex,-rowMax-ey);
    if(u>W/2) continue;
    const [a0,a1]=mul(c,C,U,V),[b0,b1]=mul(a,row.A,A,B);
    const vl=j0+div((a0+b0)*((a0+b0)<0?R+1:R),S);
    const vu=j1+up((a1+b1)*((a1+b1)>0?R+1:R),S);
    if(low>=W-u-vl || high<=-W+u-vu) continue;
    let len=0;
    for(let j=0;j<x.length;j++) {
      const off=max(0,x[j]+ex,-X[j]-ey);
      if(off<=W/2) len+=max(0,min(Y[j],W-off-vl)-max(y[j],-W+off-vu));
    }
    expect(len<=6*M*S/5,"row length");
    sum+=BigInt(len*v);
  }
  return sum;
}
function strip(profile) {
  const [c,s,radius]=trig();
  const {rows,norm,scale,single,double}=cells();
  const expected=integers(profile);
  expect(expected.length===L+7 && expected.slice(0,7).join()===[N,M,r,4,11,single,double].join(),"geometry");
  const original=[],z=[];
  for(let j=0;j<L;j++) original.push(raw(rows,c[j],s[j],radius));
  for(let j=0;j<L;j++){
    const pair=original[j]+original[(L+L/2-1-j)%L];
    z.push(Number((pair*scale+2n*norm-1n)/(2n*norm)));
    expect(z[j]===expected[j+7],"angle "+j+" observed "+z[j]+" expected "+expected[j+7]);
  }
  console.log("Two discounts",single,double,"grid values",z.length,"maximum",max(...z));
  return {z,single,double};
}
const T=[0,1,2,3,4,6], degrees=Array.from({length:360},(_,k)=>k);
function pairs(z) {
  // The first ray in a chain has angle zero.
  function directed(i,j,g) {
    let a=0;
    for(let k=0;k<T[i];k++) for(let h=0;h<=j;h++)
      a+=z[(g+L*3+(h-k-2)*60*r)%L];
    return a;
  }
  const A={};
  for(let i=0;i<6;i++){
    expect(directed(i,i,0)===0 && directed(i,i,-1)===0,"own spokes");
    for(let j=i;j<6;j++){
      // Sum forward and reflected full intervals before projection.
      const p=Array.from({length:L},(_,g)=>directed(i,j,g)+directed(j,i,-g-1));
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
function chain(z,maxima) {
  const A=pairs(z),Z={},C={},m={};
  let exact=0,covered=0;
  for(let i=0;i<6;i++)for(let j=i;j<6;j++) {
    const p=A[10*i+j];
    m[10*i+j]=Z[(i+1)*10+j+1]=max(...p);
    for(let k=j;k<6;k++){
      const q=A[10*i+k],s=A[10*j+k];
      let tri=0;
      C[100*i+10*j+k]=degrees.map(x=>{
        let best=0;
        for(let y=0;y<360;y++)best=max(best,q[y]+s[(y+360-x)%360]);
        tri=max(tri,p[x]+best);
        return best;
      });
      Z[(i+1)*100+(j+1)*10+k+1]=tri;
    }
  }
  for(let i=0;i<6;i++)for(let j=i;j<6;j++)for(let k=j;k<6;k++)for(let l=k;l<6;l++) {
    const a=A[10*i+j],b=A[10*i+k],c=A[10*j+k],d=A[10*i+l],e=A[10*j+l],f=A[10*k+l];
    const de=C[100*i+10*j+l],df=C[100*i+10*k+l],ef=C[100*j+10*k+l];
    const md=m[10*i+l],me=m[10*j+l],mf=m[10*k+l];
    let best=0;
    for(let u=0;u<360;u++){
      for(let v=0;v<360;v++){
        const w=(v-u+360)%360;
        const base=a[u]+b[v]+c[w];
        if(base+min(de[u]+mf,df[v]+me,ef[w]+md)<=best) {covered++;continue;}
        exact++;
        for(let t=0;t<360;t++)
          best=max(best,base+d[t]+e[(t+360-u)%360]+f[(t+360-v)%360]);
      }
    }
    Z[(i+1)*1000+(j+1)*100+(k+1)*10+l+1]=best;
  }
  const ls=maxima.trim().split(/\r?\n/);
  expect(ls.shift()==="own 0 0 0 0 0 0","own line");
  expect(ls.length===203 && Object.keys(Z).length===203,"complete table");
  for(const [k,line] of ls.entries()){
    const [h,v]=integers(line);
    expect(Object.keys(Z)[k]===String(h) && v===Z[h],"maximum "+line);
  }
  console.log("Majorized maxima",ls.length,"largest",max(...Object.values(Z)));
  console.log("Fourth-angle problems by exact search",exact,"by triangle pruning",covered);
  return Z;
}
function choose(n,k) {
  let r=1;
  for(let j=0;j<k;j++) r=r*(n-j)/(j+1);
  return r;
}
function stars(single,double,Z) {
  const terms=Object.entries(Z).map(([word,upper])=>{
    const freq=Array(6).fill(0); for(const t of word) freq[t-1]++;
    const factors=[]; for(let j=0;j<6;j++) if(freq[j]) factors.push([j,freq[j]]);
    return [word.length,factors,upper];
  });
  let count=0,minA=Infinity,minB=1,where;
  const n=Array(6).fill(0);
  function enumerate(j,d){
    if(j<6){
      for(n[j]=0;d+n[j]*(j+1)<=42;n[j]++) enumerate(j+1,d+n[j]*(j+1));
      return;
    }
    if (d<5) return;
    count++;
    const m=n.reduce((a,b)=>a+b),k=min(m,4);
    const t=n.reduce((a,b,i)=>a+b*T[i],0),e2=d-n[0],f2=2*t-e2;
    const cost=single*(e2-f2)+double*f2;
    const div=k<2 ? 1 : choose(m-2,k-2);
    let cross=0;
    for(const [len,factors,upper] of terms) {
      if(len!==k) continue;
      let ways=1;
      for(const [i,j] of factors) {
        if(n[i]<j) {ways=0;break;}
        ways*=choose(n[i],j);
      }
      cross+=ways*upper;
    }
    const margin=(2*(1060000*d*d+14210000*d+11600000)-cost)*div-2*cross;
    expect(Number.isSafeInteger(margin) && margin>=0,"degree "+d+" parts "+n);
    const denominator=2*div;
    if(margin/denominator<minA/minB) {minA=margin; minB=denominator; where=[d,...n];}
    expect(margin*2>=112221*denominator,"slack");
  }
  enumerate(0,0);
  expect(count===41011 && 2*minA===112221*minB,"partition sum");
  console.log("Stars",count,"least slack",minA+"/"+minB,"degree and parts",where.join(","));
}
function finish() {
  for(let m=459;m<=464;m++){
    const d2=2*(m+div(7140*18-4*(73*m-305*83),18));
    const u=1060000*d2+14210000*2*m+11600000*85;
    const denominator=2n*1000000000n*BigInt(H);
    const v=2n*10270161n*BigInt(m)*BigInt(H)+1779531n*BigInt(u);
    expect(v<5n*denominator,"final inequality");
    console.log("m",m,"degree squares",d2,"positive gap",(5n*denominator-v)+"/"+denominator);
  }
}

// Directed fixed-point arithmetic at 36 decimal places for one-edge bounds.
function constants(){
  const K=10n**36n;
  function q(a,b) {
    let t=a/b;
    if(t*b>a)t--;
    return t;
  }
  function ratio(a,b=1){return [q(K*BigInt(a),BigInt(b)),-q(-K*BigInt(a),BigInt(b))];}
  const add=(...z)=>z.reduce(([a,b],[c,d])=>[a+c,b+d],[0n,0n]);
  const neg=([a,b])=>[-b,-a];
  const sub=(a,b)=>add(a,neg(b));
  function mul(...args){
    return args.reduce(([a,b],[c,d])=>{
      const ar=[a*c,a*d,b*c,b*d].sort((x,y)=>x<y?-1:x>y?1:0);
      return [q(ar[0],K),-q(-ar[3],K)];
    },[K,K]);
  }
  function atan(d){
    let v=ratio(0);
    for(let k=0;k<24;k++) {
      const a=ratio(1,BigInt(2*k+1)*BigInt(d)**BigInt(2*k+1));
      v=add(v,k%2?neg(a):a);
    }
    return [v[0],v[1]+ratio(1,49n*BigInt(d)**49n)[1]];
  }
  const pi=sub(mul(ratio(16),atan(5)),mul(ratio(4),atan(239)));
  expect(pi[0]>31415926535n*10n**26n && pi[1]<31415926536n*10n**26n,"pi");
  const z=1732050807568877293527446341505872366n;
  expect(z*z<3n*K*K && (z+1n)**2n>3n*K*K,"sqrt 3");
  const sq=[z,z+1n],w=ratio(143,145),u=ratio(24,145),t=mul(ratio(2),atan(12));
  const h=sub(ratio(1),w),ww=mul(w,w);
  const I=add(mul(ratio(7,4),w,u),mul(sub(ratio(1,4),mul(ratio(2),ww)),t),
              mul(add(ratio(1,2),mul(ratio(2),ww)),pi,ratio(1,6)),
              neg(mul(sq,add(mul(ratio(5,4),ww),neg(mul(ratio(3,2),w)),ratio(1)))));
  const IB=mul(ratio(1,2),sub(sub(t,mul(w,u)),mul(sq,h,h)));
  const base=ratio(B,H),J=ratio(195079346632099n,524288000000000000n);
  const den=mul(pi,ww),P=10270160276n,Q=646215484n;
  expect(IB[0]>0n && IB[1]<base[0],"band upper integral");
  expect(mul(ratio(4),base)[1]<mul(ratio(1779531,1000000000),den)[0],"pB");
  expect(mul(ratio(4),sub(I,mul(ratio(1,2),IB)))[1]<mul(ratio(P,10n**12n),den)[0],"p");
  expect(mul(ratio(2),sub(IB,J))[1]<mul(ratio(Q,10n**12n),den)[0],"q");
  expect(P<10270161000n && 486n*P<5n*10n**12n,"common bound");
  const minEdges=[];
  for(let m=459n;m<=464n;m++) minEdges.push(1n+(5n*10n**12n-P*m)/Q);
  expect(minEdges.join()==="443,427,411,395,380,364","active edges");
  console.log("One-edge constants and triangular-edge bounds",minEdges.join(","));
}
function reviewBands(profile,maxima) {
  constants();
  const {z,single,double}=strip(profile);
  stars(single,double,chain(z,maxima));
  finish();
}
if(typeof process!=="undefined" && typeof require==="function") {
  const fs=require("node:fs");
  reviewBands(fs.readFileSync(process.argv[2],"utf8"),fs.readFileSync(process.argv[3],"utf8"));
}
