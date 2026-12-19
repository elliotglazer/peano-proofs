import assert from "node:assert/strict";
import {readFileSync} from 'node:fs';
const names='abcdefgh';
const pairs={ab:3,ae:4,ah:3,bc:5,bg:4,bh:4,cd:3,ce:3,cf:4,df:3,ef:6,fg:4,fh:6};
const words=[];
for(let a of names)for(let b of names)if(b>a)words.push((a+b).repeat(pairs[a+b]??2));
words.push("a"+"cf".repeat(2),"e"+"bg".repeat(2),"b"+"ef".repeat(3),"d"+"bh".repeat(2),
           "d"+"eah".repeat(3),"adfh".repeat(3),"baefg".repeat(3),"cef".repeat(7),"adefcefgh".repeat(39));
const letters=s=>Array.from(s,a=>names.indexOf(a));
// The pinned file rows are packed from the left, low bit first. We use those
// 24 vectors as columns, hence the transpose group, with products read left to right.
const data=JSON.parse(readFileSync(new URL('co1.json',import.meta.url)));
const I=Array.from({length:24},(_,k)=>1<<k);
function lookup(mat) {
    assert.equal(mat.length,24);
    const t=new Uint32Array(768);
    for(let j=0;j<3;j++)for(let i=1;i<256;i++){
        const b=i&-i;
        t[256*j+i]=t[256*j+(i^b)]^mat[8*j+31-Math.clz32(b)];
    }
    return t;
}
function ev(t,v){return t[v&255]^t[256+((v>>>8)&255)]^t[512+(v>>>16)];}
function mul(a,b){const t=lookup(a);return b.map(x=>ev(t,x));}
function prod(mats){return mats.reduce(mul,I);}
function inv(a){
    // Gauss-Jordan on the columns of a, reducing to I.
    const b=a.slice(),c=I.slice();
    for(let i=0;i<24;i++){
        const j=b.findIndex((x,k)=>k>=i && (x&I[i]));
        assert(j>=i);
        [b[i],b[j]]=[b[j],b[i]];
        [c[i],c[j]]=[c[j],c[i]];
        for(let k=0;k<24;k++)if(k!==i&&(b[k]&I[i])){
            b[k]^=b[i];c[k]^=c[i];
        }
    }
    assert.deepEqual(b,I);
    assert.deepEqual(mul(c,a),I);
    return c;
}
function word(w){
    return prod(w.map(k=>k>0?data.mat[k-1]:inv(data.mat[-1-k])));
}
const regs=[word(data.w0),word(data.w1)];
for(const t of data.ops){
    if(t.length===2)regs[t[1]]=inv(regs[t[0]]);
    else regs[t[2]]=mul(regs[t[0]],regs[t[1]]);
}
const flag=[0,1,5,7,9,11,13,15,17,19].map(i=>regs[i]);
const imgs=flag.flatMap(x=>[x,inv(x)]);
const G=data.images.map(w=>prod(w.map(i=>imgs[i])));
const spell=w=>prod(letters(w).map(i=>G[i]));
const allWords=[...[...names].map(x=>x+x),...words];
assert.equal(allWords.length,45);
assert.equal(allWords.join('').length,611);
for(const w of allWords)assert.deepEqual(spell(w),I,w);
for(let j=0;j<2;j++)assert.deepEqual(prod(data.surj[j].map(i=>G[i-1])),data.mat[j]);
assert.notDeepEqual(spell('adefcefgh'.repeat(38)),I);
assert.notDeepEqual(spell('ac'.repeat(3)),I);
const expected=4157776806543360000n;
function orbit(gens,start){
    const x=new Set([start]);
    for(const u of x)for(const g of gens)x.add(ev(g,u));
    return x;
}
const base=[10303381,3050853,6054145,5245446,1];
const lengths=[98280,46575,22528,3360,12];
const labs=flag.map(lookup);
let lower=1n;
for(let i=0;i<5;i++){
    for(const g of labs.slice(2*i+2))assert.equal(ev(g,base[i]),base[i]);
    const n=orbit(labs.slice(2*i,2*i+2),base[i]).size;
    assert.equal(n,lengths[i]);
    lower*=BigInt(n);
}
assert.equal(lower,expected);
console.log('45 relators, two inverse seed words and five orbit lower bounds verified.');

