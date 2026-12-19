// Exhaustive comparisons of the definitions in Graph.md on finite tables.
// No package dependencies. Every subgroup enumeration is inside one Sylow.
// Conjugacy is used only after comparing the specified Sylow orders.
import assert from "node:assert/strict";
const range=n=>Array.from({length:n},(_,i)=>i);
const ppart=(n,p)=>{let t=1;while(n%p===0){n/=p;t*=p}return t};
const canon=s=>Array.from(s).sort((a,b)=>a-b);
const key=s=>canon(s).join(',');
const sub=(a,b)=>{for(const x of a)if(!b.has(x))return false;return true};
const eq=(a,b)=>a.size===b.size&&sub(a,b);
const hasMeet=(a,b,z)=>{let n=0;for(const x of a)if(b.has(x)&&++n>=z)return true;return false};

class Group {
  constructor(name,n,mul,P,S){
    this.name=name;this.all=range(n);this.n=n;
    this.P=new Set(P);this.S=new Set(S);
    this.tab=this.all.map(x=>Uint16Array.from(this.all,y=>mul(x,y)));
    this.inv=[];
    for(let x=0;x<n;x++){
      assert.equal(this.tab[0][x],x);assert.equal(this.tab[x][0],x);
      const u=this.tab[x].indexOf(0);
      assert(u>=0&&this.tab[u][x]===0);
      this.inv.push(u);
      assert.equal(new Set(this.tab[x]).size,n);
    }
    assert.equal(this.P.size,ppart(n,3));
    assert.equal(this.S.size,ppart(n,2));
    for(const A of [this.P,this.S]){
      for(const x of A)for(const y of A)assert(A.has(this.tab[x][y]));
    }
    this.invol=this.all.filter(x=>x&&this.tab[x][x]===0);
    // Associativity suffices with one coordinate ranging through generators.
    const supplied=[...this.P,...this.S], gens=[], base=new Set([0]);
    for(const x of [...supplied,...this.all])if(!base.has(x)){
      gens.push(x); for(const z of this.gen(gens))base.add(z);
    }
    assert.equal(base.size,n);
    for(const x of gens)for(const y of this.all){
      const left=this.tab[this.tab[x][y]],r=this.tab[y],s=this.tab[x];
      for(let z=0;z<n;z++)assert.equal(left[z],s[r[z]]);
    }
  }
  gen(seq){
    const seen=new Set([0]),gens=[];
    for(const a of seq)if(!seen.has(a)){
      gens.push(a);
      // Start a new full traversal since old elements may branch to a new coset.
      const frontier=Array.from(seen);
      for(const x of frontier)for(const y of gens){
        const z=this.tab[x][y];if(!seen.has(z)){seen.add(z);frontier.push(z)}
      }
    }
    return seen;
  }
  conj(x,g){return this.tab[this.tab[this.inv[g]][x]][g]}
  tr(H,g){return new Set(Array.from(H,x=>this.conj(x,g)))}
  norm(g,H){for(const x of H)if(!H.has(this.conj(x,g)))return false;return true}
  subgroups(S){
    const a=[new Set([0])], keys=new Set(["0"]);
    for(const B of a){
      const done=new Set(B);
      for(const x of S){
        if(done.has(x)||!this.norm(x,B))continue;
        for(const y of B)done.add(this.tab[x][y]);
        // Enumerate one cyclic extension of a normalized subgroup.
        let t=x;
        const U=new Set(B);
        while(!B.has(t)){
          for(const y of B)U.add(this.tab[t][y]);
          t=this.tab[t][x];
        }
        const k=key(U);
        if(!keys.has(k)){keys.add(k);a.push(U)}
      }
    }
    return a;
  }
  elementary(A){
    for(const x of A){
      if(this.tab[this.tab[x][x]][x]!==0)return false;
      for(const y of A)if(this.tab[x][y]!==this.tab[y][x])return false;
    }
    return true;
  }
  conjugates(L){
    const sets=new Map();
    for(const A of L){
      const left=new Set(this.all);
      const N=this.all.filter(g=>this.norm(g,A));
      for(const g of left){
        const B=this.tr(A,g);sets.set(key(B),B);
        for(const h of N)left.delete(this.tab[h][g]);
      }
    }
    return [...sets.values()];
  }
  core(P){
    const sets=this.subgroups(P);
    const planes=sets.filter(X=>X.size===9&&this.elementary(X));
    const triples=sets.filter(X=>X.size===27&&this.elementary(X));
    const generators=new Set();let taken=0;
    for(const X of sets){
      if(!planes.some(V=>sub(V,X)))continue;
      const C=[...P].filter(x=>[...X].every(y=>this.tab[x][y]===this.tab[y][x]));
      const XC=this.gen([...X,...C]);
      if(!triples.some(E=>sub(E,XC)))continue;
      taken++;
      for(const g of this.all)if(this.norm(g,X))generators.add(g);
    }
    return [this.gen(generators),taken];
  }
  commOrbit(t,A){
    for(const g of A){
      const u=this.conj(t,g);
      if(this.tab[t][u]!==this.tab[u][t])return false;
    }
    return true;
  }
  centralizers(E,H,allSylow,D){
    const meet=(A,B)=>new Set([...A].filter(x=>B.has(x)));
    const cent=(A,B)=>new Set([...A].filter(x=>[...B].every(y=>this.tab[x][y]===this.tab[y][x])));
    const core2=Y=>{
      const T=allSylow.map(S=>meet(Y,S)).find(A=>A.size===ppart(Y.size,2));
      assert(T);
      return new Set([...T].filter(x=>[...Y].every(g=>T.has(this.conj(x,g)))));
    };
    const Q=core2(H),N=new Set(this.all.filter(g=>this.norm(g,E)));
    const C=cent(this.all,Q),T=sub(C,Q),b=[];
    for(const U of this.subgroups(E).filter(U=>U.size===9)){
      const A=cent(this.all,U),R=core2(A),s=cent(R,E);
      assert(eq(meet(Q,R),cent(Q,U)));
      b.push({U,A,R,s});
    }
    for(const tag of ["A","R"]){
      const Y=this.gen(b.flatMap(row=>[...row[tag]])),O=core2(Y);
      assert(sub(Q,O)&&sub(Y,H));
      const intersection=new Set([...O].filter(x=>[...H].every(g=>O.has(this.conj(x,g)))));
      assert(eq(intersection,Q));
      if(tag==="A"&&b.every(({U,A})=>{
        const orbit=new Set([...A].map(g=>key(this.tr(E,g))));
        return [...D].every(F=>!sub(U,F)||orbit.has(key(F)));
      })){
        assert(eq(this.gen([...N,...Y]),H));assert(eq(O,Q));
      }
    }
    if(Q.size>1&&T){
      const moving=b.filter(({R,s})=>R.size>=4*s.size);
      assert(moving.length>=3);
      assert.equal(moving.reduce((V,row)=>meet(V,row.U),E).size,1);
      assert.equal(ppart(this.n/N.size,2)%64,0);
    }
    return Q;
  }
  audit(expect){
    const els=this.subgroups(this.P).filter(A=>A.size>=27&&this.elementary(A));
    const F=this.conjugates(els).sort((a,b)=>a.size-b.size);
    const triples=F.filter(A=>A.size===27);
    let orbit=0;
    for(const E of F)if(this.invol.some(t=>this.commOrbit(t,E)))orbit=E.size;
    const allS=this.subgroups(this.S).filter(R=>R.size>1);
    let direct=0;
    const locals=allS.map(R=>new Set(this.all.filter(g=>this.norm(g,R))));
    for(const E of F)if(locals.some(L=>sub(E,L)))direct=E.size;
    assert.equal(direct,orbit);
    const vertices=new Set(triples), chambers=[],allSylow=this.conjugates([this.S]);
    for(const E of vertices){
      const D=new Set([E]); vertices.delete(E);
      for(const A of D)for(const B of vertices){
        if(hasMeet(A,B,9)){D.add(B);vertices.delete(B)}
      }
      const stored=new Set(Array.from(D,key));
      const stabilizer=new Set(this.all.filter(g=>stored.has(key(this.tr(E,g)))));
      const P=this.conjugates([this.P]).find(P=>sub(E,P));
      const [core,count]=this.core(P);
      assert(eq(core,stabilizer));
      const test=this.invol.some(t=>[...E].filter(x=>this.tab[t][x]===this.tab[x][t]).length>=9&&this.commOrbit(t,stabilizer));
      const Q=this.centralizers(E,core,allSylow,D);assert.equal(test,Q.size>1);
      chambers.push({count,core,test,size:D.size});
    }
    assert(chambers.length>0);
    // All conjugates of the component stabilizer against all 2-locals
    // with defining 2-subgroups inside the supplied Sylow.
    const local=locals.some(L=>chambers.some(c=>sub(c.core,L)));
    for(const c of chambers)assert.equal(local,c.test);
    const stats=[this.n,orbit,triples.length,chambers.length,chambers[0].core.size,local];
    assert.deepEqual(stats,expect);
    console.log(this.name,JSON.stringify(stats),"qualifying subgroups per chosen Sylow",chambers[0].count,
      "2-subgroup representatives scanned",allS.length);
  }
}
function ab(n,m){let t=0,w=1;for(let i=0;i<4;i++){
  t+=(n%3+m%3)%3*w;w*=3;n=Math.floor(n/3);m=Math.floor(m/3)
}return t}
function neg(x){return ab(x,x)}
const range27=range(27);
new Group("inversion",54,(x,y)=>ab(x%27,x>=27?neg(y%27):y%27)+27*((x>=27)^(y>=27)),range27,[0,27])
  .audit([54,0,1,1,54,false]);
