"use strict";
// Universal rigidity on the 625-vertex norm-one graph.
// Closed arithmetic program. No dependencies, no file or network operations.
// Each generated conflict proof is checked during the computation by auditor().
// See unrestricted.tex for the proof rules, symmetry reduction, and scope.
function automorphisms() {
 // Coordinates (x,y) in F25^2, w^2=2. Rotate by a unit, reflect, conjugate.
 const vec=i=>[i%5,Math.floor(i/5)%5,Math.floor(i/25)%5,Math.floor(i/125)];
 const word=x=>x.reduceRight((s,t)=>5*s+(25+t)%5,0);
 const plus=(a,b)=>[(a[0]+b[0])%5,(a[1]+b[1])%5];
 const neg=a=>[-a[0],-a[1]];
 const mul=(a,b)=>[(a[0]*b[0]+2*a[1]*b[1])%5,(a[0]*b[1]+a[1]*b[0])%5];
 const U=Array.from({length:625},(_,i)=>i).filter(i=>{let [a,b,c,d]=vec(i);return (a*a+c*c+2*b*b+2*d*d)%5===1&&(a*b+c*d)%5===0;})
 const all=[];
 for(let g of U)for(let s of [1,-1])for(let t of [1,-1]){
   const [a,b,c,d]=vec(g),x=[a,b],y=[c,d];
   const f=i=>{let [p,q,r,h]=vec(i),z=[p,s*q],u=[t*r,s*t*h];
     return word(plus(mul(z,x),neg(mul(u,y))).concat(plus(mul(u,x),mul(z,y))));
   }
   all.push(f);
 }
 return {U,all,vec,word};
}