// The finite table for H comes from the matrix quotient. Once its 40320
// distinct matrices match the independent upper bound, all reductions in H lift.
function subgroupTable(alphabet,bound){
    const generators=letters(alphabet).map(i=>G[i]);
    function key(x){return String.fromCharCode(...x,...x.map(t=>t>>>16));}
    const elements=[I],index=new Map([[key(I),0]]),T=[];
    for(const g of elements){
        const t=lookup(g);
        T.push(generators.map(h=>{
            const v=h.map(x=>ev(t,x)), k=key(v);
            if(!index.has(k)){
                assert(elements.length<bound);
                index.set(k,elements.length);
                elements.push(v);
            }
            return index.get(k);
        }));
    }
    assert.equal(T.length,bound);
    return T;
}

// Felsch enumeration with involutions, deductions and coincidences.
function enumerate(alphabet,subgroup,capacity,expected,extra=[],cert='',allowed=words){
    assert([...subgroup].every(a=>alphabet.includes(a)));
    const idx=letters(alphabet),cyclic=new Set();
    for(let w of allowed.concat(extra))if([...w].every(a=>alphabet.includes(a))){
       for(let k=0;k<w.length;k++)cyclic.add(w.slice(k)+w.slice(0,k));
    }
    const R=Array.from(names,()=>[]);
    for(let w of cyclic)R[names.indexOf(w[0])].push(letters(w.slice(1)));
    let edges=new Uint32Array(8*(capacity+1)), rep=new Uint32Array(capacity+1), count=1,live=1;
    rep[1]=1;
    function find(x){
       if(rep[x]===x)return x;
       while(rep[x]!==x){rep[x]=rep[rep[x]];x=rep[x];}
       return x;
    }
    let pending=[],conflicts=[];
    function merge(x,y){
        conflicts.push(x,y);
        while(conflicts.length){
            let b=find(conflicts.pop()),a=find(conflicts.pop());
            if(a===b)continue;
            if(a>b){let u=a;a=b;b=u;}
            rep[b]=a; live--;
            for(let i of idx){
              let h=edges[(b<<3)+i];
              if(!h)continue;
              let k=edges[(a<<3)+i];
              if(k){if(k!==h)conflicts.push(h,k);}
              else{edges[(a<<3)+i]=h;pending.push((a<<3)+i);}
            }
        }
    }
    function link(x,i,y){
        x=find(x);y=find(y);
        let h=edges[(x<<3)+i], k=edges[(y<<3)+i];
        if(h)merge(h,y);
        else if(k)merge(k,x);
        else {
            edges[(x<<3)+i]=y;
            edges[(y<<3)+i]=x;
            pending.push((x<<3)+i);
        }
    }
    function scan(x,y,w){
        x=find(x);y=find(y);
        let i=0,j=w.length;
        for(;i<j;i++){
           let h=edges[(x<<3)+w[i]];
           if(!h)break;
           x=find(h);
        }
        if(i===j){if(x!==y)merge(x,y);return;}
        while(i+1<j){
           let h=edges[(y<<3)+w[--j]];
           if(!h)return;
           y=find(h);
        }
        link(x,w[i],y);
    }
    function drain(){
        while(pending.length){
            let z=pending.pop(),i=z&7,x=z>>>3,y=edges[z];
            for(let w of R[i]){scan(y,x,w);if(x!==y)scan(x,y,w);}
        }
    }
    for(let i of letters(subgroup))link(1,i,1);
    drain();
    for(let x=1;x<=count;x++)for(let i of idx){
        if(rep[x]!==x||edges[(x<<3)+i])continue;
        if(count===capacity)throw new Error(JSON.stringify({alphabet,subgroup,x,live,count}));
        count++;live++;rep[count]=count;
        link(x,i,count);
        drain();
    }
    let n=0;
    for(let x=1;x<=count;x++)if(rep[x]===x){
       n++;
       for(let i of idx){
           let y=find(edges[(x<<3)+i]);
           assert(y&&find(edges[(y<<3)+i])===x);
       }
    }
    assert.equal(n,live);
    assert.equal(live,expected);
    assert.equal(count,capacity);
    if(cert){
        assert.equal(subgroup,"");
        let y=1;
        for(let i of letters(cert))y=find(edges[(y<<3)+i]);
        assert.equal(y,1);
        console.log('Derived',cert);
    }
    console.log(alphabet,subgroup||'1',live,count);
    return live;
}