new Group("rank four",162,(x,y)=>ab(x%81,y%81)+81*((x>=81)^(y>=81)),range(81),[0,81])
  .audit([162,81,40,1,162,true]);

function Hproduct(extra){
  const mat=[[1,0,0,1]];
  for(let i=0;i<81;i++){
    const a=i%3,b=Math.floor(i/3)%3,c=Math.floor(i/9)%3,d=Math.floor(i/27);
    if((a*d+12-b*c)%3===1&&!(a===1&&b===0&&c===0&&d===1))mat.push([a,b,c,d]);
  }
  assert.equal(mat.length,24);
  const idx=A=>mat.findIndex(B=>B.every((v,i)=>v===A[i]));
  const prod=mat.map(([a,b,c,d])=>mat.map(([e,f,g,h])=>idx([(a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3])));
  const n=648*extra;
  const mul=(x,y)=>{
    const [A,B]=[Math.floor(x/27)%24,Math.floor(y/27)%24];
    const [a,b,c,d]=mat[A];
    const u=x%3,v=Math.floor(x/3)%3,r=y%3,s=Math.floor(y/3)%3;
    const X=(a*r+b*s)%3,Y=(c*r+d*s)%3;
    const Z=(Math.floor(x/9)+Math.floor(y/9)+u*Y-v*X+9)%3;
    return (u+X)%3+(v+Y)%3*3+Z*9+27*prod[A][B]+648*((x>=648)^(y>=648));
  };
  const P=range(648).filter(t=>{const [a,,c,d]=mat[Math.floor(t/27)];return a===1&&d===1&&c===0});
  const S=range(n).filter(t=>{const [a,b,c,d]=mat[Math.floor(t/27)%24];
    return t%27===0&&((a+d)%3===0||b===0&&c===0&&a===d)});
  return new Group("Heisenberg SL2(3), central factor "+extra,n,mul,P,S)
}
Hproduct(1).audit([648,0,4,4,162,false]);
Hproduct(2).audit([1296,27,4,4,324,true]);

const rotate=(v,g)=>{
  let r=0;
  const F=[[0,1,2,3],[0,2,3,1],[0,3,1,2]];
  for(let i=0;i<3;i++){
    r|=F[g%3][v%4]<<(2*i);
    g=Math.floor(g/3);v>>=2;
  }
  return r;
};
new Group("three affine planes",1728,(x,y)=>((x&63)^rotate(y&63,x>>6))+64*ab(x>>6,y>>6),
  range27.map(a=>a*64),range(64)).audit([1728,27,64,1,1728,true]);
console.log("Row key: [group order, largest local elementary 3-power >= 27 or zero, vertices, components, core order, local core].");
