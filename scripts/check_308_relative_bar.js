// Integer-chain test of the cubical perturbation formula, not a topology verification.
console.log((()=>{
const add=(A,B,k=1)=>{const z=new Map(A);for(const [v,x] of B){const u=(z.get(v)||0)+k*x;if(u)z.set(v,u);else z.delete(v);}return z;};
const op=(X,f)=>{let z=new Map;for(const [v,k] of X)z=add(z,f(v),k);return z;};
const one=(v,k=1)=>new Map([[v,k]]);
const pc=i=>i===0?0:1+pc(i&(i-1));
const tag=(c,e,i)=>c.join(",")+":"+e+i;
const parse=t=>{const [c,s]=t.split(":");return [c.split(",").map(Number),s[0],+s.slice(1)];};
const ds=v=>{const [c,e,i]=parse(v);return e==="a"?one(tag(c,"b",i)):new Map;};
const delta=v=>{const [c,e,i]=parse(v);if(c.length===1)return new Map;let z=new Map;for(let j=0;j<c.length;j++)z=add(z,one(tag(c.filter((_,k)=>j!==k),e,i)),(-1)**(j+i+(e==="a")));return z;};
let checks=0,longCorrections=0,maxPower=0,equivariant=0,relative=0;
for(const r of [1,2,3]){
 const dim=2*r,N=(1<<dim)-1,K=dim+4;
 const adj=v=>{const [c,e,i]=parse(v);const w=(j)=>j>=K?0:(pc(c[0])+i+j)%5-2; // invariant under paired coordinate permutations
 return add(e==="b"?one(tag(c,"a",i)):new Map, i<K?one(tag(c,e==="b"?"b":"a",i+1)):new Map,e==="b"?w(i):-w(i));
 };
 const d=X=>op(X,ds),g=X=>op(X,delta),h=X=>op(X,adj), D=X=>add(d(X),g(X));
 const H=X=>{let u=X,A=X,p=0;while((u=g(h(u))).size){p++;if(p>dim)throw Error("not nilpotent");A=add(A,u,(-1)**p);}if(p>=2)longCorrections++;maxPower=Math.max(maxPower,p);return h(A);};
 const sw=(v)=>{const [c,e,i]=parse(v);const s=m=>r===1?m:(m&~15)|((m&3)<<2)|((m&12)>>2);return one(tag(c.map(s),e,i));};
 const assert=(X,Y)=>{if(add(X,Y,-1).size)throw Error(JSON.stringify([...add(X,Y,-1)]));};
 const run=c=>{for(let i=0;i<=K;i++)for(const t of ["a","b"]){
  const v=one(tag(c,t,i)),hv=H(v);
  assert(add(d(h(v)),h(d(v))),v);
  assert(D(D(v)),new Map);
  assert(add(D(hv),H(D(v))),v);
  assert(op(hv,sw),H(op(v,sw)));equivariant++;
  if(!c.includes(N)){for(const [out] of hv)if(parse(out)[0].includes(N))throw Error("relative");relative++;}
  checks++;
 }};
 if(r<3){
 const rec=c=>{run(c);for(let m=c.at(-1)+1;m<=N;m++)if((m&c.at(-1))===c.at(-1))rec([...c,m]);};
 for(let m=0;m<=N;m++)rec([m]);
 }else{
 for(let q=0;q<120;q++){
 let bits=Array.from({length:dim},(_,i)=>i).sort((a,b)=>((a*17+q*7)%19)-((b*17+q*7)%19));
 let c=[0],m=0;for(let j=0;j<dim;j++){m|=1<<bits[j];if((q+j)%4!==0)c.push(m);}run(c);
 }
 }
}
return {checks,relative,equivariant,longCorrections,maxPower};
})());