// Right H orbits, linked by d. E[x] encodes its target plus one.
function blocks(T){
    const n=T.length;
    function table(s){return Uint16Array.from(T,(_,k)=>[...s].reduce((v,x)=>T[v]["abcef".indexOf(x)],k));}
    const a=table("a"),b=table("b"),c=table("c"),e=table("e"),f=table("f");
    const hgen=[a,b,c,e,f];
    const R=[[a,a],[b,b],[e,e],[c,c,c],[f,f,f]];
    const tri=[table('cbc'),table('bcbcb'),table('cbcb')];
    for(let i=0;i<3;i++)R.push(tri.slice(i).concat(tri.slice(0,i)));
    for(let w of R)for(let h of w){
        h.inverse=new Uint16Array(n);
        for(let i=0;i<n;i++)h.inverse[h[i]]=i;
    }
    const m=13;
    const P=new Int32Array(m*n),E=new Int32Array(m*n);
    const unify=[],scan=[],assign=[];
    let live=0,roots=0,links=0;
    function branch(){
        if(roots>=m)throw Error("capacity");
        const q=roots++*n;
        for(let i=0;i<n;i++)P[q+i]=q+i;
        live+=n;
        return q;
    }
    function rep(x){
        while(P[x]!==x){P[x]=P[P[x]];x=P[x];}
        return x;
    }
    function step(x,h){const k=x%n;return x-k+h[k];}
    function check(x,y,w){
        let i=0,j=w.length-1;
        x=rep(step(x,w[0]));
        while(i<j&&E[x]){
            x=rep(step(E[x]-1,w[++i]));
        }
        if(i===j){if(x!==y)unify.push(x,y);return;}
        y=rep(step(y,w[j].inverse));
        while(i+1<j&&E[y]){
            y=rep(step(E[y]-1,w[--j].inverse));
        }
        if(i+1===j)assign.push(x,y);
    }
    function drain(){
       while(unify.length||scan.length||assign.length){
          while(unify.length){
             let x=rep(unify.pop()),y=rep(unify.pop());
             if(x===y)continue;
             if(x>y){let t=x;x=y;y=t;}
             P[y]=x;live--;
             for(let h of hgen){
                let u=step(x,h),v=step(y,h);
                if(rep(u)!==rep(v))unify.push(u,v);
             }
             if(E[y]){
                 if(E[x])unify.push(E[x]-1,E[y]-1);
                 else {E[x]=E[y];scan.push(x);}
             }
          }
          if(assign.length){
             let x=rep(assign.pop()),y=rep(assign.pop());
             if(E[x]){if(rep(E[x]-1)!==y)unify.push(E[x]-1,y);}
             else if(E[y])unify.push(x,E[y]-1);
             else {
               E[x]=y+1;E[y]=x+1;
               scan.push(x);links++;
             }
          }else if(scan.length){
             let x=rep(scan.pop()),y=rep(E[x]-1);
             for(let w of R){check(x,y,w);if(x!==y)check(y,x,w);}
          }
       }
    }
    branch();
    for(let h of hgen)unify.push(0,step(0,h));
    drain();
    for(let p=0;p<roots*n;p++)if(P[p]===p&&!E[p]){
        let q=branch();assign.push(p,q);drain();
    }
    assert.equal(roots,13);
    assert.equal(live,22275);
    assert.equal(links,11457);
    let survivors=0;
    for(let x=0;x<roots*n;x++){
        const y=rep(x);
        if(x===y)survivors++;
        assert(E[y]>0&&rep(E[rep(E[y]-1)]-1)===y);
        for(let h of hgen)assert.equal(rep(step(y,h)),rep(step(x,h)));
    }
    assert.equal(survivors,live);
    console.log('abcdef abcef',live,roots*n);
    return live;
}

