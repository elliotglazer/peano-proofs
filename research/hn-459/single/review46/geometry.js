"use strict";
// Second implementation of the four-edge exclusion, from lower.tex sections
// 2, 3 and 8. No access to the original solver or its computed rows.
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
function marked(H,a,c,forced){
 const bad=H.P.filter(([i,j])=>adjacent(H.bad,i,j));
 const key=(i,j)=>Math.min(i,j)*8+Math.max(i,j);
 const perm=H.aut.filter(p=>H.P.every(([i,j])=>adjacent(a,i,j)===adjacent(a,p[i],p[j])&&(c[i]===c[j])===(c[p[i]]===c[p[j]])));
 const out=[];
 for(let m=0;m<16;m++){
    const b=bad.filter((_,i)=>m&(1<<i));
    if(!forced.every(([i,j])=>b.some(([x,y])=>x===i&&y===j)))continue;
    const rank=x=>x.sort((l,r)=>l-r).reduce((u,v)=>64*u+v,0);
    const l=rank(b.map(([i,j])=>key(i,j)));
    if(perm.every(p=>rank(b.map(([i,j])=>key(p[i],p[j])))>=l))out.push(b);
 }
 return out;
}
function allCases(){
 let C=[];
 for(let shape of [[2,2,2,2],[3,2,2],[4,2]]){
   let H=settings(shape);
   for(let a of grow(H)){
      const f=H.P.filter(([i,j])=>adjacent(H.bad,i,j)&&(a[i]&a[j]));
      if(f.length>1)continue;
      const cut=cuts(H,a);if(!cut)continue;
      const geo=relation(H,a);if(!geo)continue;
      let m=1;
      for(let i=0;i<H.n;i++)for(let v of bits[m])m|=a[v];
      const active=m+1===1<<H.n;
      for(let c of colourings(H,a)){
         const W=witnesses(H,a,c,cut,geo);
         if(!W.length)continue;
         const needs=W.map(w=>demands(a,c,active?cut:[],w,false));
         C.push({H,a,c,f,W,needs,marked:marked(H,a,c,f)});
      }
   }
 }
 return C;
}

const tiles=[],near=[],far=[],zero=[0,0,0],axis=[0,1,2],pi4=perms(I(4));
for(let i=-4;i<=4;i++)for(let j=-4;j<=4;j++){
 let x=[2*i+j,-i-2*j,j-i];
 if(x.some(c=>Math.abs(c)>4))continue;
 tiles.push(x);
 let n=x.reduce((s,u)=>s+u*u,0);
 if(n===6||n===18)near.push(x);if(n===24)far.push(x);
}
ck(near.length===12&&far.length===6,"centres");
const label=p=>2*(p[1]&1)+(p[0]&1);
function place(g,b,save){
 const {H,a,c}=g,p=Array(H.n).fill(null);
 if(!b.length)p[0]=zero;
 else {p[b[0][0]]=zero;p[b[0][1]]=[4,-2,-2];}
 const steps=I(H.n).map(i=>I(H.n).map(j=>c[i]!==c[j]?near:
    b.some(([v,w])=>i===v&&j===w||j===v&&i===w)?far:[zero]));
 function permits(i,x){
    for(let j=0;j<H.n;j++)if(p[j]!==null){
       if((label(x)===label(p[j]))!==(c[i]===c[j]))return false;
       if(adjacent(a,i,j)){
          let r=x[0]-p[j][0],s=x[1]-p[j][1],u=x[2]-p[j][2],z=r*r+s*s+u*u;
          if(steps[i][j]===near?!(z===6||z===18):steps[i][j]===far?z!==24:z!==0)return false;
       }
    }
    return true;
 }
 function expand(){
   let pos=-1,list=null;
   for(let i=0;i<H.n;i++)if(p[i]===null){
      let opts=null,j0=0;
      for(let j of bits[a[i]])if(p[j]!==null&&(!opts||steps[i][j].length<opts.length)){opts=steps[i][j];j0=j;}
      if(opts){
          let valid=[];
          for(let d of opts){let v=plus(d,p[j0]);if(permits(i,v))valid.push(v);}
          if(!valid.length)return;
          if(!list||valid.length<list.length){list=valid;pos=i;}
      }
   }
   if(!list){
     pos=p.indexOf(null);
     if(pos===-1){
        for(const pi of pi4)if(p.every((v,j)=>pi[c[j]]===label(v)))save(p,pi);
        return;
     }
     const reps=new Map();for(let q of tiles)if(permits(pos,q))reps.set(label(q),q);
     list=Array.from(reps.values());
   }
   for(const x of list){p[pos]=x;expand();}
   p[pos]=null;
 }
 expand();
}

