"use strict";
// Second verification of the 466-pair bound, without importing the
// generating programs. Derived from the local review86 routines.
// Use with bands/profile.dat, clean/endpoint.dat, clean/maxima.txt,
// clean/degrees.txt, in that order. These are plain integer tables.
function incidents(){
function ck(x,t){if(!x)throw Error(t);}
const I=n=>Array.from({length:n},(_,j)=>j);
const bits=I(256).map(x=>I(8).filter(i=>x&(1<<i)));
const pairs=n=>I(n).flatMap(i=>I(n-i-1).map(t=>[i,t+i+1]));
const ind=(a,m)=>bits[m].every(i=>!(a[i]&m));
const adjacent=(a,i,j)=>!!(a[i]&(1<<j));
const perms=A=>A.length?A.flatMap(v=>perms(A.filter(w=>v!==w)).map(p=>[v,...p])):[[]];
function settings(shape){
 const n=shape.reduce((a,b)=>a+b,0),P=pairs(n);
 let k=0;const blocks=shape.map(b=>I(b).map(()=>k++));
 const bad=Array(n).fill(0);
 for(const B of blocks)for(const i of B.slice(1)){bad[i]|=1<<(i-1);bad[i-1]|=1<<i;}
 const aut=[];
 for(const p of perms(I(shape.length)))if(p.every((a,j)=>shape[a]===shape[j]))
   for(let m=0;m<1<<shape.length;m++)aut.push(p.flatMap((a,j)=>m&(1<<j)?blocks[a].slice().reverse():blocks[a]));
 const cover=[];
 for(let m=0;m<(1<<n);m++)if(bad.every((w,i)=>!!(w&~m)===!!(m&(1<<i))))cover.push(m);
 return {n,P,bad,aut,cover,blocks,shape};
}
function grow(H){
 const {n,P,bad,aut,shape}=H;
 if(shape.length===1)return [bad];
 const prev=grow(settings(shape.slice(0,-1))),N=prev[0].length;
 const X=P.filter(([i,j])=>!adjacent(bad,i,j)),masks=Array.from({length:n},()=>Array(n));
 X.forEach(([i,j],t)=>masks[i][j]=masks[j][i]=1<<t);
 const cols=X.filter(([i,j])=>i<N&&j>=N);
 const maps=aut.map(p=>X.map(([i,j])=>masks[p[i]][p[j]]));
 const seen=new Set(),ans=[];
 for(let b of prev){
   let pre=0;for(let [i,j] of X)if(j<N&&adjacent(b,i,j))pre|=masks[i][j];
   outer:for(let m=0;m<(1<<cols.length);m++){
     let a=b.concat(bad.slice(N)),c=pre;
     for(let r=m;r;r&=r-1){const [i,j]=cols[31-Math.clz32(r&-r)];a[i]|=1<<j;a[j]|=1<<i;c|=masks[i][j];}
     if(seen.has(c))continue;
     for(let [i,j] of P){
       const B=bits[a[i]&a[j]];
       if(B.length>2||B.length===2&&adjacent(a,i,j)&&adjacent(a,B[0],B[1]))continue outer;
     }
     for(const p of maps){let y=0;for(let r=c;r;r&=r-1)y|=p[31-Math.clz32(r&-r)];seen.add(y);}
     ans.push(a);
   }
 }
 return ans;
}
function colourings(H,a){
 let out=[];
 function choose(c,z,j){
   if(j===H.blocks.length){out.push(c);return;}
   const B=H.blocks[j];
   for(let d=0;d<Math.min(4,z+1);d++){
     if(B.every(i=>bits[a[i]].every(h=>c[h]!==d)))choose(c.concat(B.map(()=>d)),Math.max(z,d+1),j+1);
   }
 }
 choose([],0,0);return out;
}
function cuts(H,a){
 const out=[];
 for(const m of H.cover){
    if(ind(a,m))return null;
    for(let u=m;u;u=(u-1)&m){
       let v=m^u;
       if(u<v&&ind(a,u)&&ind(a,v))out.push(bits[u].flatMap(i=>bits[v].map(j=>[Math.min(i,j),Math.max(i,j)])));
    }
 }
 return out;
}
const diff=(a,b)=>a.map((v,j)=>v-b[j]);
const plus=(a,b)=>a.map((v,j)=>v+b[j]);
function relation(H,a){
 // Apply each new affine identity to the symbolic positions by substitution.
 // Use common integer scaling, never a rational approximation.
 let X=I(H.n).map(i=>I(H.n).map(j=>+(i===j)));
 for(let [i,j] of H.P){
    const c=bits[a[i]&a[j]];
    if(c.length!==2||i>c[0])continue;
    const w=diff(plus(X[i],X[j]),plus(X[c[0]],X[c[1]]));
    const p=w.findIndex(t=>t);
    if(p<0)continue;
    X=X.map(u=>u.map((v,r)=>v*w[p]-u[p]*w[r]));
    ck(X.every(z=>z.every(v=>Number.isSafeInteger(v)&&Math.abs(v)<1e6)),"exact affine elimination");
 }
 if(new Set(X.map(x=>x.join())).size<H.n)return null;
 const E=new Set();
 for(let [i,j] of H.P)if(adjacent(a,i,j)){E.add(diff(X[i],X[j]).join());E.add(diff(X[j],X[i]).join());}
 for(let [i,j] of H.P)if(!adjacent(a,i,j)&&E.has(diff(X[i],X[j]).join()))return null;
 return {X,E};
}
const code=([i,j,k,d])=>(((8*i+j)*9+(k+1))*4+d);
function demands(a,c,rows,w,strict){
 const selected=new Map(w.map(([i,j,k,d])=>[i*8+j,d]));
 const R=new Map();
 for(let cut of rows){
    const known=new Set();
    for(let [i,j] of cut){
      known.add(selected.get(8*i+j));
      for(let k of bits[a[i]&a[j]])known.add(c[k]);
    }
    nextColour:for(let d=0;d<4;d++)if(!known.has(d)){
      let opts=[];
      for(let [i,j] of cut)if(c[i]!==d&&c[j]!==d&&!selected.has(8*i+j)){
         const B=bits[a[i]&a[j]];
         if(!B.length&&strict)continue nextColour;
         if(B.length<2)opts.push([i,j,B.length?B[0]:-1,d]);
      }
      opts.sort((x,y)=>code(x)-code(y));R.set(opts.map(code).join(),opts);
    }
 }
 const out=[];
 function lex(x,y){if(x.length!==y.length)return x.length-y.length;for(let j=0;j<x.length;j++){if(code(x[j])!==code(y[j]))return code(x[j])-code(y[j]);}return 0;}
 for(const r of Array.from(R.values()).sort(lex)){
   if(!strict&&out.some(t=>t.every(s=>r.some(u=>code(s)===code(u)))))continue;
   out.push(r);
 }
 return out;
}
function witnesses(H,a,c,rows,geo){
 const {X,E}=geo,L=demands(a,c,rows,[],true),pos=new Map(),excluded=new Set(),out=[];
 for(let row of L)for(let w of row)if(!pos.has(code(w))){
   const [i,j,k,d]=w,z=diff(plus(X[i],X[j]),X[k]);
   pos.set(code(w),z);
   if(X.some((x,u)=>x.join()===z.join()||c[u]===d&&E.has(diff(x,z).join())))excluded.add(code(w));
 }
 function walk(R,chosen){
   if(!R.length){out.push(chosen.slice().sort((x,y)=>code(x)-code(y)));return;}
   const options=t=>{
      const z=pos.get(code(t));
      return !excluded.has(code(t))&&chosen.every(w=>{
         const x=pos.get(code(w));
         return w[3]===t[3]?!E.has(diff(x,z).join()):x.join()!==z.join();
      });
   };
   let r=null;
   for(const row of R){
     const p=row.filter(options);if(!p.length)return;
     let take=!r||r.length>p.length;
     if(r&&r.length===p.length)for(let i=0;i<p.length;i++){
        let c=code(p[i])-code(r[i]);if(c){take=c<0;break;}
     }
     if(take)r=p;
   }
   for(const w of r){
     walk(R.filter(row=>!row.some(t=>code(w)===code(t))),chosen.concat([w]));
     excluded.add(code(w));
   }
   for(const w of r)excluded.delete(code(w));
 }
 walk(L,[]);return out;
}

// Additional exact check using the independent incidence routine in review86.
function classify(){
 let survivors=0;
 for(const shape of [[3,2,2],[4,2]]){
   const H=settings(shape);
   let n=0,d=0,p=0,q=0,m=0;
   for(let a of grow(H)){
      const forced=H.P.filter(([i,j])=>adjacent(H.bad,i,j) && (a[i]&a[j]));
      if(forced.length<2)continue;
      n++;
      const R=cuts(H,a);if(!R)continue;
      d++;
      const G=relation(H,a);if(!G)continue;
      p++;
      for(let c of colourings(H,a)){
         q++;
         if(!witnesses(H,a,c,R,G).length)continue;
         m++;survivors++;
         // Each forced path-edge shares its middle endpoint with the
         // other. Its active equilateral apices are the endpoints of
         // one additional forced bad edge and are distinct.
         ck(shape[0]===3 && forced.length===3,"surviving shape");
         const A=bits[a[0]&a[1]],B=bits[a[1]&a[2]];
         ck(A.length===1 && B.length===1 && A[0]!==B[0] &&
           A[0]>=3&&B[0]>=3&&adjacent(H.bad,A[0],B[0]),"consecutive rays");
         console.log("Surviving graph",a.join(),"colours",c.join(),
                     "four rays from 1",[0,A[0],B[0],2].join());
      }
   }
   const tests=[n,d,p,q,m];
   ck(tests.join()===(shape[0]===3?"522,198,110,154,1":"20,7,4,4,0"),"counts");
   console.log("Shapes",shape.join(),"counts",tests.join());
 }
 ck(survivors===1,"survivor count");
}
classify();
}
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