// The two auxiliary words are proved with trivial subgroup, one each.
const triangle='dcbcd'+'bcbcb'+'dcbcb';
const fifth='abc'.repeat(5);
enumerate('abcdf','',66476,7920,[],triangle);
const small=enumerate('abcf','',120,120,[],fifth);
const Horder=small*enumerate('abcef','abcf',495234,336,[fifth]);
const trans=subgroupTable('abcef',Horder);
let upper=BigInt(Horder)*BigInt(blocks(trans));
upper*=BigInt(enumerate('abcdefg','abcdef',135985,47104));
upper*=BigInt(enumerate('abcdefgh','abcdefg',99881,98280));
assert.equal(upper,lower);
console.log('Presentation upper bound equals matrix lower bound',upper);
assert.equal(words.at(-1),'adefcefgh'.repeat(39));
const relaxed=enumerate('abcdefgh','abcdefg',197927,196560,[],'',words.slice(0,-1));
assert.equal(relaxed,2*98280);
console.log('Deleting the last relator leaves at most twice the order.');

// Primitive action forces every nonidentity normal subgroup to have even order.

const X=orbit(data.mat.map(lookup),base[0]);
assert.equal(X.size,98280);
const piv=new Map();
for(let v of X){
    while(v){
        const i=31-Math.clz32(v);
        if(!piv.has(i)){piv.set(i,v);break;}
        v^=piv.get(i);
    }
    if(piv.size===24)break;
}
assert.equal(piv.size,24);
const sizes=[],remaining=new Set(X);
for(let v of remaining){
    const Y=orbit(labs.slice(2),v);
    sizes.push(Y.size);
    if(Y.size===1){assert.equal(v,base[0]);continue;}
    for(let u of Y)assert(remaining.delete(u));
}
sizes.sort((a,b)=>a-b);
assert.deepEqual(sizes,[1,4600,46575,47104]);
for(let j=1;j<7;j++){
    const k=sizes.reduce((acc,n,i)=>i&&((j>>(i-1))&1)?acc+n:acc,1);
    assert(98280%k!==0);
}
console.log('Primitive faithful action on 98280 vectors, with suborbits',sizes);

// Find three centralizing elements and an involution in the 2-core.
// A right action on Q/<a> will reveal enough of the 2-part.

const A=G[0];
function key(x){return String.fromCharCode(...x,...x.map(t=>t>>>16));}
function same(x,y){return x.every((v,i)=>v===y[i]);}
function pow(x,n){
    let p=I;
    while(n>0){if(n&1)p=mul(p,x);n>>>=1;x=mul(x,x);}
    return p;
}
function conj(x,y){return mul(mul(inv(y),x),y);}
function ord(x){
    let y=x;
    for(let n=1;n<=100;n++){if(same(y,I))return n;y=mul(y,x);}
    throw Error("order");
}
function bray(s){
    const g=spell(s),u=mul(A,conj(A,g)),n=ord(u);
    const z=n%2?mul(pow(u,(n+1)/2),inv(g)):pow(u,n/2);
    assert(same(mul(z,A),mul(A,z)));
    return z;
}
const q=pow(bray("cefabehfhaeagfcfhfgdc"),7);
const S=["eghbecgfh","hbcdabdcabfhcbagcbdha","hedfafdfcfh"].map(bray);
function orbitConj(x,S){
    const L=[x],D=new Set([key(x)]);
    for(let g of L)for(let h of S){
        let u=conj(g,h),k=key(u);
        if(!D.has(k)){D.add(k);L.push(u);}
    }
    return L;
}