function geometry(g,b){
 const {a,c,H,needs,W,f}=g,n=H.n,S=b.length>=2?8192:4096;
 const top=12*(145*S)**2,bt=143**2,cap=Math.ceil(290*S/143);
 const min=Math.min,max=Math.max,abs=Math.abs;
 const rows=[],offset=[],E=I(n).map(()=>Array(n)),tri=[],active=[];
 let size=3*n;
 // A signed index ±(1+i) denotes the two orientations of a directed edge.
 for(const [i,j] of H.P)if(adjacent(a,i,j)){
   E[i][j]=size+1;E[j][i]=-size-1;offset.push(size);
   for(let k=0;k<3;k++)rows.push([3*i+1+k,-3*j-1-k,-size-1-k]);
   size+=3;
 }
 for(let i=1;i<=size;i+=3)rows.push([i,i+1,i+2]);
 const shift=(e,r)=>e<0?e-r:e+r;
 for(let [i,j] of H.P){
   const B=bits[a[i]&a[j]];
   if(adjacent(a,i,j))for(let k of B)if(k>j)tri.push([E[i][j],E[j][k],E[k][i]]);
   if(B.length!==2||i>B[0])continue;
   const [x,y]=B;
   for(let r=1;r<=3;r++)rows.push([3*i+r,3*j+r,-3*x-r,-3*y-r]);
 }
 for(let [i,j] of H.P){
   const B=bits[a[i]&a[j]];
   if(B.length!==2||i>B[0])continue;
   for(const [x,y] of [B,B.slice().reverse()])for(let k=0;k<3;k++)
      rows.push([shift(E[i][x],k),-shift(E[y][j],k)]);
 }
 for(const [i,j] of b)if(!(a[i]&a[j]))active.push([i,j]);
 const evals=rows.map(row=>row.map(z=>[abs(z)-1,Math.sign(z)]));
 function isqrt(q){
   ck(Number.isSafeInteger(q)&&q>=0,"sqrt input");const t=Math.floor(Math.sqrt(q));
   ck(t*t<=q&&(t+1)*(t+1)>q,"sqrt check");return t;
 }
 function sqrtFrac(n,d){
   ck(Number.isSafeInteger(n)&&Number.isSafeInteger(d)&&n>=0&&d>0,"sqrt fraction");
   const q=BigInt(n)*BigInt(S*S)/BigInt(d);
   let x=Math.floor(Math.sqrt(Number(q)));
   while(BigInt(x)*BigInt(x)>q)x--;
   while(BigInt(x+1)*BigInt(x+1)<=q)x++;
   ck(Number.isSafeInteger(x)&&BigInt(x)**2n<=q&&BigInt(x+1)**2n>q,"sqrt result");
   return x;
 }
 const sqLo=v=>{if(v<=0)return 0;const u=Math.floor(v/bt);ck(u*bt<=v&&(u+1)*bt>v,"fraction floor");return isqrt(u);};
 function dom(p){
   const lo=new Int32Array(size),hi=new Int32Array(size);
   for(let i=0;i<n;i++)for(let r=0;r<3;r++){
      lo[3*i+r]=(p[i][r]-1)*S;hi[3*i+r]=(p[i][r]+1)*S;
   }
   lo.fill(-cap,3*n);hi.fill(cap,3*n);
   if(!b.length){lo[3*n]=S;hi[3*n+1]=-S;}
   return [lo,hi];
 }
 const L=(lo,hi,e,r)=>e>0?lo[e-1+r]:-hi[-e-1+r];
 const R=(lo,hi,e,r)=>e>0?hi[e-1+r]:-lo[-e-1+r];
 function bounds(lo,hi,i,l,h){
   if(i<0){[l,h]=[-h,-l];i=-i;}
   lo[i-1]=max(lo[i-1],l);hi[i-1]=min(hi[i-1],h);return lo[i-1]<=hi[i-1];
 }
 function reflected(w){
   const [i,j,k,d]=w;
   return [[3*i,E[j][k]],[3*j,E[i][k]],cells[i][d]];
 }
 function narrow(lo,hi,ob){
   for(let round=0;round<4;round++){
      for(let rep=0;rep<24;rep++){
         let change=false;
         for(let row of evals){
            let l=0,h=0;
            for(let j=0;j<row.length;j++){
              const i=row[j][0];
              if(row[j][1]>0){l+=lo[i];h+=hi[i];}else{l-=hi[i];h-=lo[i];}
            }
            if(l>0||h<0)return false;
            for(let j=0;j<row.length;j++){
              const i=row[j][0],x=lo[i],y=hi[i];
              const u=row[j][1]>0?max(x,y-h):max(x,y+l),v=row[j][1]>0?min(y,x-l):min(y,x+h);
              if(u!==x||v!==y){lo[i]=u;hi[i]=v;change=true;}
            }
         }
         for(let t=0;t<offset.length;t++)for(let r=0;r<3;r++){
            const d=offset[t],i=d+r,j=d+(r+1)%3,k=d+(r+2)%3;
            const m=max(0,lo[i],-hi[i]),M=max(hi[i],-lo[i]);
            const f=top-3*m*m*bt;if(f<0)return false;
            const bl=sqLo(top-3*M*M*bt),bh=1+sqLo(f);
            const p=Math.floor((bl-hi[i])/2),q=Math.ceil((bh-lo[i])/2);
            const u=Math.floor((-bh-hi[i])/2),v=Math.ceil((-bl-lo[i])/2);
            const s=p<=hi[j]&&q>=lo[j]&&u<=hi[k]&&v>=lo[k];
            const z=p<=hi[k]&&q>=lo[k]&&u<=hi[j]&&v>=lo[j];
            if(!s&&!z)return false;
            const f1=max(lo[j],z?u:p),f2=min(hi[j],s?q:v),f3=max(lo[k],s?u:p),f4=min(hi[k],z?q:v);
            if(f1!==lo[j]||f2!==hi[j]||f3!==lo[k]||f4!==hi[k]){
              lo[j]=f1;hi[j]=f2;lo[k]=f3;hi[k]=f4;change=true;
            }
         }
         for(let z=0;z<ob.length;z++)for(let t=0;t<2;t++){
           const i=ob[z][t][0],e=ob[z][t][1],C=ob[z][2];
           const low=[Infinity,Infinity,Infinity],high=[-Infinity,-Infinity,-Infinity];
           scan: for(let a=0;a<C.length;a++){
             let p=C[a];
             for(let r=0;r<3;r++)if(p[r]+S<lo[i+r]+L(lo,hi,e,r)||p[r]-S>hi[i+r]+R(lo,hi,e,r))continue scan;
             for(let r=0;r<3;r++){low[r]=min(low[r],p[r]-S);high[r]=max(high[r],p[r]+S);}
           }
           if(low[0]===Infinity)return false;
           for(let r=0;r<3;r++){
             const l=lo[i+r],h=hi[i+r],x=L(lo,hi,e,r),y=R(lo,hi,e,r);
             if(!bounds(lo,hi,i+r+1,low[r]-y,high[r]-x)||!bounds(lo,hi,shift(e,r),low[r]-h,high[r]-l))return false;
             if(l!==lo[i+r]||h!==hi[i+r]||x!==L(lo,hi,e,r)||y!==R(lo,hi,e,r))change=true;
           }
         }
         if(!change)break;
      }
      let changed=false;
      for(let T of tri){
         const opts=[];
         sign:for(let s=1;s<=2;s++){
            const B=[];
            for(let r=0;r<3;r++){
               let l=-Infinity,h=Infinity;
               for(let t=0;t<3;t++){let e=T[t],k=(r+s*t)%3;l=max(l,L(lo,hi,e,k));h=min(h,R(lo,hi,e,k));}
               if(l>h)continue sign;
               B.push([l,h]);
            }
            opts.push([s,B]);
         }
         if(!opts.length)return false;
         for(let t=0;t<3;t++)for(let r=0;r<3;r++){
            let l=Infinity,h=-Infinity;
            for(let m=0;m<opts.length;m++){
               const [s,B]=opts[m],v=B[(r+6-s*t)%3];l=min(l,v[0]);h=max(h,v[1]);
            }
            const e=T[t];if(l!==L(lo,hi,e,r)||h!==R(lo,hi,e,r))changed=true;
            if(!bounds(lo,hi,shift(e,r),l,h))return false;
         }
      }
      if(!changed)break;
   }
   return true;
 }
 let apexRows=[],cells=null;
 function apex(lo,hi){
    let misses=1-f.length;
    for(const [r,x,y,i,j,k,m,z] of apexRows){
       const e=max(hi[x]-lo[y],hi[y]-lo[x]),v=max(0,lo[i]+lo[k]-hi[j]-hi[m]-z,lo[j]+lo[m]-hi[i]-hi[k]+z);
       const law=(3*max(0,4*S-e)**2+(2*S+v)**2)*bt;
       ck(Number.isSafeInteger(law),"midpoint arithmetic");
       if(max(hi[r],-lo[r])<2*S+24||law>=4*top)if(--misses<0)return false;
    }
    return true;
 }

 function candidates(i,j,d,lo,hi){
    return cells[i][d].filter(x=>{
       for(let r=0;r<3;r++)if(x[r]<max(lo[3*i+r],lo[3*j+r])-cap-S||x[r]>min(hi[3*i+r],hi[3*j+r])+cap+S)return false;
       return true;
    });
 }
 function possible(w,lo,hi){
    let [i,j,k,d]=w,C=candidates(i,j,d,lo,hi);if(!C.length)return false;
    let m=3*i,n=3*j;
    if(k>=0){
       const e=E[j][k],g=E[i][k];
       return C.some(x=>axis.every(r=>max(lo[m+r]+L(lo,hi,e,r),lo[n+r]+L(lo,hi,g,r))<=x[r]+S&&
          min(hi[m+r]+R(lo,hi,e,r),hi[n+r]+R(lo,hi,g,r))>=x[r]-S));
    }
    if(E[i][j]){
       const e=E[i][j];
       for(let s=1;s<=2;s++){
          const t=3-s;
          next:for(let x of C){
             for(let r=0;r<3;r++){
                const u=(r+s)%3,v=(r+t)%3;
                if(-hi[m+v]-hi[n+u]>x[r]+S||-lo[m+v]-lo[n+u]<x[r]-S)continue next;
                const p=max(lo[m+r]+L(lo,hi,e,u),lo[n+r]-R(lo,hi,e,v));
                const q=min(hi[m+r]+R(lo,hi,e,u),hi[n+r]-L(lo,hi,e,v));
                if(p>q||x[r]+S<p||x[r]-S>q)continue next;
             }
             return true;
          }
       }
       return false;
    }
    const A=[],B=[];let small=0,large=0;
    for(let r=0;r<3;r++){
      A.push(lo[m+r]-hi[n+r]);B.push(hi[m+r]-lo[n+r]);
      small+=max(0,A[r],-B[r])**2;large+=max(-A[r],B[r])**2;
    }
    ck(Number.isSafeInteger(large*bt),"norm range");if(small*bt>2*top)return false;if(!small)return true;
    const mn=large*bt>2*top?0:sqrtFrac(2*top-large*bt,3*large*bt);
    const mx=1+sqrtFrac(2*top-small*bt,3*small*bt);
    for(let s=1;s<=2;s++){
       next:for(const x of C){
          for(let r=0;r<3;r++){
             const i=(r+s)%3,j=(r+3-s)%3,p=A[i]-B[j],q=B[i]-A[j];
             const l=(lo[m+r]+lo[n+r]-2*S)*S+min(mn*p,mx*p);
             const h=(hi[m+r]+hi[n+r]+2*S)*S+max(mn*q,mx*q);
             ck(Number.isSafeInteger(l)&&Number.isSafeInteger(h),"intersection arithmetic");
             if(x[r]*2*S<l||x[r]*2*S>h)continue next;
          }
          return true;
       }
    }
    return false;
 }
 function filter(lo,hi,need,ob,depth){
    const saved=new Map();
    for(let row of need){
       let good=false;
       for(const w of row){
          const k=code(w);if(!saved.has(k))saved.set(k,possible(w,lo,hi));
          if(saved.get(k)){good=true;break;}
       }
       if(!good)return null;
    }
    if(depth<(edgeOnly?3:1))return [ob,false];
    const req=new Map();let left=need;
    for(let pass=0;pass<4;pass++){
       const next=[];let change=false;
       requirement:for(let row of left){
          const opts=[];
          for(let w of row){
            const [i,j,k,d]=w,idx=code(w);
            if(!saved.has(idx))saved.set(idx,possible(w,lo,hi));
            if(!saved.get(idx))continue;
            const t=8*i+j,known=req.get(t);
            if(known){
               if(known.colours.has(d))continue requirement;
               if(k>=0||known.colours.size>=2)continue;
               let e=known.w[3];
               const U=candidates(i,j,d,lo,hi),V=candidates(i,j,e,lo,hi);
               if(!U.some(u=>V.some(v=>axis.every(r=>lo[3*i+r]+lo[3*j+r]-2*S<=u[r]+v[r]&&u[r]+v[r]<=hi[3*i+r]+hi[3*j+r]+2*S))))continue;
            }
            opts.push(w);
          }
          if(!opts.length)return null;
          if(opts.length===1){
             const w=opts[0],t=8*w[0]+w[1];
             if(!req.has(t))req.set(t,{w,colours:new Set()});
             req.get(t).colours.add(w[3]);change=true;
          }else next.push(opts);
       }
       if(!change)break;left=next;
    }
    let out=ob,again=false;
    for(const {w,colours} of req.values()){
       let [i,j,k]=w;
       if(k>=0){
          again=true;const test=reflected(w);
          if(!out.some(r=>r[0][0]===test[0][0]&&r[0][1]===test[0][1]&&r[1][0]===test[1][0]&&r[1][1]===test[1][1]&&r[2]===test[2]))
             out=out.concat([test]);
       }else if(E[i][j])for(let d of colours){
          const opts=[];
          for(let s of [1,2])for(let q of cells[i][d]){
             if(axis.every(r=>{
                const x=3*i+(r+3-s)%3,y=3*j+(r+s)%3;
                return -hi[x]-hi[y]<=q[r]+S&&-lo[x]-lo[y]>=q[r]-S;
             }))opts.push([s,q]);
          }
          if(!opts.length)return null;
          for(let v of [i,j])for(let t=0;t<3;t++){
            let left=Infinity,right=-Infinity;
            for(const [s,q] of opts){
               const r=(t+(v===i?s:3-s))%3;
               const z=v===i?3*j+(r+s)%3:3*i+(r+3-s)%3;
               left=min(left,-q[r]-S-hi[z]);right=max(right,-q[r]+S-lo[z]);
            }
            if(!bounds(lo,hi,3*v+t+1,left,right))return null;
          }
       }
    }
    return [out,again];
 }
 const edgeOnly=f.length===0&&b.length<=1;
 let depthMax=0,sites=0,boxes=0;
 function visit(lo,hi,ob,need,d){
    boxes++;depthMax=max(depthMax,d);
    ck(boxes<100000000,"budget");
    if(f.length===1)for(let row of apexRows){
       const t=row[0];if(hi[t]<0)hi[t]=min(hi[t],-2*S-24);
       if(lo[t]>0)lo[t]=max(lo[t],2*S+24);
       if(lo[t]>hi[t])return;
    }
    if(!apex(lo,hi)||!narrow(lo,hi,ob)||!apex(lo,hi))return;
    const res=filter(lo,hi,need,ob,d);if(!res)return;
    const [more,again]=res;
    if(again&&!narrow(lo,hi,more))return;
    let k=edgeOnly?3*n:0;
    for(let j=k+1;j<size;j++)if(hi[j]-lo[j]>hi[k]-lo[k])k=j;
    ck(d<110&&hi[k]-lo[k]>1,"unresolved case "+[b,d,sites]);
    const h=Math.floor((lo[k]+hi[k])/2),l1=lo.slice(),h1=hi.slice();
    l1[k]=h;h1[k]=h;
    visit(lo,h1,more,need,d+1);visit(l1,hi,more,need,d+1);
 }
 place(g,b,(p,pi)=>{
    sites++;
    const [lo,hi]=dom(p);
    apexRows=active.map(([i,j])=>{
       const r=axis.find(v=>abs(p[i][v]-p[j][v])===4),x=(r+1)%3,y=(r+2)%3,e=E[i][j]-1;
       const z=(p[i][x]+p[j][x]-p[i][y]-p[j][y])*S;
       return [e+r,e+x,e+y,3*i+x,3*i+y,3*j+x,3*j+y,z];
    });
    if(!narrow(lo,hi,[])||!apex(lo,hi))return;
    cells=p.map(x=>{
       let t=[[],[],[],[]];for(const y of tiles){const z=plus(x,y);t[pi.indexOf(label(z))].push(z.map(v=>v*S));}
       return t;
    });
    for(let t=0;t<W.length;t++)visit(lo.slice(),hi.slice(),W[t].map(reflected),needs[t],0);
 });
 return [sites,boxes,depthMax];
}

function main(){
 const F=allCases(),stats=I(5).map(()=>[0,0,0,0]);
 ck(F.length===42,"candidate count");
 console.log("candidate marked_pairs assignments boxes depth");
 F.forEach((g,i)=>{
   for(let b of g.marked){
     const [p,z,d]=geometry(g,b),v=stats[b.length];
     console.log([i,b.length?b.map(e=>e.join("-")).join(","):"-",p,z,d].join(" "));
     v[0]++;v[1]+=p;v[2]+=z;v[3]=Math.max(v[3],d);
   }
 });
 const expect=[[4,516,1332,12],[46,2528,130466,38],[110,20916,98642,27],[105,75178,141034,35],[42,129434,24924,2]];
 stats.forEach((v,j)=>{console.log("B "+j+" "+v.join(" "));ck(v.join()===expect[j].join(),"row "+j);});
 console.log("PASS");
}
main();