// Endpoint intervals, using only the directed division, trigonometric
// grid and constants from the independent review86 calculation.
function integralRoot(n){
  let r=floor(Math.sqrt(n));
  if(r*r>n)r--;
  if((r+1)*(r+1)<=n)r++;
  expect(Number.isSafeInteger(n)&&r*r<=n&&(r+1)*(r+1)>n,"floor root");
  return r;
}
function sectors(){
  const rows=[];
  let outside=0n;
  for(let i=0;i<N;i++){
    const j=i+1;
    const c=div(S*(D*D-j*j),D*D+j*j),C=up(S*(D*D-i*i),D*D+i*i);
    const a=div(2*S*D*i,D*D+i*i),A=up(2*S*D*j,D*D+j*j);
    const f=div(a*R,S),F=up(A*(R+1),S);
    const h=c-W,k=C-W;
    const p=div(S*(4*D+1100*i),100*D),P=up(S*(4*D+1100*j),100*D);
    const j0=div(3*h,2),j1=up(3*k,2);
    const w=div((S+c)*h,S),v=up((S+C)*k,S);
    const x0=[],x1=[],y0=[],y1=[],lo=[],hi=[];
    let len=0,use=0;
    for(let q=0;q<M;q++){
      const l=q-M/2,m=l+1;
      const dl=div(l*(l<0?k:h),M),du=up(m*(m<0?h:k),M);
      x0.push(W+dl-up(C,2));x1.push(W+du-div(c,2));
      y0.push(max(du-div(c-F,2),-dl-div(c+f,2)));
      y1.push(min(dl+div(c-F,2),-du+div(c+f,2)));
      // Outer box for the first apex. The second uses index M-1-q.
      const xl=W/2-up(F,2)+dl,xh=W/2-div(f,2)+du;
      const upper=min(P,3*W-2*S-xl);
      lo.push(max(dl-up(C-f,2),-du-up(C+F,2),-upper-j1));
      hi.push(xl<3*W/2-S?min(du+up(C-f,2),-dl+up(C+F,2),upper-j0):lo[q]);
      len+=max(0,hi[q]-lo[q]);
      // Inner part admitting no possible same-cell unit neighbour.
      expect(3*xl>S,"farther corner");
      const cap=min(p,3*W-2*S-xh);
      const z=integralRoot(3*(S*S-(xh+W/2)**2))-W/2;
      const edge=min(cap,z);
      if(xh<3*W/2-S)use+=max(0,min(y1[q],edge-j1)-max(y0[q],-edge-j0));
    }
    expect(len<=6*M*S/5 && use<=len,"outer and inactive area");
    outside+=BigInt(v*len)-BigInt(w*use);
    const joint0=[],joint1=[];
    for(let j=0;j<M;j++){
       joint0.push(max(lo[j],-hi[M-1-j]));
       joint1.push(min(hi[j],-lo[M-1-j]));
    }
    rows.push({c,C,a,A,f,F,w,x0,x1,y0,y1,lo,hi,joint0,joint1,
               xmin:min(...x0),xmax:max(...x1)});
  }
  const den=BigInt(D)*BigInt(M)*BigInt(S)**2n*BigInt(B);
  const n0=15468435124257179n,d0=44952978063360000n;
  expect(outside*BigInt(H)*d0===den*n0 && n0*1000n<d0*345n,"active cap");
  console.log("Single apex volume fraction",n0+"/"+d0,"strictly below 345/1000");
  return {rows,den};
}
function endpoint(table) {
  expect(table.trim().startsWith("left right both"),"header");
  const targets=integers(table.trim().split("\n").slice(1).join("\n"));
  expect(targets.length===3*L,"angle table size");
  const {rows,den}=sectors(),[C,Sine,rad]=trig();
  const t=[];
  for(let j=0;j<L;j++){
    const a=C[j]-rad,b=C[j]+rad,d=Sine[j]-rad,e=Sine[j]+rad;
    let p=0n,q=0n,h=0n;
    for(const row of rows){
      const {c,C,f,F,w,x0,x1,y0,y1,lo,hi,joint0,joint1,xmin,xmax}=row;
      const [cl,ch]=mul(c,C,a,b),[sl,sh]=mul(row.a,row.A,d,e);
      const ux=cl-sh,vx=ch-sl;
      // At most one of the cells centred at 0 and 2W can be entered.
      const offset=xmin+ux<=W/2 ? 0 : 2*W;
      if(xmax+vx<offset-W/2||xmin+ux>offset+W/2)continue;
      expect(offset>0 || xmax+vx<3*W/2,"two centres");
      const [sa,sb]=mul(row.a,row.A,a,b),[ca,cb]=mul(c,C,d,e);
      const [v0,v1]=mul(sa+ca,sb+cb,R,R+1);
      const zl=up(F,2)-v0-W,zr=div(f,2)-v1+W;
      let u=0,v=0,z=0;
      for(let i=0;i<M;i++){
        const x=max(offset-x0[i]-ux,x1[i]+vx-offset);
        if(x>W/2)continue;
        const l=max(y0[i],zl+x),r=min(y1[i],zr-x);
        if(r<=l)continue;
        // Count the complement by removing intersection with the
        // outer interval, even if this interval is empty.
        const k=M-1-i;
        u+=r-l-max(0,min(r,hi[i])-max(l,lo[i]));
        v+=r-l-max(0,min(r,-lo[k])-max(l,-hi[k]));
        z+=r-l-max(0,min(r,joint1[i])-max(l,joint0[i]));
      }
      if(u)p+=BigInt(u*w);
      if(v)q+=BigInt(v*w);
      if(z)h+=BigInt(z*w);
    }
    t.push([p,q,h]);
  }
  const E=[[],[],[]];
  for(let j=0;j<L;j++)for(let b=0;b<3;b++){
      const num=(t[j][b]+t[L-1-j][b===2?2:1-b])*BigInt(H)**2n;
      const n=Number(num/(2n*den));
      expect(n===targets[3*j+b],"endpoint "+[b,j,n,targets[3*j+b]]);
      E[b].push(n);
  }
  console.log("Endpoint entries",L*3,"maxima",E.map(a=>max(...a)).join());
  return E;
}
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
function chain(z,E,maxima,K) {
  const A=pairs(z,E,K),Z={},C={},m={};
  let exact=0,covered=0;
  for(let i=0;i<6;i++)for(let j=i;j<6;j++) {
    const p=A[10*i+j];
    m[10*i+j]=Z[(i+1)*10+j+1]=max(...p);
    for(let k=j;k<6;k++){
      const q=A[10*i+k],s=A[10*j+k];
      let tri=-Infinity;
      C[100*i+10*j+k]=degrees.map(x=>{
        let best=-Infinity;
        for(let y=0;y<360;y++)best=max(best,q[y]+s[(y+360-x)%360]);
        tri=max(tri,p[x]+best);
        return best;
      });
      Z[(i+1)*100+(j+1)*10+k+1]=tri;
    }
  }
  if(!K||K>3)for(let i=0;i<6;i++)for(let j=i;j<6;j++)for(let k=j;k<6;k++)for(let l=k;l<6;l++) {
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
  const target=Object.fromEntries(maxima.trim().split(/\r?\n/).map(integers)
            .filter(([k])=>k===K).map(([,h,v])=>[h,v]));
  const ls=Object.keys(Z).filter(h=>h.length===(K===2||K===3?K:4));
  expect(ls.length===Object.keys(target).length,"maximum list");
  for(const key of ls)expect(Z[key]===target[key],"maximum "+[K,key,Z[key],target[key]]);
  console.log("Knot",K,"entries",ls.length,"fourth angles",exact,"pruned",covered,
              "min and max",min(...Object.values(target)),max(...Object.values(target)));
  return target;
}

function choose(n,k) {
  let r=1;
  for(let j=0;j<k;j++) r=r*(n-j)/(j+1);
  return r;
}
function prices(A,s,b,transcript){
  const K=[2,3,4,6,9,15,Infinity],tests={};
  for(let k=2;k<=42;k++){
    let j=0;
    while(K[j+1]<=k)j++;
    const p=K[j],q=K[j+1],right=q<Infinity?q:0;
    // Express 1/(k-1) as weighted average over p and q.
    const u=right?(p-1)*(q-k):(p-1),v=right?(k-p)*(q-1):(k-p);
    const den=u+v;
    expect(u>0&&v>=0&&(right?
      (k-1)*(u*(right-1)+v*(p-1))===den*(p-1)*(right-1):
      (k-1)*u===den*(p-1)),"interpolation");
    tests[k]=Object.entries(A[p]).map(([word,value])=>{
       const f=[];
       for(let i=0;i<6;i++){
          const j=word.split(String(i+1)).length-1;
          if(j) f.push([i,j]);
       }
       const n=value*u+(v?A[right][word]*v:0);
       expect(Number.isSafeInteger(n),"exact numerator");
       return [f,up(n,den)];
    });
  }
  const price=Array(93).fill(0),n=Array(6).fill(0);
  let count=0;
  function visit(i,d,k,t) {
     if(i<6){
       for(let j=0;d+(i+1)*j<=42;j++){
          n[i]=j;
          visit(i+1,d+(i+1)*j,k+j,t+j*T[i]);
       }
       return;
     }
     if(d<5)return;
     count++;
     const v=d-n[0];
     const twice=s*2*(v-t)+b*(2*t-v);
     let angular=0;
     for(const [f,z] of tests[k]||[]){
       let m=1;
       for(const [v,l] of f) m*=choose(n[v],l);
       angular+=m*z;
       expect(Number.isSafeInteger(angular),"exact quartet sum");
     }
     const divisor=k<4?1:choose(k-2,2);
     const scaled=divisor*twice+2*min(angular,34500000*t*divisor);
     expect(Number.isSafeInteger(scaled),"scaled charge");
     const q=up(scaled,200000*divisor);
     price[d]=max(price[d],q);
  }
  visit(0,0,0,0);
  expect(count===41011,"star count");
  const trace=transcript.trim().split("\n").find(t=>t.startsWith("degree prices"));
  expect(trace==="degree prices in thousandths "+price.slice(5,43).join(" "),"degree prices");
  console.log("Number of stars",count,"degree prices in thousandths",price.slice(5,43).join(" "));
  // v/2 <= t <= v <= d. A linear function of v,t is bounded at
  // the vertices (0,0), (d,d/2), (d,d).
  expect(s+34500000<=107400000&&b+69000000<=107400000,"high degree");
  for(let d=43;d<=92;d++)price[d]=537*d;
  return price;
}
function cap(n,k){
  let z=930;
  for(let j=1;j<=16;j++)z=min(z,div(k*(k-1)+n*j*(j+1)/2,j));
  return z;
}
function total(n,q,witness=false){
  // Include the final degree-five positions. The array entry [d][s]
  // uses all actual degrees and records the best charge on sequences
  // with sum s ending at exactly d after the current prefix.
  const d0=5,d1=div(n-1,2),C=931;
  let F=new Int32Array((d1+1)*C).fill(-1);
  const path=[];
  F[d1*C]=0;
  let hi=0;
  for(let k=1;k<=n;k++){
    const now=new Int32Array(F.length).fill(-1);
    const from=witness?new Int16Array(F.length):null;
    const limit=min(cap(n,k),930-5*(n-k));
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
function degreeCheck(q){
 let price=0,arg=0,row=[];
 for(let n=11;n<=186;n++){
    const p=total(n,q);
    row.push(p);
    if(p>=price){arg=n;price=p;}
 }
 console.log("Relaxed optima n=11..186",row.join(","));
 expect(price===250786&&arg===98,"global maximum");
 total(arg,q,true);
 const scaled=10270161n*465n*1000n+1779531n*BigInt(price)/2n;
 expect(scaled===4998765595683n,"score");
 console.log("Peak",price,"at",arg,"mean at most",scaled+"/10^12",
             "gap",(5000000000000n-scaled)+"/10^12");
 return row;
}
function run466(profile,endpointData,maxima,degreesText){
  incidents();
  const raw=integers(profile);
  expect(raw.length===21607&&raw.slice(0,7).join()==="2048,64,60,4,11,35545537,38390315","profile");
  expect(R*R<3*S*S && 3*S*S<(R+1)**2,"square root of three");
  const E=endpoint(endpointData),z=raw.slice(7);
  const A=Object.fromEntries([2,3,4,6,9,15,0].map(k=>[k,chain(z,E,maxima,k)]));
  const q=prices(A,raw[5],raw[6],degreesText);
  degreeCheck(q);
  console.log("PASS");
}
if(typeof process!=="undefined" && typeof require==="function") {
  const fs=require("node:fs");
  run466(...process.argv.slice(2,6).map(f=>fs.readFileSync(f,"utf8").replace(/\r/g,"")));
}