function check(v,m) { if(!v)throw new Error(m); }
function generate(){
 const {U,all,vec,word}=automorphisms();
 check(U.length===24&&all.length===96,"automorphisms");
 const E=[],adj=[];
 for(let i=0;i<625;i++){
   const A=vec(i);adj[i]=[];
   for(let h of U){
     const B=vec(h),j=word(A.map((a,p)=>a+B[p]));
     if(i<j)E.push([i,j]);adj[i].push(j);
   }
 }
 check(E.length===7500,"edges");
 const cycles=[],X=[];
 for(let start of U)if(!X.includes(start)){
    const piece=[start];X.push(start);
    for(let k=1;k<6;k++){
       const j=adj[piece[k-1]].find(v=>U.includes(v)&&!X.includes(v));
       check(j!==undefined,"open neighbours");
       piece.push(j);X.push(j);
    }
    cycles.push(piece);
 }
 check(cycles.length===4,"cycles");
 for(let i=0;i<24;i++)for(let j=0;j<24;j++){
   const g=Math.floor(i/6)===Math.floor(j/6)&&[1,5].includes(Math.abs(i-j));
   check(adj[X[i]].includes(X[j])===g,"neighbour relation");
 }
 const maps=[];
 for(const f of all){
   const p=Array.from({length:625},(_,j)=>f(j));
   check(p[0]===0&&new Set(p).size===625,"not a permutation");
   for(const [i,j] of E)check(adj[p[i]].includes(p[j]),"not an automorphism");
   maps.push(X.map(j=>X.indexOf(p[j])));
 }
 check(new Set(maps.map(p=>p.join(","))).size===96,"duplicate permutation");
 const words=[],rank=new Int32Array(729).fill(-1);
 for(let k=0;k<729;k++){
   const s=Array.from({length:6},(_,j)=>Math.floor(k/3**(5-j))%3);
   if(s.every((c,j)=>s[(j+1)%6]!==c)){rank[k]=words.length;words.push(s);}
 }
 check(words.length===66,"hexagon count");
 const seen=new Uint8Array(66**4),rep=[];
 let count=0,reached=0;
 for(let a=0;a<66;a++)if(words[a][0]===0&&words[a][1]===1)
   for(let b=0;b<66;b++)for(let c=0;c<66;c++)for(let d=0;d<66;d++){
      count++;const index=((a*66+b)*66+c)*66+d;
      if(seen[index])continue;
      const w=words[a].concat(words[b],words[c],words[d]);
      rep.push(w.join(""));
      for(let p of maps){
          const code=[2,2,2];code[w[p[0]]]=0;code[w[p[1]]]=1;
          let s=0;for(let i=0;i<24;i+=6){
             let q=0;for(let j=0;j<6;j++)q=3*q+code[w[p[i+j]]];
             check(rank[q]>=0,"invalid image");s=66*s+rank[q];
          }
          if(!seen[s]){reached++;seen[s]=1;}
      }
      check(seen[index],"missing orbit");
   }
 check(count===66**4/6&&count===reached,"coverage");
 return {E,adj,X,rep,count};
}
function prepare(word,X){
 let L=Array(625).fill(31);L[0]=1;
 for(let j=0;j<24;j++)L[X[j]]=2<<Number(word[j]);
 return L;
}
function auditor(adj,initial){
  // The only facts used by the proof checker are the initial lists, the unit
  // edge relation, permanent root exclusions, and previously proved clauses.
  // A positive literal codes the equation c(vertex)=label. A clause rejects
  // one simultaneous assignment of such literals.
  const size=initial.length, certified=new WeakMap();
  const base=Int32Array.from(initial),where=new Int32Array(5*size),
        mask=new Int32Array(5*size),tag=new Int32Array(size),piece=new Int32Array(size);
  for(let j=0;j<where.length;j++){where[j]=Math.floor(j/5);mask[j]=1<<(j%5);}
  let stamp=0,length=0,nodes=0,assigned=0;
  function insert(p) {
    const v=where[p];
    if(!(base[v]&mask[p]))throw Error("unavailable proof label");
    if(base[v]===mask[p])return;
    if(tag[v]===stamp){if(piece[v]!==p)throw Error("inconsistent antecedents");return;}
    tag[v]=stamp;piece[v]=p;length++;
  }
  function source(h,p) {
    if(typeof h==="number"){
      // If p is deleted by a real edge, only its other endpoint is needed.
      if(mask[h]!==mask[p]||!adj[where[h]].includes(where[p]))throw Error("not an edge");
      insert(h);return;
    }
    if(!certified.has(h))throw Error("unproved source");
    let found=false;
    for(let q of certified.get(h)){
      if(q===p)found=true;
      else{if(where[q]===where[p])throw Error("self reference");insert(q);}
    }
    if(!found)throw Error("wrong pivot");
  }
  function start(h) {
    stamp++;length=0;
    if(certified.has(h)){for(let q of certified.get(h))insert(q);}
    else{
      if(h.length!==2||!Number.isInteger(h[1]))throw Error("not a binary conflict");
      insert(h[0]);source(h[1],h[0]);
    }
  }
  function remove(p,h) {
    stamp++;length=0;source(h,p);
    if(length!==0||!(base[where[p]]&mask[p]))throw Error("root removal");
    base[where[p]]^=mask[p];
    if(!base[where[p]])throw Error("root became empty before conflict");
    assigned++;
  }
  function resolve(p,why){
    const v=where[p];
    if(tag[v]!==stamp||piece[v]!==p)throw Error("absent literal");
    tag[v]=0;length--;nodes++;
    // Forbid the other colours by their reasons and retain the antecedents.
    for(let q=5*v;q<5*v+5;q++)if(q!==p&&(base[v]&mask[q]))source(why[q],q);
    if(tag[v]===stamp)throw Error("cyclic elimination");
  }
  function finish(h){
    if(h.length!==length)throw Error("incomplete judgement");
    for(let p of h){const v=where[p];if(tag[v]!==stamp||piece[v]!==p)
       throw Error("wrong learned literal");tag[v]=0;}
    certified.set(h,h.slice());
  }
  function reject(h){
    start(h);if(length!==0)throw Error("missing final contradiction");
    return [nodes,assigned];
  }
  return {start,remove,resolve,finish,reject};
}
function refute(adj,L,limit=100000,seed=0x45842){

 const N=L.length,P=5*N,V=Int32Array.from({length:P},(_,p)=>Math.floor(p/5)),C=Int32Array.from({length:P},(_,p)=>1<<(p%5)),bit=Int32Array.from({length:32},(_,i)=>Math.log2(i&-i)|0);
 const proof=auditor(adj,L);
 const a=new Int32Array(N).fill(-1),dom=Int32Array.from(L),
    level=new Int32Array(N),why=Array(P).fill(null),org=Int32Array.from(L),
    ds=new Int32Array(6*N),at=new Int32Array(N),seen=new Uint8Array(N),
    weight=new Float64Array(N),
    save=new Int32Array(N).fill(-1),pop=Int32Array.from({length:32},(_,m)=>[1,2,4,8,16].filter(b=>m&b).length),
    mark=[],nog=Array.from({length:P},()=>[]),all=[];
 let dn=0,an=0,q=0,lev=0,conflict,inc=1,rst=128,stepLimit=128,branches=0,cnt=0,vis=0,maxlen=0;
 function assign(p){
   let v=V[p];ds[dn++]=p+1;a[v]=p;level[v]=lev;at[an++]=p;
 }
 function drop(p,src){
   let v=V[p];
   if(a[v]>=0){
     if(a[v]!==p)return true;
     conflict=typeof src==="number"?[src,p]:src;return false;
   }
   if(!(dom[v]&C[p]))return true;
   if(!lev)proof.remove(p,src);ds[dn++]=-p-1;why[p]=src;dom[v]^=C[p];
   if(pop[dom[v]]===1)assign(5*v+bit[dom[v]]);
   return true;
 }
 function prop(){
   while(q<an){
     let p=at[q++],i=V[p],c=p%5;vis++;
     for(let j of adj[i])if(!drop(5*j+c,p))return false;
     let w=nog[p];
     for(let j=0;j<w.length;){
       let h=w[j];
       if(h.dead){w[j]=w[w.length-1];w.pop();continue;}
       if(h[0]===p){h[0]=h[1];h[1]=p;}
       let z=h[0],v=V[z];
       if(a[v]>=0&&a[v]!==z){j++;continue;}
       let f=2;while(f<h.length&&a[V[h[f]]]===h[f])f++;
       if(f<h.length){
          let b=h[f];h[f]=p;h[1]=b;nog[b].push(h);
          w[j]=w[w.length-1];w.pop();
       }else if(!drop(z,h))return false;
       else j++;
     }
   }
   return true;
 }
 function undo(l){
   if(lev<=l)return;
   let d=mark[l];lev=l;
   while(dn>d){
     let b=ds[--dn];
     if(b>0){let p=b-1,v=V[p];an--;a[v]=-1;save[v]=p;}
     else {let p=-b-1;dom[V[p]]|=C[p];why[p]=null;}
   }
   q=an;
 }
 function learn(){
   let active=0,jump=0,pivot=0,clause=[null];
   function hit(p){
      let v=V[p];
      if(a[v]!==p)throw Error("bad cause");
      if(!level[v]||seen[v])return;
      seen[v]=1;weight[v]+=inc;
      if(level[v]===lev)active++;
      else{clause.push(p);
        if(level[v]>jump){jump=level[v];pivot=clause.length-1;}
      }
   }
   proof.start(conflict);for(let p of conflict)hit(p);
   if(!active)throw Error("low conflict");
   let r=an;
   do{
     let p;do{p=at[--r];if(r<0)throw Error("no uip");}while(!seen[V[p]]);
     let v=V[p];seen[v]=0;active--;
     if(active===0){clause[0]=p;break;}
     if(pop[dom[v]]!==1)throw Error("decision");proof.resolve(p,why);
     for(let k=5*v;k<5*v+5;k++)if(k!==p&&(org[v]&C[k])){
        let src=why[k];
        if(src===null)throw Error("no source");
        if(typeof src==="number")hit(src);else for(let u of src)if(u!==k)hit(u);
     }
   }while(true);
   for(let p of clause)seen[V[p]]=0;
   if(pivot>1){let w=clause[1];clause[1]=clause[pivot];clause[pivot]=w;}
   proof.finish(clause);undo(jump);
   if(clause.length>1){
     nog[clause[0]].push(clause);nog[clause[1]].push(clause);all.push(clause);
   }
   maxlen=Math.max(maxlen,clause.length);
   if(!drop(clause[0],clause))throw Error("invalid learned unit");
   inc*=1.025;
   if(inc>1e95){inc*=1e-95;for(let i=0;i<N;i++)weight[i]*=1e-95;}
 }
 for(let v=0;v<N;v++){
   if(!dom[v])throw Error("empty assumptions");
   if(pop[dom[v]]===1)assign(5*v+bit[dom[v]]);
 }
 while(cnt<limit){
   if(!prop()){
      if(!lev)return [cnt,vis,branches,maxlen,...proof.reject(conflict)];cnt++;learn();continue;
   }
   if(cnt>=rst&&lev){
     undo(0);stepLimit=Math.min(4096,Math.ceil(stepLimit*1.1));rst+=stepLimit;
     if(all.length>20000){
       let cap=all.length>>1;
       for(let j=0;j<cap;j++)if(all[j].length>6)all[j].dead=true;
       let k=0;for(let j=0;j<all.length;j++)if(!all[j].dead)all[k++]=all[j];all.length=k;
     }
     continue;
   }
   if(!branches)for(let i=0;i<N;i++)for(let j of adj[i])weight[i]+=1/pop[dom[j]];
   if(an===N){
     let word=Array.from(a,p=>p%5);
     if(adj.some((w,i)=>w.some(j=>word[i]===word[j]))||word.some((c,i)=>!(L[i]&(1<<c))))throw Error("false model");
     throw Error("solution "+word.join(""));
   }
   let best=Infinity,k=-1;
   for(let i=0;i<N;i++)if(a[i]===-1){
      let score=pop[dom[i]]*4-weight[i]/inc;
      if(score<best){best=score;k=i;}
   }
   let p=save[k];seed=(Math.imul(seed,1664525)+1013904223)>>>0;
   if(p<0||!(dom[k]&C[p])||(seed&15)===0){
      let z=(seed>>>12)%pop[dom[k]],b=dom[k];while(z-->0)b&=b-1;
      p=5*k+bit[b];
   }
   mark[lev++]=dn;assign(p);branches++;
 }
 throw Error("search cap");
}
function batch(G,lo,hi){
 const totals=[0,0,0,0,0,0],max=[0,0,0,0,0,0];let peak=-1;
 for(let j=lo;j<hi;j++){
   let z;
   try{z=refute(G.adj,prepare(G.rep[j],G.X));}
   catch(e){throw Error("case "+j+" "+G.rep[j]+": "+e.message);}
   if(z[0]>max[0])peak=j;
   for(let k=0;k<z.length;k++){
      totals[k]+=z[k];max[k]=Math.max(max[k],z[k]);
   }
 }
 return [lo,hi,...totals,...max,peak];
}
function control(G){
 check(G.rep.length===33575,"orbit count");
 const L=Array(625).fill(31),v=5*G.X[0];
 const bad=[
   p=>p.start([0,v+1]),             // different labels
   p=>p.start([0,5*2]),             // nonedge
   p=>p.start([0,v,5*2]),           // no verified proof
   p=>p.remove(0,v),                // unproved permanent deletion
   p=>{p.start([0,v]);p.finish([v]);},
   p=>{p.start([0,v]);p.resolve(0,[]);},
   p=>p.reject([0,v])               // unresolved variables
 ];
 for(const op of bad){
    let caught=false;try{op(auditor(G.adj,L));}catch(e){caught=true;}
    check(caught,"accepted invalid proof");
 }
 const colour=i=>{const [a,b,c]=automorphismsVector(i);return (a+b+c)%5;};
 function automorphismsVector(i){return [i%5,Math.floor(i/5)%5,Math.floor(i/25)%5];}
 check(G.E.every(([i,j])=>colour(i)!==colour(j)),"linear model");
 check(new Set(G.X.map(colour)).size===4,"linear model rigidity");
 let good=false;
 try{refute(G.adj,L.map((_,j)=>1<<colour(j)));}
 catch(e){good=e.message==="solution "+L.map((_,j)=>colour(j)).join("");}
 check(good,"failed positive control");
}
function main(report) {
 const G=generate();control(G);
 report("coverage "+G.count+" "+G.rep.length);
 report("shell "+G.X.join(" "));
 report("lo hi learn propagate branch widthsum resolve delete maxlearn maxpropagate maxbranch maxwidth maxresolve maxdelete argmaxlearn");
 for(let i=0;i<G.rep.length;i+=500)
    report(batch(G,i,Math.min(i+500,G.rep.length)).join(" "));
 report("complete");
}
main(line=>console.log(line));