assert(same(mul(q,q),I));
assert(same(mul(A,q),mul(q,A)));
const O=orbitConj(q,S);
assert.equal(O.length,270);
const Q=[I,A],D=new Map([[key(I),0],[key(A),1]]),B=[];
for(let x of O)if(!D.has(key(x))){
    B.push(x);
    for(let v of Q.slice()){
        const y=mul(v,x),k=key(y);
        assert(!D.has(k));D.set(k,Q.length);Q.push(y);
    }
}
assert.equal(B.length,8);
assert.equal(Q.length,512);
const index=x=>D.get(key(x));
assert.equal(index(A),1);
assert.equal(index(I),0);
for(let g of Q)for(let x of B){
    const y=index(mul(g,x));assert(y!==undefined);
    assert.equal(y>>1,(index(g)^index(x))>>1);
}
for(let i=2;i<Q.length;i+=2)assert(B.some(x=>!same(mul(x,Q[i]),mul(Q[i],x))));
const reps=Q.filter((x,i)=>!(i%2));
const perm0=S.map(g=>reps.map(x=>{
    const v=index(conj(x,g));
    assert(v!==undefined);return v>>1;
}));
const ident=reps.map((_,i)=>i);
const pp=(g,h)=>g.map(x=>h[x]);
function pi(g){const t=[];g.forEach((x,i)=>t[x]=i);return t;}
const pk=g=>String.fromCharCode(...g);
const singular=i=>same(mul(reps[i],reps[i]),I);
const form=(i,j)=>!same(mul(reps[i],reps[j]),mul(reps[j],reps[i]));
const anchors=[];
for(let p of perm0)assert.equal(new Set(p).size,256);
let H=perm0;
let prod0=1;
for(let j=0;j<6;j++){
    const u=ident.find(i=>i&&singular(i)&&anchors.every((v,k)=>form(i,v)===(k===(j^1))));
    assert(u>0);
    anchors.push(u);
    const tr=new Map([[u,ident]]);
    for(let [v,t] of tr)for(let g of H)if(!tr.has(g[v]))tr.set(g[v],pp(t,g));
    assert.equal(tr.size,[135,64,35,16,9,4][j]);
    prod0*=tr.size;
    const T=new Map();
    outer:for(let [v,t] of tr)for(let g of H){
        const w=pp(pp(t,g),pi(tr.get(g[v])));
        assert(anchors.every(v=>w[v]===v));
        if(pk(w)!==pk(ident))T.set(pk(w),w);
        if(T.size>=12)break outer;
    }
    H=[...T.values()];
}
assert.equal(prod0,174182400);
assert.equal((expected/BigInt(512*prod0))%2n,1n);
assert.equal(expected%BigInt(512*prod0),0n);
console.log('Centralizer subgroup with an extraspecial subgroup of order 512 and odd index verified.');

// Recover the exact centralizer from the fibers of (a+1) on the vector orbit.
function reduced(B,x){
    for(const [i,v] of B)if(x>>i&1)x^=v;
    return x;
}
function basis(V){
    const B=[];
    for(let v of V){
        const x=reduced(B,v);
        if(x)B.push([31-Math.clz32(x),x]);
    }
    return B;
}
const W=basis(A.map((x,i)=>x^I[i]));
assert.equal(W.length,8);
assert(Q.every(g=>W.every(([,w])=>ev(lookup(g),w)===w)));
const U=lookup(A);
const fibers=new Map();
for(let x of X){
  const u=ev(U,x)^x;
  if(!fibers.has(u))fibers.set(u,[]);
  fibers.get(u).push(x);
}
const images=[...fibers].map(([w,L])=>{
   const S=new Map();
   for(let x of L){
       const y=reduced(W,x^L[0]);
       S.set(y,(S.get(y)??0)+1);
   }
   return [w,S];
});
const middle=basis([...fibers.get(0)].map(x=>reduced(W,x)));
let E=[0];for(let [_,b] of middle)E.push(...E.map(x=>x^b));
const labels=E.map(x=>images.map(([w,S])=>{
  let n=0;
  for(let [v,c] of S)n+=c*(S.get(v^x)??0);
  return n;
}).join(","));

const F=E.filter((x,i)=>labels.filter(t=>t===labels[i]).length===1);
assert.equal(F.length,136);
assert.equal(basis(F).length,8);
assert.equal(middle.length,8);
let all=[0];
for(let [,b] of W)all.push(...all.map(x=>x^b));
const qt=x=>Number(X.has(x));
const polar=(x,y)=>qt(x)^qt(y)^qt(x^y);
assert.equal(all.filter(qt).length,120);
for(let x of all){
    assert(!x||W.some(([,w])=>polar(x,w)));
    for(let y of all)for(let [,w] of W)assert.equal(polar(x,y^w),polar(x,y)^polar(x,w));
}
console.log('The centralizer of a has exact order 89181388800.');

export {A,G,I,Q,X,W,S,lookup,ev,mul,prod,inv,pow,key,spell,same,conj,
        orbitConj,basis,reduced,expected,allWords};
