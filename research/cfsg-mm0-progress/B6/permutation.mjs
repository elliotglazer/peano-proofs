// Small-degree deterministic orbit and stabilizer calculations.
import assert from 'node:assert/strict';
export const range=n=>Array.from({length:n},(_,i)=>i);
export const mul=(a,b)=>b.map(x=>a[x]);
export const inv=a=>{const i=[];a.forEach((b,j)=>i[b]=j);return i};
export const times=(...a)=>a.reduce(mul);
export const key=a=>String.fromCharCode(...a);
export const pow=(a,k)=>k===0?range(a.length):k===1?a:k&1?mul(a,pow(a,k-1)):pow(mul(a,a),k>>1);
export const co=(a,b)=>times(a,b,inv(a));
export const eq=(a,b)=>a.every((x,i)=>x===b[i]);
export const isId=a=>a.every((x,i)=>x===i);
export function order(a){let x=a;for(let j=1;j<200;j++){if(isId(x))return j;x=mul(x,a);}throw Error('order too large');}
export function close(A,limit=100000){
 const L=[range(A[0].length)],S=new Set([key(L[0])]);
 for(const t of L)for(const a of A){
   const u=mul(t,a),k=key(u);if(!S.has(k)){L.push(u);S.add(k);if(L.length>limit)return null;}
 }
 return {L,S,gens:A};
}
export function sieve(d){
 const reps=range(d).map(()=>new Map()),ret=[];
 const push=x=>{
   for(let j=0;j<d;j++)if(x[j]!==j){
      const m=reps[j].get(x[j]);
      if(m)x=mul(m,x);else {reps[j].set(x[j],inv(x));ret.push(x);return true;}
   }
   return false;
 };
 return {push,ret};
}
export function stabilizer(gens,start,act=(g,x)=>g[x],label=x=>x,limit=300000){
 const table=new Map(),orbit=[start],d=gens[0].length,F=sieve(d),id=range(d);
 table.set(label(start),{r:id,ri:id});
 for(const x of orbit){
   const {r}=table.get(label(x));
   for(const g of gens){
     const z=act(g,x),k=label(z),prev=table.get(k),h=mul(g,r);
     if(prev)F.push(mul(prev.ri,h));
     else {table.set(k,{r:h,ri:inv(h)});orbit.push(z);if(orbit.length>limit)return null;}
   }
 }
 return {gens:F.ret,orbit,table};
}
export function chain(gens){
 const d=gens[0].length,id=range(d),levels=[];
 let size=1,G=gens;
 for(const j of range(d)){
   if(!G.length)break;
   const C=stabilizer(G,j);
   const reps=[...C.table.values()].map(x=>x.r);levels.push({C,reps});
   size*=reps.length;G=C.gens;
 }
 const has=x=>{
   for(let j=0;j<levels.length;j++){
     const y=levels[j].C.table.get(x[j]);if(!y)return false;x=mul(y.ri,x);
   }
   return isId(x);
 };
 assert(Number.isSafeInteger(size));
 return {id,size,levels,has};
}
export const central=(U,S)=>U.L.filter(t=>S.every(x=>eq(mul(x,t),mul(t,x))));
export function elementary(U,normal=true){
 const d=U.L[0].length;const E=[close([range(d)])],seen=new Set();
 const all=U.L.filter(x=>!isId(x)&&isId(mul(x,x)));
 for(const H of E){
   for(const t of all){
     if(H.S.has(key(t))||H.gens.some(x=>!eq(mul(x,t),mul(t,x))))continue;
     if(normal&&U.gens.some(x=>!H.S.has(key(mul(co(x,t),t)))))continue;
     const L=H.L.concat(H.L.map(x=>mul(x,t))),S=new Set(L.map(key)),k=[...S].sort().join('');
     if(seen.has(k))continue;seen.add(k);E.push({gens:H.gens.concat([t]),L,S});
   }
 }
 return E;
}
